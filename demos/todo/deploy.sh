#!/usr/bin/env bash
# Takes a build of the to-do app to staging or to live, its one-time steps first (deploy.sdd). Run by hand, from demos/todo:
#
#   bash deploy.sh staging     grace-todo-staging on grace-todo-staging-xtdb (fly.staging.toml)
#   bash deploy.sh live        grace-todo on grace-todo-xtdb (fly.toml)
#
# It stops at the first thing that is not as it should be, and says what it did and what it did not. No agent runs it against Fly.
# It reads no key, token or secret and puts none on a command line: `fly` holds the login.
set -euo pipefail

target="${1:-}"
case "$target" in
  staging) toml=fly.staging.toml; app=grace-todo-staging; db=grace-todo-staging-xtdb ;;
  live)    toml=fly.toml;         app=grace-todo;         db=grace-todo-xtdb ;;
  *) echo "usage: bash deploy.sh staging|live" >&2; exit 2 ;;
esac
cd "$(dirname "${BASH_SOURCE[0]}")"
umask 077

proxy_pid=""
stage="before"          # before: nothing changed; stopping: the machines are being stopped (some may be, some not: read again on a stop); stopped: the machines are stopped; carried: the credentials and the actor types are carried; deployed: the new build is up
did=()                  # what was done, in order, said plainly
failed_say=""
say() { printf '%s\n' "$*"; }
step() { printf '\n[%s/7] %s\n' "$1" "$2"; }
die() { failed_say="$*"; printf '\ndeploy.sh stopped: %s\n' "$*" >&2; exit 1; }

machines() {   # one line for each machine of the app: id, state, autostart (true unless a service says false)
  fly machine list -a "$app" --json | node -e '
    const ms = JSON.parse(require("fs").readFileSync(0, "utf8"));
    for (const m of ms) {
      const svcs = (m.config && m.config.services) || [];
      console.log(m.id, m.state, svcs.some((s) => s.autostart === false) ? "false" : "true");
    }'
}

read_machines() {   # what `fly machine list` answers now, read again at the stop and never taken from what was done; read_ok says whether fly answered
  read_ok=""; read_lines=""
  if read_lines="$(machines 2>/dev/null)" && [ -n "$read_lines" ]; then read_ok=1; fi
}

machines_now() {   # the machines as read just now, one line each, or that fly would not say
  read_machines
  if [ -n "$read_ok" ]; then
    local id state autostart
    while read -r id state autostart; do say "  machine $id: $state, autostart $autostart" >&2; done <<<"$read_lines"
  else
    say "  fly did not answer the list of $app's machines, so what state they are in is not known (fly machine list -a $app)." >&2
  fi
}

restart_words() {   # for each machine read as stopped or with autostart off (read_machines ran first): the command that starts it again
  local id state autostart any=""
  [ -n "$read_ok" ] || return 0
  while read -r id state autostart; do
    [ -n "$id" ] || continue
    if [ "$state" = "stopped" ] || [ "$autostart" = "false" ]; then say "  fly machine update $id -a $app --autostart=true --yes"; any=1; fi
  done <<<"$read_lines"
  [ -n "$any" ] || say "  (none: as read just now no machine is stopped and none has autostart off)"
}

report() {   # on a stop after the machines were stopped: what was done and what was not
  if [ "$stage" = "before" ]; then
    say "Nothing was changed on Fly: no machine was stopped, no store was written." >&2
    return
  fi
  say "" >&2
  say "Done before it stopped:" >&2
  if [ "${#did[@]}" -gt 0 ]; then for d in "${did[@]}"; do say "  - $d" >&2; done; else say "  - nothing: no machine was stopped and nothing was carried" >&2; fi
  if [ "$stage" = "stopping" ]; then
    say "Not done: the machines were not all stopped, and nothing was carried or deployed; $app is still the old build, on a store as it was." >&2
    say "What it read of $app's machines just now:" >&2
    machines_now
    say "$old_works_says" >&2
    say "Run bash deploy.sh $target again once what stopped it is put right; a machine it stopped or turned autostart off on is started again with:" >&2
    restart_words >&2
  elif [ "$stage" = "stopped" ]; then
    say "Not done: the credentials and the actor types were not carried and the new build was not deployed; $app is still the old build." >&2
    say "What it read of $app's machines just now:" >&2
    machines_now
    say "$old_works_says" >&2
    say "Run bash deploy.sh $target again once what stopped it is put right, or start the old build again:" >&2
    restart_words >&2
  elif [ "$stage" = "carried" ]; then
    say "Not done: the new build was not deployed; $app is still the old build." >&2
    say "What it read of $app's machines just now:" >&2
    machines_now
    say "$old_fails_says" >&2
    say "Put right what stopped it and run bash deploy.sh $target again: a second run on a store already carried changes nothing before its deploy." >&2
    say "Only to have the old build's pages answer meanwhile (nobody can sign in on it):" >&2
    restart_words >&2
  elif [ "$stage" = "deployed" ]; then
    say "Not done: $failed_say" >&2
  fi
}

cleanup() {
  local status=$?
  [ -n "$proxy_pid" ] && kill "$proxy_pid" 2>/dev/null || true
  [ -n "$proxy_pid" ] && wait "$proxy_pid" 2>/dev/null || true
  if [ "$status" -ne 0 ]; then
    [ -z "$failed_say" ] && printf '\ndeploy.sh stopped on a failed command (status %s).\n' "$status" >&2
    report
  fi
}
trap cleanup EXIT
trap 'exit 130' INT TERM

# What the old build does, said from a test (e2e/deploy.spec.ts signs in on the old build before the carry, and after it): before
# the credentials are carried it works as it did; after, a person cannot sign in on it, whatever the credential.
old_works_says="The store's credentials are not carried, so the old build works on it as it did."
old_fails_says="The credentials are carried, and a person cannot sign in on the old build with them (tested); the actor types are carried and the agents' is-agent grants ended, so the old build reads an agent as a person. Do not start it for people to use."

# 1 ------------------------------------------------------------------------------------------------------------------------
step 1 "the tree is clean and is main as pushed, and fly knows who is signed in"
[ -x node_modules/.bin/tsx ] || die "the app's packages are not installed here: npm ci, in demos/todo. Nothing was changed."
[ -z "$(git status --porcelain)" ] || die "the tree is not clean (git status). Nothing was changed."
git fetch -q origin main || die "git could not read origin's main. Nothing was changed."
[ "$(git rev-parse --abbrev-ref HEAD)" = "main" ] || die "this is not the branch main. Nothing was changed."
[ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ] || die "main is not as pushed (HEAD differs from origin/main). Nothing was changed."
fly auth whoami >/dev/null 2>&1 || die "fly is not signed in (fly auth login). Nothing was changed."
commit="$(git rev-parse --short=10 HEAD)"
say "commit $commit: $(git log -1 --format=%s)"
say "On $target ($app on $db) this will: stop $app; carry the credentials, the actor types and the lists' orders (each once as a dry run, then for real) and place the lists;"
say "deploy $toml; and read the app's address until it answers. Copies of what it reads go to ~/grace-todo-copies/."
printf 'Type %s to go on: ' "$target"
read -r word || word=""
[ "$word" = "$target" ] || die "the word was not $target. Nothing was changed."

# 2 ------------------------------------------------------------------------------------------------------------------------
step 2 "reaching the database, its disk is under 80% and it takes a write"
port="$(node -e 'const s=require("net").createServer();s.listen(0,"127.0.0.1",()=>{process.stdout.write(String(s.address().port));s.close()})')"
fly proxy "$port:5432" -a "$db" >/dev/null 2>&1 &
proxy_pid=$!
up=""
for _ in $(seq 1 60); do
  if (exec 3<>"/dev/tcp/127.0.0.1/$port") 2>/dev/null; then up=1; break; fi
  kill -0 "$proxy_pid" 2>/dev/null || break
  sleep 0.5
done
[ -n "$up" ] || die "fly proxy to $db did not open on port $port. Nothing was changed."
say "fly proxy: 127.0.0.1:$port to $db (kept open until the script ends)"
df_out="$(fly ssh console -a "$db" -C "df -k /var/lib/xtdb" 2>/dev/null)" || die "could not read the database's disk (fly ssh console -a $db). Nothing was changed."
used_pct="$(printf '%s\n' "$df_out" | awk '$NF=="/var/lib/xtdb" && $3 ~ /^[0-9]+$/ && $4 ~ /^[0-9]+$/ { printf "%d", $3 * 100 / ($3 + $4) }' | tail -1)"
[ -n "$used_pct" ] || die "the database's disk reading is not a df line of /var/lib/xtdb. Nothing was changed."
[ "$used_pct" -lt 80 ] || die "the database's disk is ${used_pct}% used (80% is the line). Nothing was stopped and nothing written; make room first."
say "disk: ${used_pct}% used"
store_env=(GRACE_STORE=xtdb XTDB_HOST=127.0.0.1 "XTDB_PORT=$port")
env "${store_env[@]}" npx tsx --eval '
  (async () => {
    const { XtdbStore } = await import("./store/xtdb.js");
    const { ATOMS } = await import("./app/app.js");
    const store = new XtdbStore({ host: process.env.XTDB_HOST, port: Number(process.env.XTDB_PORT) });
    try { await store.declare(ATOMS.Credential.table); } finally { await store.close(); }
  })().catch((e) => { console.error(String(e)); process.exit(1); });' >/dev/null 2>&1 || die "the database did not take a write (the probe is the app's own declare of a table, which writes a row and erases it). Nothing was stopped."
say "the database took a write"

# 3 ------------------------------------------------------------------------------------------------------------------------
step 3 "stopping $app's machines, so that no call lands between"
# A machine whose service says autostart false is not started by Fly's proxy on a request; the machine is stopped first, and the
# setting applied without starting it (https://fly.io/docs/reference/fly-proxy-autostop-autostart/, `fly machine update --autostart
# --skip-start`). fly deploy sets it back from the toml's auto_start_machines.
initial="$(machines)" || die "could not list $app's machines. Nothing was changed."
[ -n "$initial" ] || die "$app has no machine. Nothing was changed."
stage="stopping"
for pass in 1 2 3; do
  while read -r id state autostart; do
    [ -n "$id" ] || continue
    if [ "$state" != "stopped" ]; then
      fly machine stop "$id" -a "$app" --wait-timeout 60s >/dev/null || die "could not stop machine $id of $app."
      did+=("stopped machine $id of $app")
    fi
    if [ "$autostart" != "false" ]; then
      fly machine update "$id" -a "$app" --autostart=false --skip-start --yes >/dev/null || die "could not turn autostart off on machine $id of $app."
      did+=("turned autostart off on machine $id of $app, so a request does not start it")
    fi
  done < <(machines)
  if ! machines | awk '$2 != "stopped" || $3 != "false" { bad = 1 } END { exit bad }'; then
    [ "$pass" -lt 3 ] || die "$app's machines would not stay stopped (a request started one)."
    continue
  fi
  break
done
stage="stopped"
say "$(machines | wc -l | tr -d ' ') machine(s) stopped, autostart off"

# 4 ------------------------------------------------------------------------------------------------------------------------
step 4 "the proxy to $db stays open for the carrying (it opened at step 2, for the disk and the write)"
kill -0 "$proxy_pid" 2>/dev/null || die "fly proxy to $db has ended."

# 5 ------------------------------------------------------------------------------------------------------------------------
step 5 "carrying the credentials and the actor types and placing the lists, each dry first, copies first"
copies="$HOME/grace-todo-copies/$app-$(date -u +%Y%m%dT%H%M%SZ)"
mkdir -p "$copies"
chmod 700 "$HOME/grace-todo-copies" "$copies"
say "copies: $copies (readable by you alone; the credential copies hold password hashes; nothing here deletes them)"
did+=("made the folder $copies for the copies")
run() { say "  $ $*"; env "${store_env[@]}" npx tsx "$@"; }
run app/migrate-credentials.ts --dry-run --copy "$copies/credentials-dry-run.json" || die "the credential dry run failed."
did+=("read the credentials as a dry run (copy credentials-dry-run.json)")
run app/migrate-actor-types.ts --dry-run --copy "$copies/actor-types-dry-run.json" || die "the actor type dry run failed."
did+=("read the actors as a dry run (copy actor-types-dry-run.json)")
run app/migrate-ordering.ts --dry-run --copy "$copies/ordering-dry-run.json" || die "the ordering dry run failed (nothing was written)."
did+=("read the orders' entries as a dry run (copy ordering-dry-run.json)")
run app/migrate-credentials.ts --copy "$copies/credentials.json" || die "the credential carry failed."
did+=("carried the credentials (copy credentials.json)")
stage="carried"
run app/migrate-actor-types.ts --copy "$copies/actor-types.json" || die "the actor type carry failed."
did+=("carried the actor types and ended the agents' is-agent grants (copy actor-types.json)")
run app/migrate-ordering.ts --copy "$copies/ordering.json" || die "the ordering carry failed."
did+=("carried the orders' entries from list_id to the sequence key (copy ordering.json)")
run app/place-lists.ts --dry-run --copy "$copies/lists-dry-run.json" || die "the list placing dry run failed."
did+=("read the lists as a dry run (copy lists-dry-run.json)")
run app/place-lists.ts --copy "$copies/lists.json" || die "the list placing failed."
did+=("placed the lists (copy lists.json)")

# 6 ------------------------------------------------------------------------------------------------------------------------
step 6 "deploying $toml, then reading the app's address until it answers 200 (at most 3 minutes)"
fly deploy -c "$toml" --ha=false --remote-only || die "fly deploy failed, so $app is not the new build."
stage="deployed"
did+=("deployed $toml at $commit")
origin="${DEPLOY_ORIGIN:-$(sed -n "s/^[[:space:]]*APP_ORIGIN = '\(.*\)'.*/\1/p" "$toml")}"
[ -n "$origin" ] || die "no APP_ORIGIN in $toml to read."
code=""
for _ in $(seq 1 36); do
  code="$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 "$origin/signin" || true)"
  [ "$code" = "200" ] && break
  sleep 5
done
[ "$code" = "200" ] || die "$origin/signin did not answer 200 in 3 minutes (last answer: ${code:-none}). The new build is deployed; read: fly logs -a $app"
bad="$(machines | awk '$3 == "false" { print $1 }')"
[ -z "$bad" ] || die "$app answers, but autostart is still off on machine $bad: fly machine update $bad -a $app --autostart=true --yes"
say "$origin/signin answers 200"

# 7 ------------------------------------------------------------------------------------------------------------------------
step 7 "done"
say "$app is the build at $commit. The copies are in $copies. A person who signed in with a provider signs in with it once more."

// ai-built: the pages' guard (screen.sdd). From the tap that makes a call until its reply, every control on the page
// that makes a call is off (Scott, 2026-12-01 5:25 PM Central: "Any button on click goes guarded"). The reply swaps or
// morphs the piece in, its controls on; a call that gets no reply turns them back on and says so, keeping what the
// person typed. No timer, no double-click listener: a second tap meets a control that is off. A control that was
// already off is left alone, so a call with no reply never turns it on. The browser takes focus from a control it
// turns off, so after the reply the guard puts focus back on the control that had it, by its id (screen.sdd), where
// focus has gone nowhere else meanwhile; where that control is gone or inert (a removed task's X, an Undo once the task
// is back), focus goes to the control the reply marks autofocus, which the browser itself honours only on a page's
// first load. A reply that moves the page (a sign-in, a sign-out) says where in FX-Location, and the guard goes there.
// A list the person closed stays closed when a reply redraws it (the morph takes every attribute from the server,
// which renders each list open). Two small aids: the eye beside a password field shows and hides what is typed, and
// the + of a closed list opens it before its add field takes focus. A call that gets no reply says so without
// guessing whether it landed (Dropped Connection; Contact Layer Operation 79), the words typed kept. Script is required
// (Scott, 2026-12-06): a page where this does not run shows only the layout's notice, "Javascript Required".
// The menus (a list's ⋯ and the you menu) are the browser's own popovers, which close on a tap outside them, on Escape
// and on a second tap of their button with no script (Contact Layer Operation 98, 99, 101); these lines place a menu
// under its button, its right edge on the button's, close it on a tap of a control in it (Operation 102), and put focus
// back on its button where focus went to no other control (Operation 100).
// Sharing (the task row comp's rule 23e and f, the third pass) is a popover too, under the circles or Share, opened by
// them or by ⋯'s Sharing with no call; a tap of a control in it (Cancel, Send invite) leaves it open, and after every
// reply it stands open where the server marks it `data-show` (an invite, a cancel, a refused email, the confirm's
// Cancel) and is closed where it does not (the confirm step over the page), placed again under its button.
// The task row (library/apps/shared-todo/index.md at 1b6778f3; the task row comp): a task's words and a list's name
// edit in place, Enter or a tap outside saving them by the form beside them, Esc putting the old words back and calling
// nothing; the date's words drawn in the reader's own day with Temporal (dates.js; temporal-polyfill loaded where the
// browser has none), and the date picker drawn in its popover as it opens; set my place sent once on the load of a page
// that draws a date; the toast faded in, held 6 seconds (paused while the pointer is on it or the person's own focus is
// in it), faded out, closed at its X, and an older one taken away by a newer; the list a person opens kept in a cookie
// for the next load (one open at a time is the browser's own `<details name>`); an empty New task… sending nothing.
(() => {
  // the no answer message: what happened, and that the outcome is not known (the to-do app's copy words, Dropped
  // Connection's example, but its Check again, which this page does not offer yet)
  const NO_ANSWER = "No connection. That may not have gone through. Your words are still here.";
  const calls = () => document.querySelectorAll("[fx-action] button, [fx-action] input, button[fx-action]");
  const takes = (c) => c && c !== document.body && c.isConnected && !c.disabled && !c.closest("[inert]");
  let held = "";
  let closed = [];
  document.addEventListener("fx:before", () => {
    held = document.activeElement?.id ?? "";
    closed = [...document.querySelectorAll("details[id^='open-']:not([open])")].map((d) => d.id);
    calls().forEach((c) => { if (!c.disabled) { c.disabled = true; c.dataset.guarded = ""; } });
  });
  // a reply that names a new address: go there, and swap nothing
  document.addEventListener("fx:after", (e) => {
    const to = e.detail.cfg.response.headers.get("FX-Location");
    if (to) { e.preventDefault(); location.assign(to); return; }
    // an open Sharing the reply draws and does not keep open (the confirm step over the page) goes before the swap,
    // so it never stands over the confirm while the swap's transition plays
    const text = e.detail.cfg.text ?? "";
    document.querySelectorAll("[data-sharing]").forEach((pop) => {
      const tag = new RegExp(`<section id="${pop.id}"[^>]*>`).exec(text)?.[0];
      if (tag && !tag.includes("data-show") && pop.matches(":popover-open")) pop.hidePopover();
    });
  });
  const refocus = () => {
    if (takes(document.activeElement)) return;
    const h = held && document.getElementById(held);
    (takes(h) ? h : document.querySelector("[autofocus]"))?.focus();
  };
  document.addEventListener("fx:finally", () => {
    document.querySelectorAll("[data-guarded]").forEach((c) => { c.disabled = false; delete c.dataset.guarded; });
    refocus();
  });
  // fixi swaps after fx:finally; a swap that replaced the control (an add's reply) or took it away (a delete's X, an
  // Undo) leaves focus nowhere, so again. A reply that marks a control autofocus inside what it redrew (an added task's
  // field, a new list's, the Undo, the restored task's checkbox, an edit's first field) moves focus there, unless the
  // person has put focus somewhere else meanwhile.
  document.addEventListener("fx:swapped", (e) => {
    closed.forEach((id) => document.getElementById(id)?.removeAttribute("open"));
    dates(); toasts(); sharing(); confirms();
    const t = e.detail.cfg.target, piece = t.isConnected ? t : document.getElementById(t.id);
    const a = piece?.matches("[autofocus]") ? piece : piece?.querySelector("[autofocus]");
    const moved = takes(document.activeElement) && document.activeElement.id !== held;
    if (takes(a) && !moved) a.focus(); else refocus();
  });
  document.addEventListener("fx:error", (e) => {
    const status = e.target.closest("section")?.querySelector("[role=status]");
    if (status) { status.textContent = NO_ANSWER; status.className = status.className.replace("sr-only", "text-destructive"); }
  });
  document.addEventListener("click", (e) => {
    // a tap on a list's name edits it in place, and opens or closes nothing: the arrow does that
    if (e.target.closest?.("summary [data-words]")) { e.preventDefault(); return; }
    const shut = e.target.closest?.("[data-toast-close]");
    if (shut) { fade(shut.closest("[data-toast]")); return; }
    const step = e.target.closest?.("[data-month-step]");
    if (step) { const pop = step.closest("[data-date-picker]"); pop.dataset.month = step.dataset.monthStep; picker(pop); fit(pop); return; }
    const eye = e.target.closest?.("[data-eye]");
    if (eye) {
      const field = document.getElementById(eye.dataset.eye);
      const show = field.type === "password";
      field.type = show ? "text" : "password";
      eye.setAttribute("aria-pressed", String(show));
      eye.setAttribute("aria-label", show ? "Hide password" : "Show password");
      return;
    }
    const jump = e.target.closest?.("label[for^='add-']");
    if (jump) document.getElementById(jump.htmlFor)?.closest("details")?.setAttribute("open", "");
    // a tap of a control in an open menu takes the menu away, the focus left to the control's own call or link
    const item = e.target.closest?.("[popover] a, [popover] button");
    if (item && !item.closest("[data-sharing]")) item.closest("[popover]")?.hidePopover?.();
  });
  const buttonOf = (menu) => document.querySelector(`[popovertarget="${menu.id}"]`);
  // placed before it shows (beforetoggle), so it never draws anywhere else: its top under the button, its right edge on
  // the button's
  const place = (menu, b) => {
    const r = b.getBoundingClientRect();
    menu.style.top = `${Math.round(r.bottom + 4)}px`;
    menu.style.right = `${Math.max(8, Math.round(document.documentElement.clientWidth - r.right))}px`;
    // one wider than the room left of its button's right edge (Sharing, on a phone) keeps 8 px off the window's left
    // edge, moved before the frame is drawn
    requestAnimationFrame(() => {
      const w = menu.getBoundingClientRect();
      if (w.width && w.left < 8) menu.style.right = `${Math.max(8, Math.round(document.documentElement.clientWidth - 8 - w.width))}px`;
      fit(menu);
    });
  };
  // the date picker, its height capped at the window's (design round pass 2), moved up where its foot would pass the
  // window's, so every day and No date can be reached on a short window; before the frame, and again as it opens
  const fit = (menu) => {
    if (!menu.hasAttribute("data-date-picker")) return;
    const w = menu.getBoundingClientRect();
    if (w.height && w.bottom > innerHeight - 8) menu.style.top = `${Math.max(8, Math.round(innerHeight - 8 - w.height))}px`;
  };
  document.addEventListener("beforetoggle", (e) => {
    const menu = e.target, b = menu instanceof HTMLElement && menu.hasAttribute("popover") ? buttonOf(menu) : null;
    if (e.newState !== "open" || !b) return;
    if (menu.hasAttribute("data-date-picker")) { delete menu.dataset.month; picker(menu); }
    place(menu, b);
  }, true);
  // Sharing after a reply: open where the server marks it, closed where not, and placed again, since the morph takes
  // the server's attributes and so the placing's style
  const sharing = () => document.querySelectorAll("[data-sharing]").forEach((pop) => {
    const b = buttonOf(pop), want = "show" in pop.dataset && !pop.closest("[inert]") && b;
    // a field or a button the reply marks autofocus inside it takes focus once it shows (the browser skips autofocus
    // on a hidden popover)
    if (want && !pop.matches(":popover-open")) { pop.showPopover(); pop.querySelector("[autofocus]")?.focus(); }
    else if (want) place(pop, b);
    else if (!want && pop.matches(":popover-open")) pop.hidePopover();
  });
  // a confirm (delete list's, invite's) the server draws open is made modal once it lands, so focus stays in it and Esc
  // closes it (the design round's pass 2): showModal needs it closed first, and keeps the focus on its autofocus, Cancel.
  // Esc is its Cancel: the browser's cancel is let go only through Cancel's own call, which draws the page without it.
  const confirms = () => document.querySelectorAll("dialog[data-confirm]").forEach((d) => {
    if (d.matches(":modal")) return;
    d.close();
    d.showModal();
  });
  document.addEventListener("cancel", (e) => {
    const d = e.target;
    if (!(d instanceof HTMLDialogElement) || !d.hasAttribute("data-confirm")) return;
    e.preventDefault();
    d.querySelector("[id*='confirm-cancel-']")?.click();
  }, true);
  document.addEventListener("toggle", (e) => {
    // a list opened: the one the person opened last, kept for the next load
    const d = e.target;
    if (d instanceof HTMLDetailsElement && d.name === "lists" && d.open) {
      const id = d.closest("[data-list]")?.dataset.list;
      if (id) document.cookie = `todo_open=${encodeURIComponent(id)}; path=/; max-age=31536000; samesite=lax`;
      return;
    }
    const menu = e.target;
    if (!(menu instanceof HTMLElement) || !menu.hasAttribute("popover")) return;
    if (e.newState === "open") fit(menu);
    const b = buttonOf(menu);
    if (e.newState === "closed" && b && b.isConnected) {
      // focus moved to no other control after the tap or the press that took the menu away: back on its button
      const f = document.activeElement;
      if (!f || f === document.body || menu.contains(f)) b.focus();
    }
  }, true);

  // ---- words edited in place: a task's words and a list's name (the words bullet)
  const commit = (w) => {
    const v = w.textContent.trim(), list = w.dataset.words.startsWith("name-value-");
    if ((!v && !list) || v === w.dataset.was) { w.textContent = w.dataset.was; if (document.activeElement === w) w.blur(); return; }
    document.getElementById(w.dataset.words).value = v;   // a blank list name takes the next free letter (the server's)
    w.dataset.saving = "";
    w.blur();
    w.closest("form").requestSubmit();
  };
  document.addEventListener("keydown", (e) => {
    const w = e.target.closest?.("[data-words]");
    if (!w) return;
    if (e.key === "Enter") { e.preventDefault(); commit(w); }
    else if (e.key === "Escape") { e.preventDefault(); w.textContent = w.dataset.was; w.dataset.saving = ""; w.blur(); delete w.dataset.saving; }
  });
  // a space typed in a list's name stays in the name, and opens or closes nothing
  document.addEventListener("keyup", (e) => { if (e.key === " " && e.target.closest?.("summary [data-words]")) e.preventDefault(); });
  document.addEventListener("focusout", (e) => {
    const w = e.target.closest?.("[data-words]");
    if (w && !("saving" in w.dataset)) commit(w);
    else if (w) delete w.dataset.saving;
  });
  // an empty New task… sends nothing and says nothing (the comp's rule 21)
  document.addEventListener("fx:config", (e) => {
    const f = e.target;
    if (f.matches?.("form[id^='add-form-']") && !f.elements.description.value.trim()) e.preventDefault();
  });

  // ---- dates in the reader's own day (the date bullet), with Temporal: the browser's, or the polyfill
  const D = () => window.todoDates;
  const withTemporal = (go) => {
    if (window.Temporal) return go();
    const s = document.createElement("script");
    s.src = "/temporal.js";
    s.onload = go;
    document.head.append(s);
  };
  const dates = () => {
    if (!window.Temporal || !D()) return;
    const tz = D().zone(), now = D().today(tz);
    document.querySelectorAll("time[data-day]").forEach((t) => { t.textContent = D().words(t.dataset.day, now); });
  };
  // the design round's buttons (council assets/design/component-picks.md): a shortcut 40px high with 16px words, a day
  // a 40px square, as every button and icon button is
  const PICK = "inline-flex h-10 w-full items-center rounded-md px-4 text-left text-base hover:bg-accent focus-visible:bg-accent outline-none cursor-pointer touch-manipulation";
  const CELL = "grid size-10 place-items-center rounded-md text-sm tabular-nums hover:bg-accent focus-visible:ring-[3px] focus-visible:ring-ring/50 outline-none cursor-pointer touch-manipulation";
  const esc = (x) => String(x).replace(/[&<>"]/g, (c) => `&#${c.charCodeAt(0)};`);
  // the date picker (the date bullet): the due day, or today where there is none, already picked, the shortcuts, the
  // month calendar; each choice a button of the row's form, whose post is set due date with that day; No date the
  // server's own button
  const picker = (pop) => {
    if (!window.Temporal || !D()) return;
    const body = pop.querySelector("[data-date-body]");
    const tz = D().zone(), now = D().today(tz), start = D().weekStart(), due = pop.dataset.datePicker;
    const [y, m] = (pop.dataset.month || now.slice(0, 7)).split("-").map(Number);
    const cal = D().month(y, m, start);
    const prev = m === 1 ? `${y - 1}-12` : `${y}-${String(m - 1).padStart(2, "0")}`;
    const next = m === 12 ? `${y + 1}-01` : `${y}-${String(m + 1).padStart(2, "0")}`;
    // the solid fill on the picked day, the task's due day, or today where it has none; today, where it is not the
    // picked day, shadcn/ui Calendar's quiet tint (the design round's pass 2)
    const picked = due || now;
    const cell = (d) => d === null ? `<span class="size-10"></span>`
      : `<button name="due day" value="${d}" class="${CELL} ${d === picked ? "bg-primary text-primary-foreground hover:bg-primary/90" : d === now ? "bg-accent text-accent-foreground" : ""}"`
        + ` aria-label="${esc(d)}"${d === now ? ` aria-current="date"` : ""}${d === picked ? ` data-picked` : ""}${d === due ? ` aria-pressed="true"` : ""}>${Number(d.slice(8))}</button>`;
    body.innerHTML = D().picks(now, start).map(([w, d]) => `<button name="due day" value="${d}" class="${PICK}" data-pick="${esc(w)}">${esc(w)}</button>`).join("")
      + `<p class="flex items-center justify-between pt-1 text-base font-medium">`
      + `<button type="button" data-month-step="${prev}" aria-label="Previous month" class="${CELL}">‹</button>`
      + `<span data-month-name>${esc(cal.name)}</span>`
      + `<button type="button" data-month-step="${next}" aria-label="Next month" class="${CELL}">›</button></p>`
      + `<p class="grid grid-cols-7 justify-items-center text-xs text-muted-foreground">${cal.heads.map((h) => `<span>${h}</span>`).join("")}</p>`
      + cal.weeks.map((w) => `<p class="grid grid-cols-7 justify-items-center">${w.map(cell).join("")}</p>`).join("");
  };

  // ---- the toast (the X bullet): fades in (CSS), stays 6 seconds, the time paused while the pointer is on it or the
  // person's own focus is in it, fades out; its X closes it at once with the same fade; a newer takes an older's place
  const fade = (t) => {
    if (!t || "fading" in t.dataset) return;
    t.dataset.fading = "";
    clearInterval(t.__tick);
    setTimeout(() => t.remove(), 200);
  };
  const toasts = () => {
    const all = [...document.querySelectorAll("[data-toast]")];
    const fresh = all.filter((t) => !t.__tick && !("fading" in t.dataset));
    if (!fresh.length) return;
    all.filter((t) => !fresh.includes(t)).forEach(fade);
    fresh.slice(0, -1).forEach(fade);
    const t = fresh[fresh.length - 1];
    let left = 6000;
    t.__tick = setInterval(() => {
      const held = t.matches(":hover") || !!t.querySelector(":focus-visible");
      if (!held) left -= 250;
      if (left <= 0) fade(t);
    }, 250);
  };

  // ---- set my place (the set my place row), once on the load of a page that draws a date: the time zone the browser
  // reads with Temporal and the week start its locale gives; the reply redraws the piece the page names
  document.addEventListener("DOMContentLoaded", () => {
    toasts(); sharing(); confirms();
    withTemporal(() => {
      dates();
      const place = document.getElementById("place");
      if (!place || !place.__fixi || !D()) return;
      place.elements["time zone"].value = D().zone();
      place.elements["week start"].value = D().weekStart();
      place.requestSubmit();
    });
  });
})();

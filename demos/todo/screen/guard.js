// ai-built: the pages' guard (screen.sdd). From the tap that makes a call until its reply, every control on the page
// that makes a call is off. The reply swaps or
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
//a page where this does not run shows only the layout's notice, "Javascript Required".
// The menus (a list's ⋯ and the you menu) are the browser's own popovers, which close on a tap outside them, on Escape
// and on a second tap of their button with no script (Contact Layer Operation 98, 99, 101); the browser places every
// popover under its button, its right edge on the button's, and above it or within the window where it has no room
// (screen.css's `pop`, CSS anchor positioning; the design round's pass 3), and no line here places one; these lines
// close a menu on a tap of a control in it (Operation 102), and put focus back on its button where focus went to no
// other control (Operation 100).
// Sharing (the task row comp's rule 23e and f, the third pass) is a popover too, under the circles or Share, opened by
// them or by ⋯'s Sharing with no call; a tap of a control in it (Cancel, Send invite) leaves it open, and after every
// reply it stands open where the server marks it `data-show` (an invite, a cancel, a refused email) and is closed
// where it does not.
// The task row (library/apps/shared-todo/index.md at 1b6778f3; the task row comp): a task's words and a list's name
// edit in place, Enter or a tap outside saving them by the form beside them, Esc putting the old words back and calling
// nothing; the date's words drawn in the reader's own day with Temporal (dates.js; temporal-polyfill loaded where the
// browser has none), and the date picker drawn in its popover as it opens; set my place sent once on the load of a page
// that draws a date; the toast faded in, held 6 seconds (paused while the pointer is on it or the person's own focus is
// in it), faded out, closed at its X, and an older one taken away by a newer; the list a person opens kept in a cookie
// for the next load (one open at a time is the browser's own `<details name>`); an empty New task… sending nothing.
// No answer (Dropped Connection; the settings table's reply window, which the page hands over in its `reply-window`
// meta): a call that gets no answer inside the window is given up by the platform, `AbortSignal.timeout`, with no timer
// of ours, and comes to fx:error as a call that met no answer, as one that could not leave the page does at once. Its
// message is the page's own template (`no-answer`: the words, and on a page that has a read the line "Tap Check again
// when you are back." and Check again), put beside the control that made the call. A late reply is never shown. On a
// page that has a read the page is then unconfirmed: every other control that makes a call stays off (Unconfirmed 1)
// until Check again's call answers the page's records, when the messages go and the controls come on (Unconfirmed 3);
// where it meets no answer too, or answers without the records, the message stays and Check again takes a tap
// (Unconfirmed 5). A page that has no read has none of this: its controls come on at once.
(() => {
  const windowMs = () => 1000 * Number(document.querySelector("meta[name=reply-window]")?.content);
  let unconfirmed = false;
  const calls = () => document.querySelectorAll("[fx-action] button, [fx-action] input, button[fx-action]");
  const takes = (c) => c && c !== document.body && c.isConnected && !c.disabled && !c.closest("[inert]");
  let held = "";
  let closed = [];
  document.addEventListener("fx:before", () => {
    held = document.activeElement?.id ?? "";
    closed = [...document.querySelectorAll("details[id^='open-']:not([open])")].map((d) => d.id);
    calls().forEach((c) => { if (!c.disabled) { c.disabled = true; c.dataset.guarded = ""; } });
  });
  // the lists the person closed stay closed through the swap itself: fixi sends fx:swapped only after the view transition
  // has finished, and the reply draws the list the cookie names open, so closing them there left a closed list open for
  // the whole transition (measured, 318 ms of 793). The same update closes them, before the new state is drawn.
  document.addEventListener("fx:config", (e) => {
    const cfg = e.detail.cfg, run = cfg.transition;
    cfg.signal = AbortSignal.timeout(windowMs());
    cfg.checkAgain = e.target.matches?.("[data-check-again]") ?? false;
    if (typeof run !== "function") return;
    cfg.transition = (update) => run(() => { const out = update(); closed.forEach((id) => document.getElementById(id)?.removeAttribute("open")); return out; });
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
    // while the page is unconfirmed every control but Check again stays off, held apart from the ones a call turned off
    document.querySelectorAll("[data-guarded]").forEach((c) => {
      delete c.dataset.guarded;
      if (unconfirmed && !c.matches("[data-check-again]")) c.dataset.held = ""; else c.disabled = false;
    });
    refocus();
  });
  // Check again's reply that carries the page's records ends it; one that does not is no answer of the read, the
  // message stays and nothing is drawn
  document.addEventListener("fx:after", (e) => {
    const cfg = e.detail.cfg;
    if (cfg.checkAgain && !e.defaultPrevented && !(cfg.response.ok && / data-records[=\s>]/.test(cfg.text ?? ""))
        && !cfg.response.headers.get("FX-Location")) e.preventDefault();
  });
  // fixi swaps after fx:finally; a swap that replaced the control (an add's reply) or took it away (a delete's X, an
  // Undo) leaves focus nowhere, so again. A reply that marks a control autofocus inside what it redrew (an added task's
  // field, a new list's, the Undo, the restored task's checkbox, an edit's first field) moves focus there, unless the
  // person has put focus somewhere else meanwhile.
  document.addEventListener("fx:swapped", (e) => {
    closed.forEach((id) => document.getElementById(id)?.removeAttribute("open"));
    if (e.detail.cfg.checkAgain) {
      unconfirmed = false;
      document.querySelectorAll("[data-held]").forEach((c) => { c.disabled = false; delete c.dataset.held; });
    }
    dates(); toasts(); sharing(); confirms();
    const t = e.detail.cfg.target, piece = t.isConnected ? t : document.getElementById(t.id);
    const a = piece?.matches("[autofocus]") ? piece : piece?.querySelector("[autofocus]");
    const moved = takes(document.activeElement) && document.activeElement.id !== held;
    if (takes(a) && !moved) a.focus(); else refocus();
  });
  document.addEventListener("fx:error", (e) => {
    const no = document.getElementById("no-answer");
    if (e.detail.cfg.checkAgain) return; // Check again met no answer: the message stands and it takes a tap
    // beside the control that made the call, else at the top of the page's main region
    const status = e.target.closest("section")?.querySelector("[role=status]") ?? document.querySelector("main [role=status]");
    if (status && no) {
      status.replaceChildren(no.content.cloneNode(true));
      status.className = status.className.replace("sr-only", "text-destructive");
    }
    if (no?.content.querySelector("[data-check-again]")) unconfirmed = true;
  });
  document.addEventListener("click", (e) => {
    // a tap on a list's name edits it in place, and opens or closes nothing: the arrow does that
    if (e.target.closest?.("summary [data-words]")) { e.preventDefault(); return; }
    const shut = e.target.closest?.("[data-toast-close]");
    if (shut) { fade(shut.closest("[data-toast]")); return; }
    const step = e.target.closest?.("[data-month-step]");
    if (step) { const pop = step.closest("[data-date-picker]"); pop.dataset.month = step.dataset.monthStep; picker(pop); return; }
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
    // (a name the Assignee control greys out, `aria-disabled`, is no control to tap: it takes nothing away)
    if (item && !item.closest("[data-sharing]") && item.getAttribute("aria-disabled") !== "true") item.closest("[popover]")?.hidePopover?.();
  });
  // Sharing opens from Share in ⋯'s menu and is anchored to ⋯, so ⋯ is its button (focus returns there; the list is open)
  const buttonOf = (menu) => menu.hasAttribute("data-sharing")
    ? document.getElementById(`menu-button-${menu.id.slice("sharing-".length)}`)
    : document.querySelector(`[popovertarget="${menu.id}"]`);
  // the date picker drawn before it shows (beforetoggle), so it never draws empty
  document.addEventListener("beforetoggle", (e) => {
    const pop = e.target;
    if (e.newState === "open" && pop instanceof HTMLElement && pop.hasAttribute("data-date-picker")) { delete pop.dataset.month; picker(pop); }
  }, true);
  // Sharing after a reply: open where the server marks it, closed where not
  const sharing = () => document.querySelectorAll("[data-sharing]").forEach((pop) => {
    const b = buttonOf(pop), want = "show" in pop.dataset && !pop.closest("[inert]") && b;
    // a field or a button the reply marks autofocus inside it takes focus once it shows (the browser skips autofocus
    // on a hidden popover)
    if (want && !pop.matches(":popover-open")) { pop.showPopover(); pop.querySelector("[autofocus]")?.focus(); }
    else if (!want && pop.matches(":popover-open")) pop.hidePopover();
  });
  // a confirm (delete list's, delete account's) the server draws open is made modal once it lands, so focus stays in it and Esc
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
  // an outside click is Cancel, as Esc is: the dialog's padding is its inner box's, so a click landing on the dialog
  // itself is a click on its backdrop
  document.addEventListener("click", (e) => {
    const d = e.target;
    if (d instanceof HTMLDialogElement && d.hasAttribute("data-confirm")) d.querySelector("[id*='confirm-cancel-']")?.click();
  });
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
  // an empty New task… sends nothing and says nothing (the comp's rule 21); an empty Send invite and an empty Add AI the same (the design
  // round's pass 4: no words, no call). The browser's own check (`required`) would say something, so not it
  document.addEventListener("fx:config", (e) => {
    const f = e.target;
    if (f.matches?.("form[id^='add-form-']") && !f.elements.description.value.trim()) e.preventDefault();
    if (f.matches?.("form[id^='invite-']") && f.elements.email && !f.elements.email.value.trim()) e.preventDefault();
    // an empty Add AI the same: no call
    if (f.matches?.("form[id^='add-ai-']") && !f.elements.namedItem("name")?.value.trim()) e.preventDefault();
  });
  // words edited in place show the focus ring on keyboard focus alone (the design round's pass 4; rules 5 and 7: no box
  // while a tap edits them). Checked first, the browser's own :focus-visible: it matches every focus of words that take
  // typing, a tap's as well, so it cannot tell the two apart; a tap's focus is marked here, and the ring skips it
  // (screen.css)
  document.addEventListener("pointerdown", (e) => {
    const w = e.target.closest?.("[data-words]");
    if (w) w.dataset.pointer = "";
  });
  document.addEventListener("focusout", (e) => { if (e.target.dataset && "pointer" in e.target.dataset) delete e.target.dataset.pointer; });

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
  // the shortcuts: a ghost button, the picks' 40px with 16px words (council assets/design/component-picks.md), the focus
  // ring 3:1 (the design round's pass 4)
  const RING = "focus-visible:ring-[3px] focus-visible:ring-muted-foreground dark:focus-visible:ring-ring outline-none";
  const PICK = `col-start-1 inline-flex w-full items-center rounded-md px-3 py-2 text-left text-base hover:bg-muted hover:text-foreground dark:hover:bg-muted/50 cursor-pointer touch-manipulation ${RING}`;
  // the month, shadcn/ui's Calendar as Vega ships it (the design round's pass 4, global rule 20a): its cell 2rem
  // (--cell-size), its radius the theme's md; a day a ghost button, 14px, today on the muted fill, the picked day the
  // solid primary, the days of the months either side shown in the muted foreground (showOutsideDays); the weekdays
  // 0.8rem in the muted foreground; the month's name 14px, 500, between Lucide's chevron-left and chevron-right
  const CELL = `inline-flex size-8 items-center justify-center rounded-md text-sm leading-none font-normal tabular-nums hover:bg-muted hover:text-foreground dark:hover:bg-muted/50 cursor-pointer touch-manipulation ${RING}`;
  const CHEVRON = (d) => `<svg viewBox="0 0 24 24" class="size-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg>`;
  const esc = (x) => String(x).replace(/[&<>"]/g, (c) => `&#${c.charCodeAt(0)};`);
  // the date picker (the date bullet): the due day, or today where there is none, already picked, the shortcuts, the
  // month calendar; each choice a button of the row's form, whose post is set due date with that day; No date the
  // server's own button. A day's button says its number alone, as the calendar prints it (no label over it)
  const picker = (pop) => {
    if (!window.Temporal || !D()) return;
    const body = pop.querySelector("[data-date-body]");
    const tz = D().zone(), now = D().today(tz), start = D().weekStart(), due = pop.dataset.datePicker;
    const [y, m] = (pop.dataset.month || now.slice(0, 7)).split("-").map(Number);
    const cal = D().month(y, m, start);
    const prev = m === 1 ? `${y - 1}-12` : `${y}-${String(m - 1).padStart(2, "0")}`;
    const next = m === 12 ? `${y + 1}-01` : `${y}-${String(m + 1).padStart(2, "0")}`;
    // the solid fill on the picked day, the task's due day, or today where it has none; today, where it is not the
    // picked day, Calendar's muted fill
    const picked = due || now;
    const cell = (d, k, w) => {
      const outside = cal.weeks[w][k] === null;
      return `<button name="due day" value="${d}" class="${CELL} ${d === picked ? "bg-primary text-primary-foreground hover:bg-primary hover:text-primary-foreground" : d === now ? "bg-muted text-foreground" : outside ? "text-muted-foreground" : ""}"`
        + `${d === now ? ` aria-current="date"` : ""}${d === picked ? ` data-picked` : ""}${d === due ? ` aria-pressed="true"` : ""}${outside ? ` data-outside` : ""}>${Number(d.slice(8))}</button>`;
    };
    // two columns (the task row comp's rule 28): the shortcuts at the left, the month at the right, a thin line between,
    // each shortcut on a calendar row's line (Today with the month's name, the last with the last week); the grid is the
    // popover's, so these are its cells in row order, and No date, the server's own button, takes the last row of the left
    const picks = D().picks(now, start);
    const right = [
      `<p class="col-start-2 relative flex items-center justify-center border-l py-2.5 pl-3 text-sm leading-5 select-none" data-month-name>${esc(cal.name)}`
        + `<span class="absolute inset-y-0 right-0 left-3 flex items-center justify-between">`
        + `<button type="button" data-month-step="${prev}" aria-label="Previous month" class="${CELL} p-0">${CHEVRON("m15 18-6-6 6-6")}</button>`
        + `<button type="button" data-month-step="${next}" aria-label="Next month" class="${CELL} p-0">${CHEVRON("m9 18 6-6-6-6")}</button></span></p>`,
      `<p class="col-start-2 flex border-l py-2.5 pl-3 text-[0.8rem] leading-5">${cal.heads.map((h) => `<span class="flex-1 rounded-md text-center font-normal text-muted-foreground select-none">${h}</span>`).join("")}</p>`,
      ...cal.days.map((w, i) => `<p class="col-start-2 flex border-l py-1 pl-3">${w.map((d, k) => cell(d, k, i)).join("")}</p>`),
    ];
    pop.dataset.rows = String(right.length);
    body.innerHTML = right.map((r, i) => {
      const last = i === right.length - 1;
      const left = last ? "" : i < picks.length
        ? `<button name="due day" value="${picks[i][1]}" class="${PICK}" data-pick="${esc(picks[i][0])}">${esc(picks[i][0])}</button>` : `<span class="col-start-1"></span>`;
      return left + r;
    }).join("");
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

  // ---- Copy, an AI's key beside its field (ai-member-comp): the field's value to the clipboard; the button says so
  document.addEventListener("click", (e) => {
    const b = e.target.closest?.("[data-copy]");
    if (!b) return;
    const field = document.getElementById(b.dataset.copy);
    if (!field) return;
    field.select();
    try { navigator.clipboard.writeText(field.value); } catch { document.execCommand?.("copy"); }
    b.textContent = "Copied";
  });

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

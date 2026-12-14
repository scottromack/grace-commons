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
    if (to) { e.preventDefault(); location.assign(to); }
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
    if (item) item.closest("[popover]")?.hidePopover?.();
  });
  const buttonOf = (menu) => document.querySelector(`[popovertarget="${menu.id}"]`);
  // placed before it shows (beforetoggle), so it never draws anywhere else: its top under the button, its right edge on
  // the button's
  document.addEventListener("beforetoggle", (e) => {
    const menu = e.target, b = menu instanceof HTMLElement && menu.hasAttribute("popover") ? buttonOf(menu) : null;
    if (e.newState !== "open" || !b) return;
    const r = b.getBoundingClientRect();
    menu.style.top = `${Math.round(r.bottom + 4)}px`;
    menu.style.right = `${Math.max(8, Math.round(document.documentElement.clientWidth - r.right))}px`;
  }, true);
  document.addEventListener("toggle", (e) => {
    const menu = e.target;
    if (!(menu instanceof HTMLElement) || !menu.hasAttribute("popover")) return;
    const b = buttonOf(menu);
    if (e.newState === "closed" && b && b.isConnected) {
      // focus moved to no other control after the tap or the press that took the menu away: back on its button
      const f = document.activeElement;
      if (!f || f === document.body || menu.contains(f)) b.focus();
    }
  }, true);
})();

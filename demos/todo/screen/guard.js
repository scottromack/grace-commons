// ai-built: the page's guard (screen.sdd). From the tap that makes a call until its reply, every control on the page
// that makes a call is off (Scott, 2026-12-01 5:25 PM Central: "Any button on click goes guarded"). The reply swaps or
// morphs the piece in, its controls on; a call that gets no reply turns them back on and says so, keeping what the
// person typed. No timer, no double-click listener: a second tap meets a control that is off. A control that was
// already off is left alone, so a call with no reply never turns it on. The browser takes focus from a control it
// turns off, so after the reply the guard puts focus back on the control that had it, by its id (screen.sdd), where
// focus has gone nowhere else meanwhile; where that control is gone or inert (a confirm opened or closed), focus goes
// to the control the reply marks autofocus, which the browser itself honours only on a page's first load.
(() => {
  const calls = () => document.querySelectorAll("[fx-action] button, [fx-action] input, button[fx-action]");
  const takes = (c) => c && c !== document.body && c.isConnected && !c.disabled && !c.closest("[inert]");
  let held = "";
  document.addEventListener("fx:before", () => {
    held = document.activeElement?.id ?? "";
    calls().forEach((c) => { if (!c.disabled) { c.disabled = true; c.dataset.guarded = ""; } });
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
  // fixi swaps after fx:finally; a swap that replaced the control (an add's reply) or made it inert (a confirm opened)
  // or took it away (a confirm closed) leaves focus nowhere, so again
  document.addEventListener("fx:swapped", refocus);
  document.addEventListener("fx:error", (e) => {
    const status = e.target.closest("section")?.querySelector("[role=status]");
    if (status) { status.textContent = "No connection. That was not saved."; status.className = status.className.replace("sr-only", "text-destructive"); }
  });
})();

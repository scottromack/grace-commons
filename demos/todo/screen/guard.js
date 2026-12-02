// ai-built: the page's guard (screen.sdd). From the tap that makes a call until its reply, every control on the page
// that makes a call is off (Scott, 2026-12-01 5:25 PM Central: "Any button on click goes guarded"). The reply swaps or
// morphs the piece in, its controls on; a call that gets no reply turns them back on and says so, keeping what the
// person typed. No timer, no double-click listener: a second tap meets a control that is off. A control that was
// already off is left alone, so a call with no reply never turns it on. The browser takes focus from a control it
// turns off, so after the reply the guard puts focus back on the control that had it, by its id (screen.sdd), where
// focus has gone nowhere else meanwhile.
(() => {
  const calls = () => document.querySelectorAll("[fx-action] button, [fx-action] input, button[fx-action]");
  let held = "";
  document.addEventListener("fx:before", () => {
    held = document.activeElement?.id ?? "";
    calls().forEach((c) => { if (!c.disabled) { c.disabled = true; c.dataset.guarded = ""; } });
  });
  const refocus = () => { if (held && (!document.activeElement || document.activeElement === document.body)) document.getElementById(held)?.focus(); };
  document.addEventListener("fx:finally", () => {
    document.querySelectorAll("[data-guarded]").forEach((c) => { c.disabled = false; delete c.dataset.guarded; });
    refocus();
  });
  // fixi swaps after fx:finally; a swap that replaced the control (an add's reply) leaves focus nowhere, so again
  document.addEventListener("fx:swapped", refocus);
  document.addEventListener("fx:error", (e) => {
    const status = e.target.closest("section")?.querySelector("[role=status]");
    if (status) { status.textContent = "No connection. That was not saved."; status.className = status.className.replace("sr-only", "text-destructive"); }
  });
})();

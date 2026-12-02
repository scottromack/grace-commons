// ai-built: the page's guard (screen.sdd). From the tap that makes a call until its reply, every control on the page
// that makes a call is off (Scott, 2026-12-01 5:25 PM Central: "Any button on click goes guarded"). The reply swaps
// in a fresh piece, whose controls are on; a call that gets no reply turns them back on and says so, keeping what
// the person typed. No timer, no double-click listener: a second tap meets a control that is off. A control that was
// already off (a done task's checkbox) is left alone, so a call with no reply never turns it on.
(() => {
  const calls = () => document.querySelectorAll("[fx-action] button, [fx-action] input, button[fx-action]");
  document.addEventListener("fx:before", () => calls().forEach((c) => { if (!c.disabled) { c.disabled = true; c.dataset.guarded = ""; } }));
  document.addEventListener("fx:finally", () =>
    document.querySelectorAll("[data-guarded]").forEach((c) => { c.disabled = false; delete c.dataset.guarded; }));
  document.addEventListener("fx:error", (e) => {
    const status = e.target.closest("section")?.querySelector("[role=status]");
    if (status) { status.textContent = "No connection. That was not saved."; status.className = status.className.replace("sr-only", "text-destructive"); }
  });
})();

// ai-built: the redrawn piece morphed in (screen.sdd): a reply fixi asks to swap as `morph` goes to idiomorph, which
// keeps every node whose id the reply carries again, and with it focus and typed words. Two things the server cannot
// know stay as the browser has them: a dialog's open attribute (one the person opened) and an input's typed value.
document.addEventListener("fx:config", (e) => {
  if (e.detail.cfg.swap !== "morph") return;
  e.detail.cfg.swap = (cfg) => Idiomorph.morph(cfg.target, cfg.text, { morphStyle: "outerHTML", callbacks: {
    beforeAttributeUpdated: (name, el, how) => !(name === "open" && how === "remove") && !(name === "value" && el.localName === "input"),
  } });
});

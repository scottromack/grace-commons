/**
 * front.js: the front's one small script (unit `site: the front and the docs split, Home first`; Scott, 2026-12-09
 * 12:27 PM Central: "a little javascript replaces the 'alt' style text with a properly styled popover").
 *
 * Each bar link carries its sentence as its title, which reads with no script. Here the title becomes a styled
 * popover (the browser's own Popover API), shown on hover and on keyboard focus, hidden on leaving, on blur and on
 * Escape, and named as the link's description. A browser without the Popover API keeps the title.
 *
 * The popover is as wide as its sentence (Scott, 2026-12-09 3:03 PM Central: "the popovers should be min-width:
 * max-content or something"): `w-max`, so the sentence sits on one line, capped at the viewport's width less the page's
 * side padding (px-6 on each side, --spacing(12) in all), so it wraps only where a line cannot fit, on a phone. A
 * min-width would lose to the cap (CSS lets min-width win over max-width), so the width is set and the cap holds. It is
 * the docs' search panel (the theme's components/search_header.html, .search-results): its padding (p-6, a raised card's
 * on the front), its border, background, shadow and size of text, and its fade, opacity and a lift of -translate-y-1
 * over duration-200 by transition-discrete and @starting-style; under reduced motion it does not move. It sits clear of
 * the page's side padding, read from the page itself.
 *
 * A hero video, when a page has one, plays muted only where the reader has not asked for reduced motion, and its
 * button pauses and plays it; under reduced motion it never plays and the poster still stands alone.
 */
;(function () {
  "use strict";

  if (typeof HTMLElement !== "undefined" && "popover" in HTMLElement.prototype) {
    document.querySelectorAll("a[data-front-say]").forEach(function (link, i) {
      var say = link.getAttribute("title");
      if (!say) return;
      var tip = document.createElement("div");
      tip.id = "front-say-" + i;
      tip.setAttribute("popover", "manual");
      tip.setAttribute("role", "tooltip");
      tip.className =
        "m-0 w-max max-w-[calc(100vw-(--spacing(12)))] rounded-lg border bg-white p-6 text-sm text-neutral-900 shadow-lg [inset:auto] " +
        "-translate-y-1 opacity-0 transition-[opacity,translate,display] transition-discrete duration-200 " +
        "open:translate-y-0 open:opacity-100 open:starting:-translate-y-1 open:starting:opacity-0 motion-reduce:transition-none";
      tip.textContent = say;
      document.body.appendChild(tip);
      link.removeAttribute("title");
      link.setAttribute("aria-describedby", tip.id);

      function show() {
        if (tip.matches(":popover-open")) return;
        tip.showPopover();
        var r = link.getBoundingClientRect();
        var w = tip.offsetWidth;
        var main = document.getElementById("main-content");
        var gutter = main ? parseFloat(getComputedStyle(main).paddingLeft) || 0 : 0;
        var vw = document.documentElement.clientWidth;
        var left = Math.max(gutter, Math.min(r.left + r.width / 2 - w / 2, vw - w - gutter));
        tip.style.left = left + "px";
        tip.style.top = r.bottom + 8 + "px";
      }
      function hide() {
        if (tip.matches(":popover-open")) tip.hidePopover();
      }
      link.addEventListener("mouseenter", show);
      link.addEventListener("mouseleave", hide);
      link.addEventListener("focus", show);
      link.addEventListener("blur", hide);
      link.addEventListener("keydown", function (e) {
        if (e.key === "Escape") hide();
      });
      window.addEventListener("scroll", hide, { passive: true });
    });
  }

  var still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll("[data-front-hero-video]").forEach(function (video) {
    var button = document.querySelector('[data-front-hero-pause="' + video.id + '"]');
    if (still) {
      if (button) button.hidden = true;
      return;
    }
    video.play().catch(function () {});
    if (!button) return;
    button.hidden = false;
    button.addEventListener("click", function () {
      if (video.paused) {
        video.play();
        button.textContent = "Pause";
        button.setAttribute("aria-pressed", "false");
      } else {
        video.pause();
        button.textContent = "Play";
        button.setAttribute("aria-pressed", "true");
      }
    });
  });
})();

/* Enhancements: card glow, portrait tilt, magnetic buttons, marquee clone */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* Marquee: duplicate content so the loop is seamless */
  document.querySelectorAll(".marquee__track").forEach(function (track) {
    track.innerHTML += track.innerHTML;
  });

  if (reduce || !finePointer) return;

  /* Cursor-follow glow on cards */
  document.addEventListener("pointermove", function (e) {
    var card = e.target.closest && e.target.closest(".card");
    if (!card) return;
    var r = card.getBoundingClientRect();
    card.style.setProperty("--mx", e.clientX - r.left + "px");
    card.style.setProperty("--my", e.clientY - r.top + "px");
  });

  /* Portrait 3D tilt */
  var portrait = document.querySelector(".portrait");
  var wrap = document.querySelector(".portrait-wrap");
  if (portrait && wrap) {
    wrap.addEventListener("pointermove", function (e) {
      var r = wrap.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width - 0.5;
      var y = (e.clientY - r.top) / r.height - 0.5;
      portrait.style.transform = "perspective(900px) rotateY(" + x * 8 + "deg) rotateX(" + -y * 8 + "deg)";
    });
    wrap.addEventListener("pointerleave", function () {
      portrait.style.transform = "";
    });
  }

  /* Magnetic primary buttons */
  document.querySelectorAll(".btn--primary, .btn--gold").forEach(function (btn) {
    btn.addEventListener("pointermove", function (e) {
      var r = btn.getBoundingClientRect();
      var x = (e.clientX - r.left - r.width / 2) * 0.18;
      var y = (e.clientY - r.top - r.height / 2) * 0.3;
      btn.style.transform = "translate(" + x + "px," + y + "px)";
    });
    btn.addEventListener("pointerleave", function () {
      btn.style.transform = "";
    });
  });
})();
/* Contact form: validates, then opens the visitor's email app with the message pre-filled.
   (Static site = no server. To receive messages directly, swap this for Formspree / Web3Forms.) */
(function () {
  "use strict";
  var form = document.getElementById("contactForm");
  if (!form) return;

  var TO = "gousmeerasayyed2003@gmail.com";
  var ok = document.querySelector(".form__success");

  function setError(field, msg) {
    var wrap = field.closest(".field");
    wrap.classList.toggle("has-error", !!msg);
    wrap.querySelector(".field__error").textContent = msg || "";
    field.setAttribute("aria-invalid", msg ? "true" : "false");
  }

  var rules = {
    name: function (v) { return v.trim().length < 2 ? "Please enter your name." : ""; },
    email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) ? "" : "Please enter a valid email address."; },
    message: function (v) { return v.trim().length < 10 ? "Please write at least a short sentence." : ""; }
  };

  Object.keys(rules).forEach(function (name) {
    var el = form.elements[name];
    el.addEventListener("blur", function () { setError(el, rules[name](el.value)); });
    el.addEventListener("input", function () {
      if (el.closest(".field").classList.contains("has-error")) setError(el, rules[name](el.value));
    });
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var valid = true;
    Object.keys(rules).forEach(function (name) {
      var el = form.elements[name];
      var msg = rules[name](el.value);
      setError(el, msg);
      if (msg) valid = false;
    });
    if (!valid) return;

    var subject = form.elements.subject.value.trim() || "Portfolio enquiry";
    var body = "Hi Gous,\n\n" + form.elements.message.value.trim() +
      "\n\n— " + form.elements.name.value.trim() + " (" + form.elements.email.value.trim() + ")";
    window.location.href = "mailto:" + TO + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);

    if (ok) ok.classList.add("is-shown");
    form.reset();
  });
})();
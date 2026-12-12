/* ActivPace Physiotherapy — shared site behaviour */
(function () {
  "use strict";
  var S = window.SITE || {};

  // Wire every booking / contact link to the values in config.js
  document.querySelectorAll("[data-book]").forEach(function (a) {
    a.href = S.bookingUrl; a.target = "_blank"; a.rel = "noopener";
  });
  document.querySelectorAll("[data-phone]").forEach(function (a) {
    a.href = "tel:" + S.phone.replace(/\s/g, "");
    if (!a.children.length && !a.hasAttribute("data-keep")) a.textContent = S.phone;
  });
  document.querySelectorAll("[data-email]").forEach(function (a) {
    a.href = "mailto:" + S.email;
    if (!a.children.length) a.textContent = S.email;
  });
  document.querySelectorAll("[data-instagram]").forEach(function (a) {
    a.href = S.instagram; a.target = "_blank"; a.rel = "noopener";
  });
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  // Mobile navigation
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open);
    });
    nav.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () {
        nav.classList.remove("open"); toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  // Services dropdown: hover opens it on desktop (CSS); the arrow button
  // opens it for touch screens, keyboards and the mobile menu.
  document.querySelectorAll(".has-dd").forEach(function (item) {
    var btn = item.querySelector(".dd-toggle");
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      var open = item.classList.toggle("open");
      btn.setAttribute("aria-expanded", open);
    });
    item.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { item.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); btn.focus(); }
    });
    document.addEventListener("click", function (e) {
      if (!item.contains(e.target)) { item.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); }
    });
  });

  // Opening hours: highlight today and show "Open now" using Adelaide time
  (function () {
    var lists = document.querySelectorAll(".hours");
    if (!lists.length) return;
    var now;
    try {
      var parts = new Intl.DateTimeFormat("en-AU", { timeZone: "Australia/Adelaide", weekday: "long", hour: "2-digit", minute: "2-digit", hour12: false }).formatToParts(new Date());
      var get = function (t) { return (parts.find(function (p) { return p.type === t; }) || {}).value; };
      var days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
      now = { day: days.indexOf(get("weekday")), mins: (+get("hour") % 24) * 60 + +get("minute") };
    } catch (e) { return; }
    if (now.day < 0) return;
    var toMins = function (t) { var a = t.split(":"); return +a[0] * 60 + +a[1]; };
    lists.forEach(function (ul) {
      var li = ul.querySelector('[data-day="' + now.day + '"]');
      var msg = ul.nextElementSibling;
      if (!li || !msg) return;
      li.classList.add("today");
      var o = li.dataset.open, c = li.dataset.close;
      if (o && now.mins >= toMins(o) && now.mins < toMins(c)) {
        msg.className = "open-now is-open"; msg.textContent = "Open now · closes " + li.lastChild.textContent.split("–")[1].trim();
      } else {
        msg.className = "open-now is-closed"; msg.textContent = "Closed now";
      }
    });
  })();

  // Scroll reveal
  var els = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) { el.classList.add("in"); });
  }

  // Cookie notice (only shown once per browser)
  var cookie = document.querySelector(".cookie");
  if (cookie) {
    var seen = false;
    try { seen = localStorage.getItem("ap-cookie-ok") === "1"; } catch (e) {}
    if (!seen) cookie.classList.add("show");
    cookie.querySelector("button").addEventListener("click", function () {
      try { localStorage.setItem("ap-cookie-ok", "1"); } catch (e) {}
      cookie.classList.remove("show");
    });
  }

  // Contact / callback form
  document.querySelectorAll("form[data-contact]").forEach(function (form) {
    var status = form.querySelector(".form-status");
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      if (form.querySelector(".hp input").value) return; // spam honeypot
      var data = new FormData(form);
      data.delete("website");

      if (!S.formEndpoint) {
        // Fallback: open the visitor's email app with the message pre-filled
        var body = [];
        data.forEach(function (v, k) { if (v) body.push(k + ": " + v); });
        window.location.href = "mailto:" + S.email +
          "?subject=" + encodeURIComponent("Website enquiry from " + (data.get("name") || "a visitor")) +
          "&body=" + encodeURIComponent(body.join("\n"));
        status.className = "form-status ok";
        status.textContent = "Your email app should open with your message ready to send.";
        return;
      }

      var btn = form.querySelector("button[type=submit]");
      btn.disabled = true; status.className = "form-status"; status.textContent = "Sending…";
      fetch(S.formEndpoint, { method: "POST", body: data, headers: { Accept: "application/json" } })
        .then(function (r) {
          if (!r.ok) throw new Error();
          form.reset();
          status.className = "form-status ok";
          status.textContent = "Thanks! We'll be in touch shortly.";
        })
        .catch(function () {
          status.className = "form-status err";
          status.textContent = "Sorry, that didn't send. Please call us on " + S.phone + ".";
        })
        .finally(function () { btn.disabled = false; });
    });
  });
})();

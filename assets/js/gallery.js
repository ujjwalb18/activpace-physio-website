/* Gallery: renders window.MEDIA into any [data-gallery] container,
   with optional filter buttons and a keyboard-friendly lightbox. */
(function () {
  "use strict";
  var MEDIA = window.MEDIA || [];

  function esc(s) {
    return String(s || "").replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function isVideo(m) { return m.type !== "image"; }
  function thumb(m) {
    if (m.type === "image") return m.src;
    if (m.poster) return m.poster;
    if (m.type === "youtube") return "https://i.ytimg.com/vi/" + m.id + "/hqdefault.jpg";
    return "";
  }

  // Lightbox (one shared instance)
  var lb, lbBody, lbCap, current = [], idx = 0;
  function buildLightbox() {
    lb = document.createElement("div");
    lb.className = "lightbox";
    lb.setAttribute("role", "dialog");
    lb.setAttribute("aria-modal", "true");
    lb.setAttribute("aria-label", "Media viewer");
    lb.innerHTML =
      '<button class="lb-btn lb-close" aria-label="Close">&times;</button>' +
      '<button class="lb-btn lb-prev" aria-label="Previous">&#8249;</button>' +
      '<button class="lb-btn lb-next" aria-label="Next">&#8250;</button>' +
      '<div class="lightbox-inner"><div class="lb-body" style="width:100%;display:flex;justify-content:center"></div><p class="lightbox-cap"></p></div>';
    document.body.appendChild(lb);
    lbBody = lb.querySelector(".lb-body");
    lbCap = lb.querySelector(".lightbox-cap");
    lb.querySelector(".lb-close").onclick = close;
    lb.querySelector(".lb-prev").onclick = function () { show(idx - 1); };
    lb.querySelector(".lb-next").onclick = function () { show(idx + 1); };
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") show(idx - 1);
      if (e.key === "ArrowRight") show(idx + 1);
    });
  }
  function show(i) {
    idx = (i + current.length) % current.length;
    var m = current[idx], html = "";
    if (m.type === "image") html = '<img src="' + esc(m.src) + '" alt="' + esc(m.alt || m.caption) + '">';
    else if (m.type === "video") html = '<video src="' + esc(m.src) + '" controls autoplay playsinline' + (m.poster ? ' poster="' + esc(m.poster) + '"' : "") + "></video>";
    else if (m.type === "vimeo") html = '<div class="embed"><iframe src="https://player.vimeo.com/video/' + esc(m.id) + '?' + (m.hash ? 'h=' + esc(m.hash) + '&' : '') + 'autoplay=1" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen title="' + esc(m.caption) + '"></iframe></div>';
    else if (m.type === "youtube") html = '<div class="embed"><iframe src="https://www.youtube-nocookie.com/embed/' + esc(m.id) + '?autoplay=1" allow="autoplay; fullscreen" allowfullscreen title="' + esc(m.caption) + '"></iframe></div>';
    lbBody.innerHTML = html;
    lbCap.textContent = m.caption || "";
    var multi = current.length > 1;
    lb.querySelector(".lb-prev").style.display = multi ? "" : "none";
    lb.querySelector(".lb-next").style.display = multi ? "" : "none";
  }
  function open(list, i) {
    if (!lb) buildLightbox();
    current = list; show(i);
    lb.classList.add("open"); document.body.style.overflow = "hidden";
    lb.querySelector(".lb-close").focus();
  }
  function close() {
    lb.classList.remove("open"); lbBody.innerHTML = ""; document.body.style.overflow = "";
  }

  function render(container, list) {
    if (!list.length) {
      container.innerHTML = '<p class="empty-note">Nothing here yet. Add photos or videos in <code>media/media.js</code>.</p>';
      return;
    }
    container.innerHTML = list.map(function (m, i) {
      var t = thumb(m);
      var img = t ? '<img src="' + esc(t) + '" alt="' + esc(m.alt || m.caption) + '" loading="lazy">'
                  : '<div class="g-placeholder">' + (isVideo(m) ? "Video" : "Photo") + "</div>";
      return '<button class="g-item" data-i="' + i + '" aria-label="' + (isVideo(m) ? "Play video: " : "View photo: ") + esc(m.caption) + '">' +
        img + (isVideo(m) ? '<span class="play" aria-hidden="true"></span>' : "") +
        (m.caption ? '<span class="g-cap">' + esc(m.caption) + "</span>" : "") + "</button>";
    }).join("");
    container.querySelectorAll(".g-item").forEach(function (b) {
      b.addEventListener("click", function () { open(list, +b.dataset.i); });
    });
  }

  document.querySelectorAll("[data-gallery]").forEach(function (container) {
    var limit = parseInt(container.dataset.limit, 10) || 0;
    var base = limit ? MEDIA.slice(0, limit) : MEDIA.slice();
    render(container, base);

    var filters = document.querySelector(container.dataset.filters || "#none");
    if (!filters) return;
    filters.querySelectorAll(".filter-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        filters.querySelectorAll(".filter-btn").forEach(function (b) { b.classList.remove("active"); b.setAttribute("aria-pressed", "false"); });
        btn.classList.add("active"); btn.setAttribute("aria-pressed", "true");
        var f = btn.dataset.filter;
        render(container, base.filter(function (m) {
          return f === "all" || (f === "photos" && m.type === "image") || (f === "videos" && isVideo(m));
        }));
      });
    });
  });
})();

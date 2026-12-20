(function () {
  "use strict";

  var root = document.querySelector("[data-morph-coverage]");
  if (!root) return;

  var src = root.getAttribute("data-src");
  var prefix = root.getAttribute("data-species-prefix") || "/species/";
  var lang = root.getAttribute("data-lang") || "zh-CN";
  var labelNone = root.getAttribute("data-label-none") || "无描述";
  var labelGenus = root.getAttribute("data-label-genus") || "仅属级";
  var labelPause = root.getAttribute("data-label-pause") || "暂停";
  var labelPlay = root.getAttribute("data-label-play") || "继续";
  var labelShowList = root.getAttribute("data-label-show-list") || "展开清单";
  var labelHideList = root.getAttribute("data-label-hide-list") || "收起清单";
  var labelEmpty = root.getAttribute("data-label-empty") || "无匹配物种。";
  var labelError = root.getAttribute("data-label-error") || "清单加载失败。";
  var countFmt = root.getAttribute("data-label-count-fmt") || "{n}";

  var ticker = root.querySelector("[data-morph-ticker]");
  var trackA = root.querySelector("[data-morph-track-a]");
  var trackB = root.querySelector("[data-morph-track-b]");
  var pauseBtn = root.querySelector("[data-morph-toggle-pause]");
  var shuffleBtn = root.querySelector("[data-morph-shuffle]");
  var listBtn = root.querySelector("[data-morph-toggle-list]");
  var panel = root.querySelector("[data-morph-panel]");
  var searchInput = root.querySelector("[data-morph-search]");
  var panelCount = root.querySelector("[data-morph-panel-count]");
  var panelList = root.querySelector("[data-morph-panel-list]");
  var filterBtns = root.querySelectorAll("[data-morph-filter]");

  var allItems = [];
  var activeFilter = "all";
  var isPaused = false;
  var panelOpen = false;
  var TICKER_BATCH = 48;
  var currentTickerItems = [];

  function shuffleCopy(arr) {
    var copy = arr.slice();
    for (var i = copy.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var tmp = copy[i];
      copy[i] = copy[j];
      copy[j] = tmp;
    }
    return copy;
  }

  function filteredItems() {
    if (activeFilter === "all") return allItems;
    return allItems.filter(function (item) {
      return item[4] === activeFilter;
    });
  }

  function buildChip(item) {
    var slug = item[0];
    var latin = item[1];
    var zh = item[2];
    var status = item[4];

    var a = document.createElement("a");
    a.className = "morph-chip " + (status === "n" ? "is-none" : "is-genus");
    a.href = prefix + encodeURIComponent(slug) + "/";
    a.title = latin + (zh ? " — " + zh : "") + " (" + (status === "n" ? labelNone : labelGenus) + ")";

    var dot = document.createElement("span");
    dot.className = "morph-legend-dot " + (status === "n" ? "is-none" : "is-genus");
    dot.setAttribute("aria-hidden", "true");
    a.appendChild(dot);

    var lat = document.createElement("span");
    lat.className = "morph-chip-latin";
    lat.textContent = latin;
    a.appendChild(lat);

    if (zh && lang === "zh-CN") {
      var z = document.createElement("span");
      z.className = "morph-chip-zh";
      z.textContent = zh;
      a.appendChild(z);
    }

    return a;
  }

  function renderTicker(items) {
    if (!trackA || !trackB) return;
    trackA.innerHTML = "";
    trackB.innerHTML = "";

    if (!items.length) {
      var empty = document.createElement("span");
      empty.className = "morph-ticker-empty";
      empty.textContent = labelEmpty;
      trackA.appendChild(empty);
      ticker.classList.add("is-static");
      return;
    }

    ticker.classList.remove("is-static");
    var batch = items.slice(0, Math.min(TICKER_BATCH, items.length));
    currentTickerItems = batch;

    var fragA = document.createDocumentFragment();
    var fragB = document.createDocumentFragment();
    for (var i = 0; i < batch.length; i++) {
      fragA.appendChild(buildChip(batch[i]));
      var clone = buildChip(batch[i]);
      clone.tabIndex = -1;
      fragB.appendChild(clone);
    }
    trackA.appendChild(fragA);
    trackB.appendChild(fragB);

    // Scale duration gently with batch length for steady reading speed
    var durationSec = Math.max(45, Math.round(batch.length * 3.2));
    ticker.style.setProperty("--morph-duration", durationSec + "s");

    // Restart CSS animation cleanly
    trackA.style.animation = "none";
    trackB.style.animation = "none";
    void trackA.offsetWidth;
    trackA.style.animation = "";
    trackB.style.animation = "";
  }

  function renderPanel() {
    if (!panelOpen || !panelList) return;
    var q = (searchInput ? searchInput.value : "").trim().toLowerCase();
    var base = filteredItems();
    var matched = q
      ? base.filter(function (item) {
          return (
            item[1].toLowerCase().indexOf(q) !== -1 ||
            (item[2] && item[2].toLowerCase().indexOf(q) !== -1) ||
            (item[3] && item[3].toLowerCase().indexOf(q) !== -1)
          );
        })
      : base;

    if (panelCount) {
      panelCount.textContent = countFmt.replace("{n}", String(matched.length));
    }

    panelList.innerHTML = "";
    if (!matched.length) {
      var p = document.createElement("p");
      p.className = "morph-panel-empty";
      p.textContent = labelEmpty;
      panelList.appendChild(p);
      return;
    }

    var frag = document.createDocumentFragment();
    for (var i = 0; i < matched.length; i++) {
      var item = matched[i];
      var a = document.createElement("a");
      a.className = "morph-list-row";
      a.href = prefix + encodeURIComponent(item[0]) + "/";

      var dot = document.createElement("span");
      dot.className = "morph-legend-dot " + (item[4] === "n" ? "is-none" : "is-genus");
      dot.setAttribute("aria-hidden", "true");
      a.appendChild(dot);

      var lat = document.createElement("span");
      lat.className = "morph-list-latin";
      lat.textContent = item[1];
      a.appendChild(lat);

      if (item[2]) {
        var zh = document.createElement("span");
        zh.className = "morph-list-zh";
        zh.textContent = item[2];
        a.appendChild(zh);
      }

      var tag = document.createElement("span");
      tag.className = "morph-list-tag";
      tag.textContent = item[4] === "n" ? labelNone : labelGenus;
      a.appendChild(tag);

      frag.appendChild(a);
    }
    panelList.appendChild(frag);
  }

  function applyFilter(next) {
    activeFilter = next;
    for (var i = 0; i < filterBtns.length; i++) {
      var active = filterBtns[i].getAttribute("data-morph-filter") === next;
      filterBtns[i].classList.toggle("is-active", active);
      filterBtns[i].setAttribute("aria-pressed", active ? "true" : "false");
    }
    renderTicker(shuffleCopy(filteredItems()));
    renderPanel();
  }

  for (var i = 0; i < filterBtns.length; i++) {
    filterBtns[i].addEventListener("click", function () {
      applyFilter(this.getAttribute("data-morph-filter") || "all");
    });
  }

  if (pauseBtn) {
    pauseBtn.addEventListener("click", function () {
      isPaused = !isPaused;
      ticker.classList.toggle("is-paused", isPaused);
      pauseBtn.setAttribute("aria-pressed", isPaused ? "true" : "false");
      pauseBtn.textContent = isPaused ? labelPlay : labelPause;
    });
  }

  if (shuffleBtn) {
    shuffleBtn.addEventListener("click", function () {
      renderTicker(shuffleCopy(filteredItems()));
    });
  }

  if (listBtn && panel) {
    listBtn.addEventListener("click", function () {
      panelOpen = !panelOpen;
      panel.hidden = !panelOpen;
      listBtn.setAttribute("aria-expanded", panelOpen ? "true" : "false");
      listBtn.textContent = panelOpen ? labelHideList : labelShowList;
      if (panelOpen) {
        renderPanel();
      }
    });
  }

  if (searchInput) {
    var timer = null;
    searchInput.addEventListener("input", function () {
      clearTimeout(timer);
      timer = setTimeout(renderPanel, 100);
    });
  }

  fetch(src)
    .then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.json();
    })
    .then(function (data) {
      allItems = Array.isArray(data.items) ? data.items : [];
      renderTicker(shuffleCopy(allItems));
      if (panelOpen) renderPanel();
    })
    .catch(function () {
      if (trackA) {
        var msg = document.createElement("span");
        msg.className = "morph-ticker-empty";
        msg.textContent = labelError;
        trackA.appendChild(msg);
      }
      if (ticker) ticker.classList.add("is-static");
    });
})();

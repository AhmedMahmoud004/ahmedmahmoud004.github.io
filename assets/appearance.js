/* لوحة الشكل والمظهر: تُطبّق الإعدادات المحفوظة على كل صفحة، وتوفر لوحات جاهزة وحساب تباين. */
(function () {
  "use strict";
  var KEY = "ebt-appearance-v1";
  var VARS = ["bg", "fg", "muted", "link", "surface", "rule", "focus", "headerBg", "headerFg"];
  var CSSVAR = {
    bg: "--bg", fg: "--fg", muted: "--muted", link: "--link", surface: "--surface",
    rule: "--rule", focus: "--focus", headerBg: "--header-bg", headerFg: "--header-fg"
  };

  var PALETTES = {
    light: { name: "فاتح", bg: "#ffffff", fg: "#12213a", muted: "#38465c", link: "#0b4f9e", surface: "#eef2f7", rule: "#b9c6d8", focus: "#12213a", headerBg: "#0b2f5e", headerFg: "#ffffff" },
    dark: { name: "داكن", bg: "#0f1622", fg: "#f2f6fb", muted: "#c3cfdd", link: "#8ec5ff", surface: "#182231", rule: "#2f3d50", focus: "#8ec5ff", headerBg: "#08111c", headerFg: "#ffffff" },
    contrast: { name: "تباين عالي", bg: "#000000", fg: "#ffffff", muted: "#ffffff", link: "#ffff66", surface: "#111111", rule: "#ffffff", focus: "#ffff66", headerBg: "#000000", headerFg: "#ffffff" },
    warm: { name: "دافئ", bg: "#fdf6ec", fg: "#2b1d10", muted: "#5b4630", link: "#8a3b12", surface: "#f6e7d3", rule: "#d9c3a5", focus: "#8a3b12", headerBg: "#5a2f14", headerFg: "#fff8ef" },
    cool: { name: "بارد", bg: "#f2f8fb", fg: "#0d2430", muted: "#33525f", link: "#0a5a7a", surface: "#e2eff5", rule: "#b6cfda", focus: "#0a5a7a", headerBg: "#0b3a4d", headerFg: "#f2fbff" },
    eye: { name: "مريح للعين", bg: "#f4f1e8", fg: "#2a2a22", muted: "#4e4e42", link: "#1d5c46", surface: "#e8e3d5", rule: "#c9c2ad", focus: "#1d5c46", headerBg: "#26463a", headerFg: "#f7f5ec" },
    night: { name: "ليل هادئ", bg: "#14161c", fg: "#e6e8ee", muted: "#b6bccb", link: "#a9c7ff", surface: "#1d212a", rule: "#333a48", focus: "#a9c7ff", headerBg: "#0c0e13", headerFg: "#eef1f7" },
    sepia: { name: "سيبيا", bg: "#f6ecd9", fg: "#3b2f1c", muted: "#5f4f36", link: "#7a4a12", surface: "#efe1c7", rule: "#d6c3a1", focus: "#7a4a12", headerBg: "#4a3720", headerFg: "#fbf5e9" },
    green: { name: "أخضر", bg: "#f2fbf4", fg: "#10281a", muted: "#365c45", link: "#12653a", surface: "#e3f3e8", rule: "#b7d6c3", focus: "#12653a", headerBg: "#0e4429", headerFg: "#f2fff6" },
    violet: { name: "بنفسجي", bg: "#f7f3ff", fg: "#241542", muted: "#4c3a72", link: "#5a2ea6", surface: "#ece3ff", rule: "#c9b9ec", focus: "#5a2ea6", headerBg: "#2f1a5c", headerFg: "#f8f4ff" },
    sand: { name: "رملي", bg: "#fbf7f0", fg: "#332a1c", muted: "#5a4b34", link: "#7a5216", surface: "#f1e8d7", rule: "#d8cbb3", focus: "#7a5216", headerBg: "#4b3a22", headerFg: "#fdfaf4" },
    ocean: { name: "محيطي", bg: "#eef7fb", fg: "#062633", muted: "#2a5566", link: "#04566e", surface: "#dceef6", rule: "#a9c9d8", focus: "#04566e", headerBg: "#04303d", headerFg: "#eefaff" },
    rose: { name: "وردي", bg: "#fff5f7", fg: "#3a1220", muted: "#653242", link: "#a01a4a", surface: "#fbe3ea", rule: "#e6bfcb", focus: "#a01a4a", headerBg: "#5c0f2a", headerFg: "#fff7fa" },
    mono: { name: "رمادي هادئ", bg: "#f5f5f6", fg: "#1d1f23", muted: "#4a4d55", link: "#264f9c", surface: "#e9eaee", rule: "#c6c8cf", focus: "#1d1f23", headerBg: "#23262c", headerFg: "#f7f8fa" }
  };

  var FONTS = {
    system: { name: "خط النظام", stack: "system-ui, 'Segoe UI', Tahoma, sans-serif", file: "" },
    naskh: { name: "نسخ (Traditional Arabic)", stack: "'Traditional Arabic', 'Times New Roman', serif", file: "" },
    amiri: { name: "أميري", stack: "Amiri, 'Traditional Arabic', serif", file: "/assets/fonts/amiri-subset.woff2" },
    cairo: { name: "القاهرة", stack: "Cairo, system-ui, sans-serif", file: "/assets/fonts/cairo-subset.woff2" },
    mono: { name: "ثابت العرض", stack: "ui-monospace, 'Courier New', monospace", file: "" }
  };

  var ANIMATIONS = {
    none: { name: "بدون" }, fade: { name: "تلاشي" }, slide: { name: "انزلاق" },
    zoom: { name: "تكبير" }, blur: { name: "وضوح تدريجي" }, bounce: { name: "ارتداد" }
  };

  function luminance(hex) {
    var m = /^#?([0-9a-f]{6})$/i.exec(hex || "");
    if (!m) return null;
    var n = parseInt(m[1], 16), c = [(n >> 16) & 255, (n >> 8) & 255, n & 255].map(function (v) {
      v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
  }

  function contrast(a, b) {
    var la = luminance(a), lb = luminance(b);
    if (la === null || lb === null) return null;
    var hi = Math.max(la, lb), lo = Math.min(la, lb);
    return (hi + 0.05) / (lo + 0.05);
  }

  function loadFont(fontKey) {
    var font = FONTS[fontKey];
    if (!font || !font.file) return;
    if (document.querySelector('link[data-font="' + fontKey + '"]')) return;
    var link = document.createElement("link");
    link.rel = "stylesheet"; link.href = font.file.replace(/\.woff2$/, ".css");
    link.setAttribute("data-font", fontKey);
    document.head.appendChild(link);
  }

  function apply(settings) {
    var root = document.documentElement;
    VARS.forEach(function (key) {
      if (settings.colors && settings.colors[key]) root.style.setProperty(CSSVAR[key], settings.colors[key]);
    });
    var font = FONTS[settings.font] || FONTS.system;
    root.style.setProperty("--font-body", font.stack);
    if (settings.fontSize) root.style.setProperty("--font-size-base", settings.fontSize + "px");
    if (settings.weight) root.style.setProperty("--font-weight-body", settings.weight);
    if (settings.lineHeight) root.style.setProperty("--line-height", settings.lineHeight);
    if (settings.letterSpacing) root.style.setProperty("--letter-spacing", settings.letterSpacing + "px");
    if (settings.width) root.style.setProperty("--content-width", settings.width + "px");
    root.setAttribute("data-anim", settings.anim || "none");
    if (settings.speed) root.style.setProperty("--anim-speed", settings.speed + "ms");
    if (settings.reduceMotion) root.setAttribute("data-reduce-motion", "1");
    if (settings.font && settings.font !== "system") loadFont(settings.font);
  }

  function read() {
    try { return JSON.parse(localStorage.getItem(KEY) || "null") || {}; } catch (e) { return {}; }
  }

  function save(settings) {
    try { localStorage.setItem(KEY, JSON.stringify(settings)); } catch (e) {}
  }

  window.EBTAppearance = {
    KEY: KEY, PALETTES: PALETTES, FONTS: FONTS, ANIMATIONS: ANIMATIONS,
    contrast: contrast, apply: apply, read: read, save: save,
    reset: function () { try { localStorage.removeItem(KEY); } catch (e) {} location.reload(); }
  };

  function systemPrefersDark() {
    try { return !!(window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches); } catch (e) { return false; }
  }

  function applyMode(settings, prefersDark) {
    var mode = settings && settings.mode ? settings.mode : "auto";
    if (mode === "auto") {
      apply({ colors: prefersDark ? PALETTES.dark : PALETTES.light, font: settings.font,
              fontSize: settings.fontSize, weight: settings.weight, lineHeight: settings.lineHeight,
              letterSpacing: settings.letterSpacing, width: settings.width,
              anim: settings.anim, speed: settings.speed, reduceMotion: settings.reduceMotion });
      return "auto:" + (prefersDark ? "dark" : "light");
    }
    if (mode === "light" || mode === "dark") {
      apply({ colors: PALETTES[mode], font: settings.font, fontSize: settings.fontSize,
              weight: settings.weight, lineHeight: settings.lineHeight, letterSpacing: settings.letterSpacing,
              width: settings.width, anim: settings.anim, speed: settings.speed, reduceMotion: settings.reduceMotion });
      return mode;
    }
    apply(settings);
    return "custom";
  }

  var stored = read();
  applyMode(stored, systemPrefersDark());

  try {
    var mq = window.matchMedia("(prefers-color-scheme: dark)");
    var onChange = function () {
      var current = read();
      if (!current || !current.mode || current.mode === "auto") { applyMode(current, systemPrefersDark()); }
    };
    if (mq.addEventListener) { mq.addEventListener("change", onChange); }
    else if (mq.addListener) { mq.addListener(onChange); }
  } catch (e) {}

  window.EBTAppearance.applyMode = applyMode;
  window.EBTAppearance.systemPrefersDark = systemPrefersDark;
})();

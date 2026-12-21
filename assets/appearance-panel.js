/* يربط نموذج لوحة الشكل والمظهر بواجهة EBTAppearance */
(function () {
  "use strict";
  var api = window.EBTAppearance;
  var form = document.getElementById("ap-form");
  if (!api || !form) return;
  var status = document.getElementById("ap-status");
  var contrastBox = document.getElementById("ap-contrast");

  function say(text) { if (status) status.textContent = text; }

  function collect() {
    var settings = { colors: {}, font: "system", fontSize: 16, weight: "400", lineHeight: 1.7,
                     letterSpacing: 0, width: 880, anim: "none", speed: 300, reduceMotion: false,
                     mode: (document.getElementById("ap-mode") || {}).value || "auto" };
    form.querySelectorAll('input[type="color"]').forEach(function (input) {
      settings.colors[input.name] = input.value;
    });
    settings.mode = (document.getElementById("ap-mode") || {}).value || "auto";
    settings.font = document.getElementById("ap-font").value;
    settings.fontSize = parseInt(document.getElementById("ap-size").value, 10);
    settings.weight = document.getElementById("ap-weight").value;
    settings.lineHeight = parseFloat(document.getElementById("ap-line").value);
    settings.letterSpacing = parseFloat(document.getElementById("ap-letters").value);
    settings.width = parseInt(document.getElementById("ap-width").value, 10);
    settings.anim = document.getElementById("ap-anim").value;
    settings.speed = parseInt(document.getElementById("ap-speed").value, 10);
    settings.reduceMotion = document.getElementById("ap-reduce").checked;
    return settings;
  }

  function fill(settings) {
    if (settings.colors) {
      form.querySelectorAll('input[type="color"]').forEach(function (input) {
        if (settings.colors[input.name]) input.value = settings.colors[input.name];
      });
    }
    if (settings.mode) document.getElementById("ap-mode").value = settings.mode;
    if (settings.font) document.getElementById("ap-font").value = settings.font;
    if (settings.fontSize) document.getElementById("ap-size").value = settings.fontSize;
    if (settings.weight) document.getElementById("ap-weight").value = settings.weight;
    if (settings.lineHeight) document.getElementById("ap-line").value = settings.lineHeight;
    if (settings.letterSpacing !== undefined) document.getElementById("ap-letters").value = settings.letterSpacing;
    if (settings.width) document.getElementById("ap-width").value = settings.width;
    if (settings.anim) document.getElementById("ap-anim").value = settings.anim;
    if (settings.speed) document.getElementById("ap-speed").value = settings.speed;
    document.getElementById("ap-reduce").checked = !!settings.reduceMotion;
    updateContrast();
  }

  function updateContrast() {
    if (!contrastBox) return;
    var settings = collect();
    var body = api.contrast(settings.colors.fg, settings.colors.bg);
    var muted = api.contrast(settings.colors.muted, settings.colors.bg);
    var link = api.contrast(settings.colors.link, settings.colors.bg);
    var format = function (value) { return value === null ? "—" : value.toFixed(2) + ":1"; };
    var warn = (body !== null && body < 4.5) || (link !== null && link < 4.5) || (muted !== null && muted < 4.5);
    contrastBox.textContent = "التباين: النص " + format(body) + " | الثانوي " + format(muted) + " | الروابط " + format(link) +
      (warn ? " — تحذير: أقل من AA (٤.٥:١)" : " — مطابق لـAA");
    contrastBox.setAttribute("data-warn", warn ? "1" : "0");
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var settings = collect();
    api.save(settings);
    api.apply(settings);
    say("تم الحفظ والتطبيق.");
  });

  form.addEventListener("input", function () { updateContrast(); });

  form.querySelectorAll("[data-palette]").forEach(function (button) {
    button.addEventListener("click", function () {
      var palette = api.PALETTES[button.getAttribute("data-palette")];
      if (!palette) return;
      fill({ colors: palette, mode: "custom", font: collect().font, anim: collect().anim });
      updateContrast();
      say("اللوحة: " + palette.name + " — اضغط «تطبيق وحفظ» لتثبيتها.");
    });
  });

  document.getElementById("ap-reset").addEventListener("click", function () {
    api.reset();
  });

  document.getElementById("ap-export").addEventListener("click", function () {
    var blob = new Blob([JSON.stringify(collect(), null, 2)], { type: "application/json" });
    var link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = "appearance.json";
    link.click();
  });

  document.getElementById("ap-import").addEventListener("change", function (event) {
    var file = event.target.files && event.target.files[0];
    if (!file) return;
    var reader = new FileReader();
    reader.onload = function () {
      try {
        var settings = JSON.parse(reader.result);
        fill(settings); api.save(settings); api.apply(settings);
        say("تم استيراد الإعدادات وتطبيقها.");
      } catch (error) { say("الملف غير صالح."); }
    };
    reader.readAsText(file);
  });

  fill(api.read());
  updateContrast();
})();

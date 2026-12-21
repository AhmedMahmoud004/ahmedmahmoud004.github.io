/* البحث الصوتي: يستخدم Web Speech API المدمجة في المتصفح فقط، بلا أي طلب خارجي. */
(function () {
  "use strict";
  var SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  var LANGS = { ar: "ar-EG", en: "en-US", fr: "fr-FR", de: "de-DE", es: "es-ES", tr: "tr-TR",
                it: "it-IT", pt: "pt-PT", ru: "ru-RU", zh: "zh-CN", ja: "ja-JP", ko: "ko-KR",
                hi: "hi-IN", fa: "fa-IR", ur: "ur-PK", he: "he-IL", id: "id-ID", nl: "nl-NL" };

  function lang() {
    var code = (document.documentElement.lang || "ar").slice(0, 2).toLowerCase();
    return LANGS[code] || "ar-EG";
  }

  function status(text, live) {
    var region = document.getElementById("voice-search-status");
    if (!region) return;
    region.textContent = text;
    region.setAttribute("data-live", live ? "1" : "0");
  }

  function setup(button) {
    var form = button.closest("form");
    if (!form) return;
    var field = form.querySelector('input[type="search"], input[name="q"]');
    if (!field) return;

    if (!SR) {
      button.disabled = true;
      button.setAttribute("aria-disabled", "true");
      button.title = button.getAttribute("data-unsupported") || "";
      return;
    }

    var recognition = null;
    var listening = false;

    button.addEventListener("click", function () {
      if (listening && recognition) { recognition.stop(); return; }
      recognition = new SR();
      recognition.lang = lang();
      recognition.interimResults = false;
      recognition.maxAlternatives = 1;
      listening = true;
      button.setAttribute("aria-pressed", "true");
      status(button.getAttribute("data-listening") || "", true);

      recognition.onresult = function (event) {
        var text = "";
        try { text = event.results[0][0].transcript || ""; } catch (e) { text = ""; }
        if (!text) { status(button.getAttribute("data-nothing") || "", true); return; }
        field.value = text;
        status((button.getAttribute("data-heard") || "") + " " + text, true);
        field.dispatchEvent(new Event("input", { bubbles: true }));
        var mode = form.querySelector('input[name="mode"]:checked');
        var value = mode ? mode.value : "both";
        var map = { site: "data-search-site", web: "data-search-web", both: "data-search-both", ai: "data-search-ai" };
        var message = button.getAttribute(map[value] || "data-search-both");
        if (message) status(message, true);
        if (form.requestSubmit) { form.requestSubmit(); } else { form.submit(); }
      };
      recognition.onerror = function () {
        listening = false;
        button.setAttribute("aria-pressed", "false");
        status(button.getAttribute("data-nothing") || "", true);
      };
      recognition.onend = function () {
        listening = false;
        button.setAttribute("aria-pressed", "false");
      };
      try { recognition.start(); } catch (e) {
        listening = false;
        button.setAttribute("aria-pressed", "false");
      }
    });
  }

  var buttons = document.querySelectorAll(".voice-search-button");
  for (var i = 0; i < buttons.length; i++) setup(buttons[i]);

  var region = document.createElement("p");
  region.id = "voice-search-status";
  region.className = "visually-hidden";
  region.setAttribute("role", "status");
  region.setAttribute("aria-live", "polite");
  document.body.appendChild(region);
})();

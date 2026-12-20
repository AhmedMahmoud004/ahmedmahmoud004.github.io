/* أدوات الصوت لصفحة المساعد — تحسين تدريجي: الصفحة تعمل كاملة بدون هذا الملف. */
(function () {
  "use strict";
  var listenBtn = document.getElementById("voice-listen");
  var speakBtn = document.getElementById("voice-speak");
  var status = document.getElementById("voice-status");
  var field = document.getElementById("q");
  if (!listenBtn || !speakBtn || !field) { return; }

  var Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  var canSpeak = typeof window.speechSynthesis !== "undefined" && typeof window.SpeechSynthesisUtterance !== "undefined";
  var pageLang = document.documentElement.getAttribute("lang") || "ar";
  var listening = false;

  function say(text) {
    if (status) { status.textContent = text; }
  }

  function unsupported(btn, text) {
    btn.setAttribute("aria-disabled", "true");
    btn.disabled = true;
    btn.title = text;
  }

  if (!Recognition) {
    unsupported(listenBtn, listenBtn.getAttribute("data-unsupported") || "");
  } else {
    listenBtn.removeAttribute("aria-disabled");
    listenBtn.disabled = false;
    var rec = new Recognition();
    rec.lang = pageLang;
    rec.interimResults = false;
    rec.maxAlternatives = 1;
    rec.onstart = function () {
      listening = true;
      listenBtn.setAttribute("aria-pressed", "true");
      say(listenBtn.getAttribute("data-listening") || "");
    };
    rec.onerror = function () {
      listening = false;
      listenBtn.setAttribute("aria-pressed", "false");
      say(listenBtn.getAttribute("data-unsupported") || "");
    };
    rec.onend = function () {
      listening = false;
      listenBtn.setAttribute("aria-pressed", "false");
    };
    rec.onresult = function (event) {
      var text = "";
      for (var i = 0; i < event.results.length; i++) {
        text += event.results[i][0].transcript;
      }
      text = text.trim();
      if (text) {
        field.value = text;
        say(listenBtn.getAttribute("data-heard") || text);
      }
      field.focus();
    };
    listenBtn.addEventListener("click", function () {
      if (listening) { rec.stop(); return; }
      try { rec.start(); } catch (e) { say(listenBtn.getAttribute("data-unsupported") || ""); }
    });
  }

  if (!canSpeak) {
    unsupported(speakBtn, speakBtn.getAttribute("data-unsupported") || "");
    return;
  }
  speakBtn.removeAttribute("aria-disabled");
  speakBtn.disabled = false;

  function answerText() {
    var region = document.getElementById("answer");
    if (!region) { return ""; }
    var paragraphs = region.querySelectorAll("p");
    var parts = [];
    for (var i = 0; i < paragraphs.length; i++) {
      var cls = paragraphs[i].className || "";
      if (cls.indexOf("note") !== -1) { continue; }
      var t = (paragraphs[i].textContent || "").trim();
      if (t) { parts.push(t); }
    }
    return parts.join(" ");
  }

  speakBtn.addEventListener("click", function () {
    var text = answerText();
    if (!text) {
      say(speakBtn.getAttribute("data-empty") || "");
      return;
    }
    if (window.speechSynthesis.speaking) {
      window.speechSynthesis.cancel();
      speakBtn.setAttribute("aria-pressed", "false");
      return;
    }
    var utter = new SpeechSynthesisUtterance(text);
    utter.lang = pageLang;
    utter.onstart = function () { speakBtn.setAttribute("aria-pressed", "true"); };
    utter.onend = function () { speakBtn.setAttribute("aria-pressed", "false"); };
    utter.onerror = function () { speakBtn.setAttribute("aria-pressed", "false"); };
    window.speechSynthesis.speak(utter);
  });
})();

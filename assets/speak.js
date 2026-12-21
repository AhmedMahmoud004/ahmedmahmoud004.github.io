/* نطق الصفحة: يعمل في المتصفح، وفي التطبيق عبر جسر TextToSpeech.
   تحسين تدريجي: بدون هذا الملف تعمل الصفحة كاملة، وبدون دعم نطق يظهر السبب بوضوح. */
(function () {
  "use strict";

  var LABELS = {
    ar: {
      bar: "أدوات النطق",
      play: "اقرأ الصفحة",
      pause: "إيقاف مؤقت",
      resume: "متابعة",
      stop: "إيقاف",
      speed: "السرعة",
      voice: "الصوت",
      section: "اقرأ قسم: {t}",
      started: "بدأت قراءة الصفحة",
      paused: "القراءة متوقفة مؤقتًا",
      resumed: "استكمال القراءة",
      stopped: "تم إيقاف القراءة",
      finished: "انتهت القراءة",
      sectionStarted: "بدأت قراءة قسم: {t}",
      rate: "السرعة الآن {t}",
      noVoice: "لا يوجد صوت عربي مثبت على جهازك. ثبّت محرك نطق عربي من إعدادات الجهاز.",
      unsupported: "المتصفح أو الجهاز لا يدعم النطق. جرّب متصفح كروم أو إيدج، أو استخدم قارئ الشاشة."
    },
    en: {
      bar: "Reading tools",
      play: "Read this page",
      pause: "Pause",
      resume: "Resume",
      stop: "Stop",
      speed: "Speed",
      voice: "Voice",
      section: "Read section: {t}",
      started: "Reading the page",
      paused: "Reading paused",
      resumed: "Reading resumed",
      stopped: "Reading stopped",
      finished: "Finished reading",
      sectionStarted: "Reading section: {t}",
      rate: "Speed is now {t}",
      noVoice: "No voice for this language is installed on your device.",
      unsupported: "This browser or device cannot speak. Try Chrome or Edge, or use your screen reader."
    },
    fr: {
      bar: "Outils de lecture",
      play: "Lire cette page",
      pause: "Pause",
      resume: "Reprendre",
      stop: "Arrêter",
      speed: "Vitesse",
      voice: "Voix",
      section: "Lire la section : {t}",
      started: "Lecture de la page",
      paused: "Lecture en pause",
      resumed: "Lecture reprise",
      stopped: "Lecture arrêtée",
      finished: "Lecture terminée",
      sectionStarted: "Lecture de la section : {t}",
      rate: "Vitesse : {t}",
      noVoice: "Aucune voix pour cette langue n'est installée sur votre appareil.",
      unsupported: "Ce navigateur ou cet appareil ne peut pas lire à voix haute. Essayez Chrome ou Edge, ou utilisez votre lecteur d'écran."
    },
    es: {
      bar: "Herramientas de lectura",
      play: "Leer esta página",
      pause: "Pausar",
      resume: "Continuar",
      stop: "Detener",
      speed: "Velocidad",
      voice: "Voz",
      section: "Leer la sección: {t}",
      started: "Leyendo la página",
      paused: "Lectura en pausa",
      resumed: "Lectura reanudada",
      stopped: "Lectura detenida",
      finished: "Lectura terminada",
      sectionStarted: "Leyendo la sección: {t}",
      rate: "Velocidad: {t}",
      noVoice: "No hay ninguna voz para este idioma instalada en su dispositivo.",
      unsupported: "Este navegador o dispositivo no puede leer en voz alta. Pruebe Chrome o Edge, o use su lector de pantalla."
    },
    de: {
      bar: "Vorlesen",
      play: "Seite vorlesen",
      pause: "Pause",
      resume: "Fortsetzen",
      stop: "Stoppen",
      speed: "Geschwindigkeit",
      voice: "Stimme",
      section: "Abschnitt vorlesen: {t}",
      started: "Seite wird vorgelesen",
      paused: "Vorlesen pausiert",
      resumed: "Vorlesen fortgesetzt",
      stopped: "Vorlesen gestoppt",
      finished: "Vorlesen beendet",
      sectionStarted: "Abschnitt wird vorgelesen: {t}",
      rate: "Geschwindigkeit: {t}",
      noVoice: "Auf diesem Gerät ist keine Stimme für diese Sprache installiert.",
      unsupported: "Dieser Browser oder dieses Gerät kann nicht vorlesen. Versuchen Sie Chrome oder Edge oder nutzen Sie Ihren Screenreader."
    },
    tr: {
      bar: "Okuma araçları",
      play: "Sayfayı oku",
      pause: "Duraklat",
      resume: "Devam et",
      stop: "Durdur",
      speed: "Hız",
      voice: "Ses",
      section: "Bölümü oku: {t}",
      started: "Sayfa okunuyor",
      paused: "Okuma duraklatıldı",
      resumed: "Okuma sürüyor",
      stopped: "Okuma durduruldu",
      finished: "Okuma bitti",
      sectionStarted: "Bölüm okunuyor: {t}",
      rate: "Hız: {t}",
      noVoice: "Cihazınızda bu dil için yüklü bir ses yok.",
      unsupported: "Bu tarayıcı veya cihaz sesli okumayı desteklemiyor. Chrome ya da Edge deneyin veya ekran okuyucunuzu kullanın."
    },
    fa: {
      bar: "ابزارهای خواندن",
      play: "خواندن این صفحه",
      pause: "توقف موقت",
      resume: "ادامه",
      stop: "توقف",
      speed: "سرعت",
      voice: "صدا",
      section: "خواندن بخش: {t}",
      started: "خواندن صفحه آغاز شد",
      paused: "خواندن متوقف شد",
      resumed: "خواندن ادامه یافت",
      stopped: "خواندن متوقف شد",
      finished: "خواندن پایان یافت",
      sectionStarted: "خواندن بخش آغاز شد: {t}",
      rate: "سرعت: {t}",
      noVoice: "هیچ صدایی برای این زبان روی دستگاه شما نصب نیست.",
      unsupported: "این مرورگر یا دستگاه از خواندن صوتی پشتیبانی نمی‌کند. کروم یا اج را امتحان کنید یا از صفحه‌خوان خود استفاده کنید."
    },
    ur: {
      bar: "پڑھنے کے اوزار",
      play: "یہ صفحہ پڑھیں",
      pause: "وقفہ",
      resume: "جاری رکھیں",
      stop: "بند کریں",
      speed: "رفتار",
      voice: "آواز",
      section: "یہ حصہ پڑھیں: {t}",
      started: "صفحہ پڑھا جا رہا ہے",
      paused: "پڑھائی روکی گئی",
      resumed: "پڑھائی جاری ہے",
      stopped: "پڑھائی بند کر دی گئی",
      finished: "پڑھائی مکمل ہوئی",
      sectionStarted: "حصہ پڑھا جا رہا ہے: {t}",
      rate: "رفتار: {t}",
      noVoice: "آپ کے آلے پر اس زبان کی کوئی آواز نہیں لگی۔",
      unsupported: "یہ براؤزر یا آلہ بول نہیں سکتا۔ کروم یا ایج آزمائیں، یا اپنا اسکرین ریڈر استعمال کریں۔"
    },
    ru: {
      bar: "Чтение вслух",
      play: "Прочитать страницу",
      pause: "Пауза",
      resume: "Продолжить",
      stop: "Остановить",
      speed: "Скорость",
      voice: "Голос",
      section: "Прочитать раздел: {t}",
      started: "Чтение страницы начато",
      paused: "Чтение приостановлено",
      resumed: "Чтение продолжено",
      stopped: "Чтение остановлено",
      finished: "Чтение закончено",
      sectionStarted: "Чтение раздела: {t}",
      rate: "Скорость: {t}",
      noVoice: "На этом устройстве не установлен голос для этого языка.",
      unsupported: "Этот браузер или устройство не умеет читать вслух. Попробуйте Chrome или Edge либо пользуйтесь программой экранного доступа."
    },
    hi: {
      bar: "पढ़ने के औज़ार",
      play: "यह पृष्ठ पढ़ें",
      pause: "रोकें",
      resume: "जारी रखें",
      stop: "बंद करें",
      speed: "गति",
      voice: "आवाज़",
      section: "यह भाग पढ़ें: {t}",
      started: "पृष्ठ पढ़ा जा रहा है",
      paused: "पढ़ना रोका गया",
      resumed: "पढ़ना जारी है",
      stopped: "पढ़ना बंद कर दिया गया",
      finished: "पढ़ना पूरा हुआ",
      sectionStarted: "भाग पढ़ा जा रहा है: {t}",
      rate: "गति: {t}",
      noVoice: "आपके डिवाइस पर इस भाषा की कोई आवाज़ नहीं है।",
      unsupported: "यह ब्राउज़र या डिवाइस बोल नहीं सकता। क्रोम या एज आज़माएँ, या अपना स्क्रीन रीडर इस्तेमाल करें।"
    },
    id: {
      bar: "Alat baca",
      play: "Bacakan halaman ini",
      pause: "Jeda",
      resume: "Lanjutkan",
      stop: "Berhenti",
      speed: "Kecepatan",
      voice: "Suara",
      section: "Bacakan bagian: {t}",
      started: "Membacakan halaman",
      paused: "Pembacaan dijeda",
      resumed: "Pembacaan dilanjutkan",
      stopped: "Pembacaan dihentikan",
      finished: "Pembacaan selesai",
      sectionStarted: "Membacakan bagian: {t}",
      rate: "Kecepatan: {t}",
      noVoice: "Tidak ada suara untuk bahasa ini di perangkat Anda.",
      unsupported: "Peramban atau perangkat ini tidak dapat bersuara. Coba Chrome atau Edge, atau gunakan pembaca layar Anda."
    }
  };

  var lang = (document.documentElement.lang || "ar").toLowerCase().split("-")[0];
  var T = LABELS[lang] || LABELS.en;
  var isRtl = (document.documentElement.dir || "").toLowerCase() === "rtl";

  function fill(tpl, value) {
    return String(tpl).replace("{t}", value);
  }

  /* ---------- جسر التطبيق ---------- */
  var bridge = window.EBTTTS || null;
  var nativeOk = false;
  try {
    nativeOk = !!(bridge && typeof bridge.available === "function" && bridge.available());
  } catch (e) {
    nativeOk = false;
  }

  var pendingEnd = null;

  /* جسر التطبيق يبلّغ بالانتهاء عبر هذه الدالة. */
  window.__ebtTtsEvent = function (kind) {
    if (kind === "done" && typeof pendingEnd === "function") {
      var fn = pendingEnd;
      pendingEnd = null;
      fn();
    }
  };

  var synth = window.speechSynthesis;
  var Utterance = window.SpeechSynthesisUtterance;
  var webOk = !!(synth && Utterance);

  /* ---------- جمع النص ---------- */
  var BLOCK_SEL = "h1,h2,h3,h4,h5,h6,p,li,figcaption,blockquote,dt,dd,pre,summary,caption,td,th";

  function blockText(el) {
    var clone = el.cloneNode(true);
    var imgs = clone.querySelectorAll("img");
    var i;
    for (i = 0; i < imgs.length; i++) {
      var alt = imgs[i].getAttribute("alt") || "";
      var span = clone.ownerDocument.createElement("span");
      span.textContent = alt ? " " + alt + " " : " ";
      if (imgs[i].parentNode) { imgs[i].parentNode.replaceChild(span, imgs[i]); }
    }
    var noise = clone.querySelectorAll(".speak-section,.speak-bar");
    for (i = 0; i < noise.length; i++) {
      if (noise[i].parentNode) { noise[i].parentNode.removeChild(noise[i]); }
    }
    return (clone.textContent || "").replace(/\s+/g, " ").replace(/[\u200b-\u200f\ufeff]/g, "").trim();
  }

  function level(el) {
    var m = /^h([1-6])$/i.exec(el.tagName || "");
    return m ? parseInt(m[1], 10) : 0;
  }

  function collect(root) {
    var all = root.querySelectorAll(BLOCK_SEL);
    var out = [];
    var i;
    for (i = 0; i < all.length; i++) {
      var el = all[i];
      if (el.closest(".speak-bar,[aria-hidden='true'],#copy-fallback")) { continue; }
      if (el.querySelector(BLOCK_SEL)) { continue; }
      var text = blockText(el);
      if (!text || text.length < 2) { continue; }
      out.push({ el: el, text: text, level: level(el) });
    }
    return out;
  }

  /* يقسّم النص الطويل إلى جمل حتى لا ينقطع النطق في الجمل الطويلة. */
  function sentences(text) {
    if (text.length <= 240) { return [text]; }
    var parts = [];
    var buf = "";
    var marks = ".!?؟۔。!?";
    var i;
    for (i = 0; i < text.length; i++) {
      buf += text.charAt(i);
      if (marks.indexOf(text.charAt(i)) !== -1 && buf.length > 60) {
        parts.push(buf.trim());
        buf = "";
      }
    }
    if (buf.trim()) { parts.push(buf.trim()); }
    return parts;
  }

  /* ---------- المشغّل ---------- */
  var state = {
    queue: [],
    index: 0,
    playing: false,
    paused: false,
    rate: 1,
    voice: "",
    label: ""
  };

  var ui = {};

  function announce(text) {
    if (ui.status) { ui.status.textContent = text; }
  }

  function setButtons() {
    if (!ui.play) { return; }
    ui.play.disabled = state.playing && !state.paused;
    ui.pause.disabled = !state.playing || state.paused;
    ui.resume.disabled = !state.paused;
    ui.stop.disabled = !state.playing && !state.paused;
    ui.play.setAttribute("aria-pressed", (state.playing && !state.paused) ? "true" : "false");
  }

  function voices() {
    if (nativeOk) {
      try {
        var raw = bridge.voices();
        var list = raw ? JSON.parse(raw) : [];
        var out = [];
        var i;
        for (i = 0; i < list.length; i++) {
          var loc = String(list[i].locale || list[i].lang || "").toLowerCase().replace("_", "-");
          if (loc.split("-")[0] === lang) { out.push({ name: list[i].name, label: list[i].label || list[i].name }); }
        }
        return out;
      } catch (e) {
        return [];
      }
    }
    if (!webOk || typeof synth.getVoices !== "function") { return []; }
    var all = synth.getVoices() || [];
    var res = [];
    var j;
    for (j = 0; j < all.length; j++) {
      var vl = String(all[j].lang || "").toLowerCase();
      if (vl.split("-")[0] === lang) {
        res.push({ name: all[j].name, label: all[j].name + " (" + all[j].lang + ")" });
      }
    }
    return res;
  }

  function fillVoices() {
    if (!ui.voice) { return; }
    var list = voices();
    while (ui.voice.options.length > 1) { ui.voice.remove(1); }
    var i;
    for (i = 0; i < list.length; i++) {
      var opt = document.createElement("option");
      opt.value = list[i].name;
      opt.textContent = list[i].label;
      ui.voice.appendChild(opt);
    }
    var wrap = ui.voice.parentNode;
    if (!list.length) {
      if (wrap) { wrap.hidden = true; }
    } else if (wrap) {
      wrap.hidden = false;
    }
    if (state.voice) { ui.voice.value = state.voice; }
  }

  function speakOne(text, onEnd) {
    if (nativeOk) {
      pendingEnd = onEnd;
      bridge.speak(text, state.rate, state.voice || "");
      return;
    }
    var u = new Utterance(text);
    u.lang = lang;
    u.rate = state.rate;
    if (state.voice) {
      var all = synth.getVoices() || [];
      var i;
      for (i = 0; i < all.length; i++) {
        if (all[i].name === state.voice) { u.voice = all[i]; break; }
      }
    }
    u.onend = onEnd;
    u.onerror = onEnd;
    synth.speak(u);
  }

  function step() {
    if (state.index >= state.queue.length) {
      state.playing = false;
      state.paused = false;
      setButtons();
      announce(T.finished);
      return;
    }
    speakOne(state.queue[state.index], function () {
      if (!state.playing || state.paused) { return; }
      state.index += 1;
      step();
    });
  }

  function startReading(blocks, label, statusText) {
    stopReading(true);
    var queue = [];
    var i, j, parts;
    for (i = 0; i < blocks.length; i++) {
      parts = sentences(blocks[i].text);
      for (j = 0; j < parts.length; j++) { queue.push(parts[j]); }
    }
    if (!queue.length) { return; }
    state.queue = queue;
    state.index = 0;
    state.playing = true;
    state.paused = false;
    state.label = label || "";
    setButtons();
    announce(statusText);
    step();
  }

  function stopReading(silent) {
    pendingEnd = null;
    state.playing = false;
    state.paused = false;
    state.queue = [];
    state.index = 0;
    if (nativeOk) {
      try { bridge.stop(); } catch (e) {}
    }
    if (webOk) {
      try { synth.cancel(); } catch (e2) {}
    }
    setButtons();
    if (!silent) { announce(T.stopped); }
  }

  function pauseReading() {
    if (!state.playing || state.paused) { return; }
    state.paused = true;
    if (nativeOk) {
      /* محرك أندرويد لا يدعم الإيقاف المؤقت: نوقف ونكمل من الجملة الحالية. */
      pendingEnd = null;
      try { bridge.stop(); } catch (e) {}
    } else if (webOk) {
      try { synth.pause(); } catch (e2) {}
    }
    setButtons();
    announce(T.paused);
  }

  function resumeReading() {
    if (!state.paused) { return; }
    state.paused = false;
    state.playing = true;
    if (nativeOk) {
      setButtons();
      announce(T.resumed);
      step();
      return;
    }
    if (webOk && synth.paused) {
      try { synth.resume(); } catch (e2) {}
      setButtons();
      announce(T.resumed);
      return;
    }
    /* بعض المتصفحات لا تدعم الإيقاف المؤقت: نكمل من الجملة الحالية. */
    setButtons();
    announce(T.resumed);
    step();
  }

  function mainRoot() {
    return document.getElementById("main") || document.querySelector("main") || document.body;
  }

  function buildToolbar(root) {
    var bar = document.createElement("div");
    bar.className = "speak-bar";
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", T.bar);

    var row = document.createElement("p");
    row.className = "speak-buttons";

    function btn(id, text) {
      var b = document.createElement("button");
      b.type = "button";
      b.id = id;
      b.textContent = text;
      row.appendChild(b);
      return b;
    }

    ui.play = btn("ebt-play", T.play);
    ui.pause = btn("ebt-pause", T.pause);
    ui.resume = btn("ebt-resume", T.resume);
    ui.stop = btn("ebt-stop", T.stop);
    bar.appendChild(row);

    var opts = document.createElement("p");
    opts.className = "speak-opts";

    var rateLabel = document.createElement("label");
    rateLabel.setAttribute("for", "ebt-rate");
    rateLabel.textContent = T.speed;
    var rateSel = document.createElement("select");
    rateSel.id = "ebt-rate";
    var rates = [0.75, 1, 1.25, 1.5, 2];
    var i;
    for (i = 0; i < rates.length; i++) {
      var o = document.createElement("option");
      o.value = String(rates[i]);
      o.textContent = String(rates[i]) + "×";
      rateSel.appendChild(o);
    }
    opts.appendChild(rateLabel);
    opts.appendChild(rateSel);

    var voiceWrap = document.createElement("span");
    voiceWrap.className = "speak-voice";
    var voiceLabel = document.createElement("label");
    voiceLabel.setAttribute("for", "ebt-voice");
    voiceLabel.textContent = T.voice;
    var voiceSel = document.createElement("select");
    voiceSel.id = "ebt-voice";
    var def = document.createElement("option");
    def.value = "";
    def.textContent = "—";
    voiceSel.appendChild(def);
    voiceWrap.appendChild(voiceLabel);
    voiceWrap.appendChild(voiceSel);
    opts.appendChild(voiceWrap);
    bar.appendChild(opts);

    var status = document.createElement("p");
    status.className = "speak-status";
    status.id = "ebt-status";
    status.setAttribute("role", "status");
    status.setAttribute("aria-live", "polite");
    bar.appendChild(status);

    ui.rate = rateSel;
    ui.voice = voiceSel;
    ui.status = status;

    try {
      var savedRate = window.localStorage.getItem("ebt-rate");
      if (savedRate) { state.rate = parseFloat(savedRate) || 1; }
      var savedVoice = window.localStorage.getItem("ebt-voice");
      if (savedVoice) { state.voice = savedVoice; }
    } catch (e3) {}
    rateSel.value = String(state.rate);
    if (rateSel.value !== String(state.rate)) { rateSel.value = "1"; state.rate = 1; }

    rateSel.addEventListener("change", function () {
      state.rate = parseFloat(rateSel.value) || 1;
      try { window.localStorage.setItem("ebt-rate", String(state.rate)); } catch (e4) {}
      announce(fill(T.rate, String(state.rate) + "×"));
      if (state.playing && !state.paused) {
        /* نغيّر السرعة من الجملة الحالية، لا من أول الصفحة. */
        if (webOk && !nativeOk) { try { synth.cancel(); } catch (e5) {} }
        step();
      }
    });

    voiceSel.addEventListener("change", function () {
      state.voice = voiceSel.value;
      try { window.localStorage.setItem("ebt-voice", state.voice); } catch (e6) {}
      if (state.playing && !state.paused) {
        if (webOk && !nativeOk) { try { synth.cancel(); } catch (e7) {} }
        step();
      }
    });

    var first = root.firstChild;
    if (first) { root.insertBefore(bar, first); } else { root.appendChild(bar); }

    ui.play.addEventListener("click", function () {
      var blocks = collect(root);
      if (!blocks.length) { return; }
      startReading(blocks, "page", T.started);
    });
    ui.pause.addEventListener("click", pauseReading);
    ui.resume.addEventListener("click", resumeReading);
    ui.stop.addEventListener("click", function () { stopReading(false); });

    if (!nativeOk && !webOk) {
      ui.play.disabled = true;
      ui.play.setAttribute("aria-disabled", "true");
      ui.pause.disabled = true;
      ui.resume.disabled = true;
      ui.stop.disabled = true;
      status.textContent = T.unsupported;
      return false;
    }
    setButtons();
    return true;
  }

  function addSectionButtons(root) {
    var heads = root.querySelectorAll("h2");
    var blocks = collect(root);
    var i, j, k;
    for (i = 0; i < heads.length; i++) {
      var head = heads[i];
      if (head.closest(".speak-bar")) { continue; }
      var title = blockText(head);
      if (!title) { continue; }
      var start = -1;
      for (j = 0; j < blocks.length; j++) {
        if (blocks[j].el === head) { start = j; break; }
      }
      if (start === -1) { continue; }
      var end = blocks.length;
      for (k = start + 1; k < blocks.length; k++) {
        if (blocks[k].level && blocks[k].level <= 2) { end = k; break; }
      }
      var slice = blocks.slice(start, end);
      var wrap = document.createElement("p");
      wrap.className = "speak-section";
      var b = document.createElement("button");
      b.type = "button";
      b.className = "speak-section-btn";
      b.textContent = fill(T.section, title);
      b.setAttribute("data-section", title);
      (function (section, sectionTitle) {
        b.addEventListener("click", function () {
          startReading(section, sectionTitle, fill(T.sectionStarted, sectionTitle));
        });
      })(slice, title);
      wrap.appendChild(b);
      if (head.parentNode) { head.parentNode.insertBefore(wrap, head); }
    }
  }

  function boot() {
    var root = mainRoot();
    if (!root) { return; }
    var supported = buildToolbar(root);
    addSectionButtons(root);
    if (!supported) { return; }
    fillVoices();
    if (webOk && typeof synth.addEventListener === "function") {
      synth.addEventListener("voiceschanged", fillVoices);
    }
    if (!nativeOk && webOk && typeof synth.getVoices === "function" && !(synth.getVoices() || []).length) {
      window.setTimeout(fillVoices, 700);
    }
    if (nativeOk && !voices().length) {
      announce(T.noVoice);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();

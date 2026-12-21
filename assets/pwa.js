/* تسجيل عامل الخدمة + زر تثبيت التطبيق (يظهر لما المتصفح يدعم التثبيت فقط). */
(function () {
  "use strict";
  if ("serviceWorker" in navigator) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("/sw.js", { scope: "/" }).catch(function () {});
    });
  }

  var button = document.getElementById("pwa-install");
  var status = document.getElementById("pwa-status");
  var deferred = null;

  function say(text) {
    if (status) { status.textContent = text || ""; }
  }

  window.addEventListener("beforeinstallprompt", function (event) {
    event.preventDefault();
    deferred = event;
    if (button) { button.hidden = false; }
  });

  if (button) {
    button.addEventListener("click", function () {
      if (!deferred) { say(button.getAttribute("data-manual") || ""); return; }
      deferred.prompt();
      deferred.userChoice.then(function (choice) {
        say(choice && choice.outcome === "accepted"
          ? (button.getAttribute("data-done") || "")
          : (button.getAttribute("data-cancel") || ""));
        deferred = null;
        button.hidden = true;
      });
    });
  }

  window.addEventListener("appinstalled", function () {
    say(button ? (button.getAttribute("data-done") || "") : "");
    if (button) { button.hidden = true; }
  });
})();

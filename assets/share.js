/* نسخ رابط الصفحة — الصفحة تعمل بدونه؛ الزر بس هو اللي يعتمد على الجافاسكربت. */
(function () {
  "use strict";
  var btn = document.getElementById("copy-link");
  var status = document.getElementById("copy-status");
  var box = document.getElementById("copy-fallback");
  function show(text) {
    if (status) { status.textContent = text; }
  }

  function fallback(url) {
    if (!box) { return; }
    box.hidden = false;
    var input = box.querySelector("input");
    if (input) {
      input.value = url || window.location.href;
      input.focus();
      input.select();
      if (status) { status.textContent = ""; }
    }
  }

  var copies = document.querySelectorAll(".share-copy");
  for (var i = 0; i < copies.length; i++) {
    (function (button) {
      button.addEventListener("click", function () {
        var url = button.getAttribute("data-url") || window.location.href;
        var done = button.getAttribute("data-done") || "تم نسخ الرابط";
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(url).then(function () { button.textContent = done; })
            .catch(function () { fallback(url); });
        } else {
          fallback(url);
        }
      });
    })(copies[i]);
  }

  if (!btn) { return; }

  btn.addEventListener("click", function () {
    var url = window.location.href;
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(function () {
        show(btn.getAttribute("data-done") || "");
      }).catch(fallback);
    } else {
      fallback();
    }
  });
})();

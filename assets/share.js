/* نسخ رابط الصفحة — الصفحة تعمل بدونه؛ الزر بس هو اللي يعتمد على الجافاسكربت. */
(function () {
  "use strict";
  var btn = document.getElementById("copy-link");
  var status = document.getElementById("copy-status");
  var box = document.getElementById("copy-fallback");
  if (!btn) { return; }

  function show(text) {
    if (status) { status.textContent = text; }
  }

  function fallback() {
    if (!box) { return; }
    box.hidden = false;
    var input = box.querySelector("input");
    if (input) { input.value = window.location.href; input.focus(); input.select(); }
  }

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

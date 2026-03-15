(function () {
  function loadGreeting() {
    var xhr = new XMLHttpRequest();
    xhr.open("GET", "/api/hello");
    xhr.onload = function () {
      var el = document.getElementById("greeting");
      if (xhr.status === 200) {
        var data = JSON.parse(xhr.responseText);
        el.textContent = data.message || "—";
      } else {
        el.textContent = "Error loading greeting.";
      }
    };
    xhr.onerror = function () {
      document.getElementById("greeting").textContent = "Network error.";
    };
    xhr.send();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", loadGreeting);
  } else {
    loadGreeting();
  }
})();

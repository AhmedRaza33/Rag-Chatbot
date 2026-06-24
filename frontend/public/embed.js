/**
 * Velaro Chat Widget — embed on any website
 *
 * Usage:
 * <script
 *   src="https://YOUR-CHAT-HOST/embed.js"
 *   data-widget-url="https://YOUR-CHAT-HOST"
 *   data-api-url="https://YOUR-API-HOST"
 * ></script>
 */
(function () {
  if (document.getElementById("velaro-chat-widget")) return;

  var script = document.currentScript;
  var widgetUrl = (script && script.getAttribute("data-widget-url")) || "http://localhost:5173";
  var apiUrl = (script && script.getAttribute("data-api-url")) || "";

  var params = new URLSearchParams({ embed: "1" });
  if (apiUrl) params.set("api", apiUrl);

  var iframe = document.createElement("iframe");
  iframe.id = "velaro-chat-widget";
  iframe.title = "Velaro Chat";
  iframe.src = widgetUrl.replace(/\/$/, "") + "/?" + params.toString();
  iframe.setAttribute("allow", "clipboard-write");
  iframe.style.cssText = [
    "position:fixed",
    "bottom:0",
    "right:0",
    "width:420px",
    "height:680px",
    "max-width:100vw",
    "max-height:100vh",
    "border:none",
    "z-index:2147483647",
    "background:transparent",
    "pointer-events:auto",
  ].join(";");

  document.body.appendChild(iframe);
})();

import { useEffect } from "react";
import ChatWidget from "./components/ChatWidget";

function App() {
  useEffect(() => {
    const isEmbed =
      new URLSearchParams(window.location.search).get("embed") === "1" ||
      window.self !== window.top;
    if (isEmbed) {
      document.documentElement.classList.add("embed-mode");
      document.body.classList.add("embed-mode");
    }
  }, []);

  return (
    <div className="app">
      <ChatWidget />
    </div>
  );
}

export default App;

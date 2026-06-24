import { useState } from "react";
import ChatWindow from "./ChatWindow";
import ChatLauncher from "./ChatLauncher";

export default function ChatWidget() {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className="velaro-widget">
      {isOpen && <ChatWindow onClose={() => setIsOpen(false)} />}
      <ChatLauncher onClick={() => setIsOpen((prev) => !prev)} isOpen={isOpen} />
    </div>
  );
}

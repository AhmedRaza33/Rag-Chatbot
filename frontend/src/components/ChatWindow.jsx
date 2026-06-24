import { useEffect, useRef, useState } from "react";
import MessageBubble from "./MessageBubble";
import ChatInput from "./ChatInput";
import TypingIndicator from "./TypingIndicator";
import { useChat } from "../hooks/useChat";

export default function ChatWindow({ onClose }) {
  const { messages, sendMessage, isLoading, error } = useChat();
  const [input, setInput] = useState("");
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, isLoading]);

  const handleSend = async () => {
    if (!input.trim() || isLoading) return;
    const text = input;
    setInput("");
    await sendMessage(text);
  };

  return (
    <div className="chat-window">
      <header className="chat-header">
        <img src="/logo.png" alt="Velaro" className="chat-header__logo" />
        <div className="chat-header__info">
          <h1>Velaro Support</h1>
          <p>
            <span className="chat-header__status" />
            Online — we typically reply instantly
          </p>
        </div>
        <button type="button" className="chat-header__close" onClick={onClose} aria-label="Close">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true">
            <path
              d="M6 6l12 12M18 6L6 18"
              stroke="currentColor"
              strokeWidth="2"
              strokeLinecap="round"
            />
          </svg>
        </button>
      </header>

      <div className="chat-messages">
        {messages.map((msg, i) => (
          <MessageBubble key={i} role={msg.role} content={msg.content} />
        ))}
        {isLoading && <TypingIndicator />}
        <div ref={messagesEndRef} />
      </div>

      {error && <p className="chat-error">{error}</p>}

      <footer className="chat-footer">
        <ChatInput
          value={input}
          onChange={setInput}
          onSend={handleSend}
          disabled={isLoading}
          placeholder="Ask us anything..."
        />
        <a
          className="chat-whatsapp"
          href="https://wa.me/923157182949"
          target="_blank"
          rel="noopener noreferrer"
        >
          Prefer WhatsApp? Chat with our team
        </a>
      </footer>
    </div>
  );
}

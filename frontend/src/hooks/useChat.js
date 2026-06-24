import { useState, useCallback } from "react";
import { sendChatMessage } from "../services/api";
import { WELCOME_MESSAGE } from "../constants/welcome";

export function useChat() {
  const [messages, setMessages] = useState([
    { role: "assistant", content: WELCOME_MESSAGE },
  ]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  const sendMessage = useCallback(async (text) => {
    const userMessage = { role: "user", content: text };
    setMessages((prev) => [...prev, userMessage]);
    setIsLoading(true);
    setError("");

    try {
      const response = await sendChatMessage(text, [...messages, userMessage]);
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: response.message },
      ]);
    } catch (err) {
      const fallback =
        "I'm sorry, I'm having a little trouble right now. Please try again in a moment, or reach our team on WhatsApp at 03157182949.";
      setError(err?.message || fallback);
      setMessages((prev) => [...prev, { role: "assistant", content: fallback }]);
    } finally {
      setIsLoading(false);
    }
  }, [messages]);

  return { messages, sendMessage, isLoading, error };
}

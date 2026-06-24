const params = new URLSearchParams(window.location.search);
const API_URL = params.get("api") || import.meta.env.VITE_API_URL || "";
const MAX_HISTORY_MESSAGES = 4;

export async function sendChatMessage(message, history = []) {
  const recentHistory = history
    .slice(-MAX_HISTORY_MESSAGES)
    .map((msg) => ({ role: msg.role, content: msg.content }));

  const res = await fetch(`${API_URL}/api/chat/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message, history: recentHistory }),
  });

  if (!res.ok) throw new Error("Chat request failed");
  return res.json();
}

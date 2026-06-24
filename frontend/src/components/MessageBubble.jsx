export default function MessageBubble({ role, content }) {
  return (
    <div className={`message message--${role}`}>
      <div className="message-content">{content}</div>
    </div>
  );
}

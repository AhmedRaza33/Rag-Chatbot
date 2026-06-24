export default function ChatInput({ value, onChange, onSend, disabled, placeholder }) {
  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      onSend();
    }
  };

  return (
    <div className="chat-input">
      <textarea
        value={value}
        onChange={(e) => onChange(e.target.value)}
        onKeyDown={handleKeyDown}
        placeholder={placeholder || "Type your question..."}
        disabled={disabled}
        rows={1}
      />
      <button type="button" onClick={onSend} disabled={disabled || !value.trim()} aria-label="Send" />
    </div>
  );
}

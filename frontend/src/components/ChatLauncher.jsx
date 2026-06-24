export default function ChatLauncher({ onClick, isOpen }) {
  return (
    <button
      type="button"
      className={`chat-launcher${isOpen ? " chat-launcher--open" : ""}`}
      onClick={onClick}
      aria-label={isOpen ? "Close chat" : "Open chat"}
    >
      {isOpen ? (
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true">
          <path
            d="M6 6l12 12M18 6L6 18"
            stroke="currentColor"
            strokeWidth="2"
            strokeLinecap="round"
          />
        </svg>
      ) : (
        <img src="/logo.png" alt="Velaro" className="chat-launcher__logo" />
      )}
    </button>
  );
}

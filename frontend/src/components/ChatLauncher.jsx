export default function ChatLauncher({ onClick, isOpen }) {
  return (
    <div className="chat-launcher-container">
      {!isOpen && <div className="chat-launcher-tooltip">Chat with Velaro</div>}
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
          <div className="chat-launcher__icon-wrapper">
            <img src="/logo.png" alt="Velaro" className="chat-launcher__logo" />
            <svg
              className="chat-launcher__chat-icon"
              width="26"
              height="26"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
              aria-hidden="true"
            >
              <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" />
            </svg>
          </div>
        )}
      </button>
    </div>
  );
}

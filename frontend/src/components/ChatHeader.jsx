function ChatHeader({ clearChat }) {
  return (
    <div
      style={{
        background: "#2563EB",
        color: "white",
        padding: "18px 24px",
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        borderBottom: "1px solid #E5E7EB",
      }}
    >
      <div>
        <h2
          style={{
            margin: 0,
            fontSize: "24px",
          }}
        >
          🤖 AI Analytics Copilot
        </h2>

        <p
          style={{
            margin: "4px 0 0",
            fontSize: "14px",
            opacity: 0.9,
          }}
        >
          Ask questions about your MIS Dashboard
        </p>
      </div>

      <button
        onClick={clearChat}
        style={{
          background: "#EF4444",
          color: "white",
          border: "none",
          padding: "10px 18px",
          borderRadius: "8px",
          cursor: "pointer",
          fontWeight: "600",
        }}
      >
        🗑 Clear Chat
      </button>
    </div>
  );
}

export default ChatHeader;
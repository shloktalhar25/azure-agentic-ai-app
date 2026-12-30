
import { useEffect, useState } from "react";
import "./App.css";

const API_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

function App() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const [conversations, setConversations] = useState([]);
  const [conversationId, setConversationId] = useState(null);
  const [loading, setLoading] = useState(false);

  // Load conversation list
  const loadConversations = async () => {
    try {
      const response = await fetch(
        `${API_URL}/api/conversations`
      );

      const data = await response.json();
      setConversations(data);
    } catch (error) {
      console.error("Failed to load conversations", error);
    }
  };

  useEffect(() => {
    loadConversations();
  }, []);

  // Load selected conversation
  const openConversation = async (id) => {
    try {
      const response = await fetch(
        `${API_URL}/api/conversations/${id}`
      );

      const data = await response.json();

      setConversationId(id);
      setMessages(data.messages);
    } catch (error) {
      console.error("Failed to open conversation", error);
    }
  };

  // Start a new conversation
  const newConversation = () => {
    setConversationId(null);
    setMessages([]);
    setMessage("");
  };

  // Send message
  const sendMessage = async () => {
    if (!message.trim() || loading) return;

    const userMessage = message.trim();

    setMessages((prev) => [
      ...prev,
      { role: "user", content: userMessage },
    ]);

    setMessage("");
    setLoading(true);

    try {
      const response = await fetch(
        `${API_URL}/api/chat`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            message: userMessage,
            conversation_id: conversationId,
          }),
        }
      );

      if (!response.ok) {
        throw new Error("Backend request failed");
      }

      const data = await response.json();

      setConversationId(data.conversation_id);

      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: data.response },
      ]);

      await loadConversations();

    } catch (error) {
      console.error(error);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: "Unable to connect to the backend.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-layout">

      <aside className="sidebar">
        <h2>Conversations</h2>

        <button onClick={newConversation}>
          + New Chat
        </button>

        <div className="conversation-list">
          {conversations.map((conversation) => (
            <div
              key={conversation.conversation_id}
              className={`conversation-item ${conversationId === conversation.conversation_id ? "active" : ""
                }`}
              onClick={() =>
                openConversation(conversation.conversation_id)
              }
            >
              {conversation.title}
            </div>
          ))}
        </div>
      </aside>

      <main className="chat-container">

        <header>
          <h1>Agentic AI Assistant</h1>
          <p>Powered by AutoGen AG2 and Groq</p>
        </header>

        <div className="messages">
          {messages.map((msg, index) => (
            <div
              key={index}
              className={`message ${msg.role}`}
            >
              <strong>
                {msg.role === "user" ? "You" : "AI Assistant"}
              </strong>

              <p>{msg.content}</p>
            </div>
          ))}

          {loading && (
            <div className="message assistant">
              Three agents are working on your request...
            </div>
          )}
        </div>

        <div className="input-container">
          <textarea
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            placeholder="Ask your question..."
            rows={2}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
              }
            }}
          />

          <button onClick={sendMessage} disabled={loading}>
            {loading ? "Processing..." : "Send"}
          </button>
        </div>

      </main>
    </div>
  );
}

export default App;

import React, { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [conversations, setConversations] = useState([]);
  const [conversationId, setConversationId] = useState(null);
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  // 🔹 Load messages
  const loadMessages = async (id) => {
    try {
      const res = await fetch(`http://localhost:8000/chat/messages/${id}`);

      if (!res.ok) {
        console.error("Fetch messages failed:", res.status);
        return;
      }

      const data = await res.json();
      setMessages(Array.isArray(data) ? data : []);
      setConversationId(id);
    } catch (err) {
      console.error("Error loading messages:", err);
    }
  };

  // 🔹 Load all conversations
  const loadConversations = async () => {
    try {
      const res = await fetch("http://localhost:8000/chat/conversations");

      if (!res.ok) {
        console.error("Failed to load conversations");
        return;
      }

      const data = await res.json();
      setConversations(data);

      // Auto-load latest chat
      if (data.length > 0) {
        const lastChat = data[data.length - 1];
        loadMessages(lastChat.id);
      }
    } catch (err) {
      console.error("Error loading conversations:", err);
    }
  };

  // 🔹 Create new chat
  const createConversation = async () => {
    try {
      const res = await fetch("http://localhost:8000/chat/conversation", {
        method: "POST"
      });

      if (!res.ok) {
        console.error("Create conversation failed");
        return;
      }

      await res.json();
      loadConversations(); // refresh sidebar
    } catch (err) {
      console.error("Error creating conversation:", err);
    }
  };

  // 🔹 Delete chat
  const deleteConversation = async (id) => {
    if (!window.confirm("Delete this chat?")) return;

    try {
      const res = await fetch(
        `http://localhost:8000/chat/conversation/${id}`,
        { method: "DELETE" }
      );

      if (!res.ok) {
        console.error("Delete failed");
        return;
      }

      // reload list
      loadConversations();

      // reset current chat if deleted
      if (conversationId === id) {
        setMessages([]);
        setConversationId(null);
      }

    } catch (err) {
      console.error("Delete error:", err);
    }
  };

  // 🔹 Send message
  const sendMessage = async () => {
    if (!input || !conversationId) return;

    const userMsg = { role: "user", content: input };
    setMessages(prev => [...prev, userMsg]);

    try {
      const res = await fetch(
        `http://localhost:8000/chat/chat/${conversationId}?query=${input}`,
        { method: "POST" }
      );

      if (!res.ok) {
        console.error("Send failed");
        return;
      }

      const data = await res.json();

      const botMsg = { role: "assistant", content: data.response };
      setMessages(prev => [...prev, botMsg]);

      setInput("");
    } catch (err) {
      console.error("Send error:", err);
    }
  };

  // 🔹 Upload PDF
  const uploadPDF = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await fetch("http://localhost:8000/chat/upload-pdf", {
        method: "POST",
        body: formData
      });

      if (!res.ok) {
        console.error("Upload failed");
        return;
      }

      alert("PDF uploaded successfully!");
    } catch (err) {
      console.error("Upload error:", err);
    }
  };

  // 🔹 Initial load
  useEffect(() => {
    loadConversations();
  }, []);

  return (
    <div className="app">
      {/* 🔹 Sidebar */}
      <div className="sidebar">
        <button className="new-chat" onClick={createConversation}>
          + New Chat
        </button>

        <div className="chat-list">
          {conversations.map((c, i) => (
            <div key={i} className="chat-item">

              <div
                className="chat-title"
                onClick={() => loadMessages(c.id)}
              >
                Chat {c.id}
              </div>

              <button
                className="delete-btn"
                onClick={(e) => {
                  e.stopPropagation(); // 🔥 prevent click conflict
                  deleteConversation(c.id);
                }}
              >
                ✕
              </button>

            </div>
          ))}
        </div>

        {/* PDF Upload */}
        <div className="upload-box">
          <label>Upload PDF</label>
          <input type="file" onChange={uploadPDF} />
        </div>
      </div>

      {/* 🔹 Main Chat */}
      <div className="main">
        <div className="chat-container">

          {Array.isArray(messages) && messages.length === 0 && (
            <p>No messages yet</p>
          )}

          {Array.isArray(messages) &&
            messages.map((msg, i) => (
              <div
                key={i}
                className={`message ${
                  msg.role === "user" ? "user" : "assistant"
                }`}
              >
                {msg.content}
              </div>
            ))}
        </div>

        {/* 🔹 Input */}
        <div className="input-container">
          <input
            className="input-box"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Type a message..."
          />
          <button className="send-button" onClick={sendMessage}>
            Send
          </button>
        </div>
      </div>
    </div>
  );
}

export default App;
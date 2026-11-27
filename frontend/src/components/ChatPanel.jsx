import { useState } from "react";
import { Send, Sparkles } from "lucide-react";

function ChatPanel() {
  const [messages, setMessages] = useState([
    {
      role: "sonara",
      text: "Hi! I'm Sonara. What kind of song are you looking for?"
    }
  ]);

  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!input.trim() || loading) {
      return;
    }

    const userRequest = input.trim();

    const userMessage = {
      role: "user",
      text: userRequest
    };

    setMessages((previous) => [
      ...previous,
      userMessage
    ]);

    setInput("");
    setLoading(true);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/api/search",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            request: userRequest
          })
        }
      );

      if (!response.ok) {
        throw new Error(`API error: ${response.status}`);
      }

      const data = await response.json();

      const songText =
        data.songs.length > 0
          ? data.songs
              .map(
                (song, index) =>
                  `${index + 1}. ${song.title}`
              )
              .join("\n")
          : "I couldn't find matching songs.";

      const sonaraMessage = {
        role: "sonara",
        text:
          `I interpreted your request as:\n` +
          `${data.themes.join(", ")}\n\n` +
          `Here are some songs:\n` +
          songText
      };

      setMessages((previous) => [
        ...previous,
        sonaraMessage
      ]);

    } catch (error) {

      console.error("Search failed:", error);

      setMessages((previous) => [
        ...previous,
        {
          role: "sonara",
          text:
            "Sorry, I couldn't connect to the Sonara search service. " +
            "Make sure the Python API is running."
        }
      ]);

    } finally {
      setLoading(false);
    }
  };

  const handleKeyDown = (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      sendMessage();
    }
  };

  return (
    <div className="chat-panel">

      <div className="chat-header">

        <div className="sonara-avatar">
          <Sparkles size={18} />
        </div>

        <div>
          <h2>Chat with Sonara</h2>
          <p>Find songs by meaning, theme, or mood</p>
        </div>

      </div>

      <div className="messages">

        {messages.map((message, index) => (

          <div
            key={index}
            className={`message-row ${message.role}`}
          >

            <div className="message">
              {message.text
                .split("\n")
                .map((line, i) => (
                  <div
                    key={i}
                    className={
                      message.role === "sonara" && i === 0
                        ? "interpreted-label"
                        : undefined
                    }
                  >
                    {line}
                  </div>
                ))}
            </div>

          </div>

        ))}

        {loading && (
          <div className="message-row sonara">
            <div className="message">
              Searching your song repository...
            </div>
          </div>
        )}

      </div>

      <div className="chat-input-area">

        <textarea
          value={input}
          onChange={(event) =>
            setInput(event.target.value)
          }
          onKeyDown={handleKeyDown}
          placeholder="Ask Sonara... e.g. getting through hard times"
          rows={1}
          disabled={loading}
        />

        <button
          className="send-button"
          onClick={sendMessage}
          disabled={!input.trim() || loading}
        >
          <Send size={18} />
        </button>

      </div>

    </div>
  );
}

export default ChatPanel;

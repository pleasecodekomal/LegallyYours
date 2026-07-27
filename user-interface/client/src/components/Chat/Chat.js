
import React, { useState } from 'react';
import MessageList from './MessageList';
import MessageInput from './MessageInput';

const Chat = () => {
  const [started, setStarted] = useState(false);
  const [messages, setMessages] = useState([]);
  const [isBotTyping, setIsBotTyping] = useState(false);

  const handleSend = async (message) => {
    if (!message.trim()) return;

    const userMsg = { sender: 'user', text: message };
    setMessages((prev) => [...prev, userMsg]);

    setIsBotTyping(true);

    try {
        const res = await fetch(`${process.env.REACT_APP_FASTAPI_URL}/ask/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query: message, top_k: 1 }),
      });

      const data = await res.json();

      setTimeout(() => {
        setIsBotTyping(false);

        const botText = `
        ${data.flan_response}
        `.trim();

        const botMsg = {
          sender: 'bot',
          text: botText || "Sorry, I couldn't understand that.",
        };

        setMessages((prev) => [...prev, botMsg]);
      }, 800); // Delay for effect
    } catch (error) {
      console.error('❌ Error sending message:', error);
      setIsBotTyping(false);
      setMessages((prev) => [
        ...prev,
        { sender: 'bot', text: 'Sorry, something went wrong. Please try again later.' },
      ]);
    }
  };

  if (!started) {
    return (
      <div className="max-w-xl mx-auto mt-10 bg-white shadow-xl rounded-2xl p-6 space-y-4 font-poppins">
        <h2 className="text-2xl font-bold text-center text-primary">Welcome to LegallyYours</h2>
        <p className="text-text text-center">
          I’m your virtual legal assistant. I can help you understand basic legal rights and actions related to issues like harassment, phishing, and more.
        </p>
        <div className="bg-green-50 p-4 rounded-lg border border-green-200 text-sm">
          <h3 className="font-semibold text-primary mb-2">📌 Chat Guidelines:</h3>
          <ul className="list-disc list-inside space-y-1 text-text">
            <li>No offensive or inappropriate language.</li>
            <li>Keep questions relevant to legal assistance.</li>
            <li>Respect privacy. Do not share sensitive personal data.</li>
            <li>This bot is for informational purposes only.</li>
          </ul>
        </div>
        <div className="text-center">
          <button
            onClick={() => setStarted(true)}
            className="bg-primary text-white px-6 py-2 rounded-full hover:bg-primary-dark transition"
          >
            Start Chat
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto mt-10 bg-white rounded-2xl shadow-lg p-6 flex flex-col h-[80vh] font-poppins">
      <div className="text-xl font-semibold mb-4 text-primary">Legal Assistant Chat</div>
      <div className="flex-1 overflow-y-auto space-y-3 pr-2 mb-4 scrollbar-thin scrollbar-thumb-primary/20">
        <MessageList messages={messages} />
        {isBotTyping && (
          <div className="text-sm text-text animate-pulse ml-2">
            Bot is typing<span className="animate-ping">...</span>
          </div>
        )}
      </div>
      <MessageInput onSend={handleSend} />
    </div>
  );
};

export default Chat;

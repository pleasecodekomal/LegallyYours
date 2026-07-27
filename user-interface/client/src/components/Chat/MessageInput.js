import React, { useState } from 'react';

const MessageInput = ({ onSend }) => {
  const [input, setInput] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (input.trim() === '') return;
    onSend(input);
    setInput('');
  };

  return (
    <form onSubmit={handleSubmit} className="flex items-center p-4 bg-white shadow">
      <input
        type="text"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        className="flex-1 p-2 border border-gray-400 rounded-lg focus:outline-none"
        placeholder="Type your message..."
      />
      <button
        type="submit"
        className="bg-primary ml-2 text-white px-4 py-2 rounded-md hover:bg-primary-dark transition"
      >
        Send
      </button>
    </form>
  );
};

export default MessageInput;

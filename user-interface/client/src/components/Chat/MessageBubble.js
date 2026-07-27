import React from 'react';

const MessageBubble = ({ text, sender }) => {
  const isUser = sender === 'user';

  return (
    <div className={`flex ${isUser ? 'justify-end' : 'justify-start'} mb-2`}>
      <div
        className={`max-w-xs px-4 py-2 rounded-2xl shadow-md ${
          isUser
            ? 'bg-primary text-white'         // user's message: dark green background, white text
            : 'bg-primary-light text-text'    // bot's message: light green background, dark green text
        }`}
      >
        {text}
      </div>
    </div>
  );
};

export default MessageBubble;

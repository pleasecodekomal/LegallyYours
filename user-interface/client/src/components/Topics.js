import React from 'react';

const Topics = () => {
  const topics = ['Harassment', 'Cybersecurity', 'Tenant Rights', 'Consumer Protection', 'Online Scams'];

  return (
    <div className="p-6">
      <h2 className="text-xl font-semibold mb-2">Popular Legal Topics</h2>
      <ul className="list-disc list-inside">
        {topics.map((topic, index) => (
          <li key={index}>{topic}</li>
        ))}
      </ul>
    </div>
  );
};

export default Topics;

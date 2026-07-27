import React from 'react';

const Navigation = ({ currentPage, setCurrentPage }) => {
  const navItemClass = (page) =>
    `px-4 py-2 cursor-pointer transition-colors duration-200 ${
      currentPage === page
        ? 'text-primary font-semibold border-b-2 border-primary'
        : 'text-text hover:text-primary'
    }`;

  return (
    <nav className="bg-white shadow-md sticky top-0 z-10">
      <div className="max-w-4xl mx-auto flex justify-between items-center px-4 py-4">
        <h1 className="text-2xl font-bold text-primary">LegallyYours</h1>
        <div className="flex space-x-6 text-lg">
          <span className={navItemClass('chat')} onClick={() => setCurrentPage('chat')}>
            Chat
          </span>
          <span className={navItemClass('about')} onClick={() => setCurrentPage('about')}>
            About
          </span>
          <span className={navItemClass('topics')} onClick={() => setCurrentPage('topics')}>
            Topics
          </span>
        </div>
      </div>
    </nav>
  );
};

export default Navigation;

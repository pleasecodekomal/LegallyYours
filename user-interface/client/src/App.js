import React, { useState } from 'react';
import Navigation from './components/Navigation';
import Chat from './components/Chat/Chat';
import About from './components/About';
import Topics from './components/Topics';

function App() {
  const [currentPage, setCurrentPage] = useState('chat');

  const renderPage = () => {
    switch (currentPage) {
      case 'about':
        return <About />;
      case 'topics':
        return <Topics />;
      default:
        return <Chat />;
    }
  };

  return (
<div className="min-h-screen bg-background font-nunito text-text">
      <Navigation currentPage={currentPage} setCurrentPage={setCurrentPage} />
      
      {/* Add consistent padding and max-width */}
      <main className="max-w-4xl mx-auto px-4 py-6">
        {renderPage()}
      </main>
    </div>
  );
}

export default App;

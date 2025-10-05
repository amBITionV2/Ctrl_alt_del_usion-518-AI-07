import React from 'react';
import BottomNav from './components/BottomNav';
import Feed from './components/Feed';
import FAB from './components/FAB';
import Quiz from './components/Quiz';

function App() {
  return (
    <div className="bg-gradient-to-br from-neon-pink via-neon-purple to-neon-blue min-h-screen text-white font-sans">
      <div className="container mx-auto max-w-lg">
        <div className="app-header p-4 text-center">
          <h1 className="text-2xl font-bold">MindSync</h1>
        </div>
        <Feed />
        <Quiz />
      </div>
      <FAB />
      <BottomNav />
    </div>
  );
}

export default App;

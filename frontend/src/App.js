import React from 'react';
import './App.css';
import Chatbot from './components/Chatbot';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>AI Chatbot</h1>
        <p>Chat with an AI assistant powered by FastAPI and React</p>
      </header>
      <main className="App-main">
        <Chatbot />
      </main>
    </div>
  );
}

export default App;
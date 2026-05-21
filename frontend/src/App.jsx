import React from 'react';
import { Provider } from 'react-redux';
import store from './store/store';
import InteractionForm from './components/InteractionForm';
import ChatPanel from './components/ChatPanel';
import './App.css';

function App() {
  return (
    <Provider store={store}>
      <div className="min-h-screen bg-[#f4f4f5] p-4">
        <main className="mx-auto grid h-[calc(100vh-32px)] max-w-[1500px] grid-cols-1 gap-5 lg:grid-cols-[minmax(0,1.9fr)_minmax(380px,1fr)]">
          <InteractionForm />
          <ChatPanel />
        </main>
      </div>
    </Provider>
  );
}

export default App;

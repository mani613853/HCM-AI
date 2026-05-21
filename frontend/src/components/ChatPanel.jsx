import React, { useEffect, useRef, useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { sendMessage } from '../store/interactionSlice';
import ChatMessage from './ChatMessage';

export const ChatPanel = () => {
  const [inputValue, setInputValue] = useState('');
  const [userMessages, setUserMessages] = useState([]);
  const dispatch = useDispatch();
  const messagesEndRef = useRef(null);

  const { chatMessages, loading, error } = useSelector((state) => state.interaction);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [chatMessages, userMessages, loading]);

  const handleSend = async (event) => {
    event.preventDefault();
    const message = inputValue.trim();
    if (!message) return;

    setUserMessages((messages) => [
      ...messages,
      {
        role: 'user',
        content: message,
        timestamp: new Date().toISOString(),
      },
    ]);
    setInputValue('');
    await dispatch(sendMessage(message));
  };

  return (
    <aside className="flex min-h-0 flex-col rounded-lg bg-white shadow-sm ring-1 ring-black/5">
      <div className="px-5 pb-4 pt-6">
        <div className="flex items-start gap-3">
          <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-md bg-[#eff6ff] text-sm font-bold text-[#0969da]">
            AI
          </div>
          <div>
            <h2 className="text-lg font-bold text-[#1687e8]">AI Assistant</h2>
            <p className="text-sm text-[#71717a]">Log interaction details here via chat</p>
          </div>
        </div>
        <div className="mt-4 border-t border-[#ececf0]" />
      </div>

      <div className="flex-1 overflow-y-auto px-5 pb-5">
        <div className="mb-4 rounded-lg bg-[#dff8fb] px-4 py-4 text-sm leading-6 text-[#274152]">
          Log interaction details here, for example: "Today I met with Dr. Smith and discussed product X efficiency. The sentiment was positive and I shared the brochures." You can also ask me to edit, summarize, save, or clear the form.
        </div>

        {userMessages.map((message, index) => (
          <div key={`${message.timestamp}-${index}`}>
            <ChatMessage message={message} isUser />
            {chatMessages[index] && (
              <ChatMessage message={chatMessages[index]} isUser={false} />
            )}
          </div>
        ))}

        {error && (
          <div className="mb-4 rounded-lg border border-[#fecaca] bg-[#fef2f2] px-4 py-3 text-sm text-[#7f1d1d]">
            <div className="font-bold">Error</div>
            <p>{error}</p>
          </div>
        )}

        {loading && (
          <div className="mb-4 rounded-lg bg-[#f4f4f5] px-4 py-3 text-sm text-[#52525b]">
            Classifying the request and calling the right LangGraph tool...
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      <form onSubmit={handleSend} className="border-t border-[#ececf0] px-5 py-4">
        <div className="flex items-end gap-3">
          <textarea
            value={inputValue}
            onChange={(event) => setInputValue(event.target.value)}
            placeholder="Describe Interaction..."
            disabled={loading}
            rows={2}
            className="min-h-[48px] flex-1 resize-none rounded-2xl border border-[#d7d7dc] bg-white px-4 py-3 text-sm text-[#18181b] outline-none transition placeholder:text-[#71717a] focus:border-[#1687e8] focus:ring-2 focus:ring-[#1687e8]/15 disabled:bg-[#f4f4f5]"
            onKeyDown={(event) => {
              if (event.key === 'Enter' && !event.shiftKey) {
                event.preventDefault();
                event.currentTarget.form?.requestSubmit();
              }
            }}
          />
          <button
            type="submit"
            disabled={loading || !inputValue.trim()}
            className="h-12 min-w-[76px] rounded-2xl bg-[#0875d1] px-5 text-sm font-bold leading-tight text-white shadow-sm transition hover:bg-[#075fb0] disabled:bg-[#9ca3af]"
          >
            <span className="block text-xs">AI</span>
            Log
          </button>
        </div>
      </form>
    </aside>
  );
};

export default ChatPanel;

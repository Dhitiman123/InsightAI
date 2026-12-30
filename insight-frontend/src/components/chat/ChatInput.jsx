import { useState } from "react";

export default function ChatInput({ onSend, loading }) {
  const [question, setQuestion] = useState("");

  async function handleSubmit(e) {
    e.preventDefault();

    if (!question.trim()) return;

    await onSend(question);

    setQuestion("");
  }

  return (
    <form onSubmit={handleSubmit} className="flex gap-4 mt-6">
      <input
        className="flex-1 border rounded-lg px-4 py-3"
        placeholder="Ask anything about your documents..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        disabled={loading}
      />

      <button
        type="submit"
        disabled={loading}
        className="bg-blue-600 text-white px-6 rounded-lg disabled:opacity-50"
      >
        Send
      </button>
    </form>
  );
}

import { useState } from "react";

export default function ChatBox({ onSend }) {
  const [question, setQuestion] = useState("");

  return (
    <div className="flex gap-4 mt-6">
      <input
        className="flex-1 border rounded-lg px-4"
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button
        className="bg-blue-600 text-white px-6 rounded-lg"
        onClick={() => {
          onSend(question);

          setQuestion("");
        }}
      >
        Send
      </button>
    </div>
  );
}

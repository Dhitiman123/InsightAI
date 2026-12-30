import { useState } from "react";

import Layout from "../components/layout/Layout";
import MessageList from "../components/chat/MessageList";
import ChatInput from "../components/chat/ChatInput";
import TypingIndicator from "../components/chat/TypingIndicator";

import { chat } from "../api/chat";

export default function Chat() {
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  async function handleSend(question) {
    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        content: question,
      },
    ]);

    setLoading(true);

    try {
      const response = await chat(question);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: response.answer,
        },
      ]);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  }

  return (
    <Layout>
      <h1 className="text-3xl font-bold mb-8">InsightAI Chat</h1>

      <MessageList messages={messages} />

      {loading && <TypingIndicator />}

      <ChatInput onSend={handleSend} loading={loading} />
    </Layout>
  );
}

export default function Message({ role, content }) {
  const isUser = role === "user";

  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"}`}>
      <div
        className={`max-w-2xl px-5 py-3 rounded-2xl ${
          isUser ? "bg-blue-600 text-white" : "bg-white shadow"
        }`}
      >
        {content}
      </div>
    </div>
  );
}

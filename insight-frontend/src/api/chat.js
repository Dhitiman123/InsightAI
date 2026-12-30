import api from "./axios";

export async function chat(question) {
  const response = await api.post("/chat", {
    question,
  });
  return response.data;
}

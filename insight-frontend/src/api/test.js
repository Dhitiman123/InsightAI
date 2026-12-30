import api from "./axios";

export async function healthCheck() {
  const response = await api.get("/health");
  return response.data;
}

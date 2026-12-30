import api from "./axios";

export async function uploadDocument(file) {
  const formData = new FormData();

  formData.append("file", file);
  const response = await api.post("/documents/upload", formData);
  return response.data;
}

export async function getDocument() {
  const response = await api.get("/documents");
  return response.data;
}

export async function deleteDocument(id) {
  await api.delete(`/documents/${id}`);
}

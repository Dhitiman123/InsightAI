import { deleteDocument } from "../../api/document";

export default function DocumentList({ documents, refresh }) {
  async function handleDelete(id) {
    await deleteDocument(id);
    refresh();
  }

  return (
    <div className="bg-white p-6 rounded-xl shadow">
      <h2 className="text-xl font-semibold mb-4">Documents</h2>

      {documents.length === 0 && <p>No documents uploaded.</p>}

      {documents.map((doc) => (
        <div key={doc.id} className="flex justify-between py-2">
          <span>{doc.filename}</span>

          <button className="text-red-500" onClick={() => handleDelete(doc.id)}>
            Delete
          </button>
        </div>
      ))}
    </div>
  );
}

import { useState } from "react";
import { uploadDocument } from "../../api/document";

export default function UploadBox({ onUploadSuccess }) {
  const [loading, setLoading] = useState(false);
  async function handleChange(e) {
    const file = e.target.files[0];

    if (!file) return;

    setLoading(true);

    try {
      await uploadDocument(file);

      alert("Upload successful!");

      onUploadSuccess();
    } catch (err) {
      console.error(err);
      alert("Upload failed");
    }

    setLoading(false);
  }

  return (
    <div className="bg-white rounded-xl shadow p-6">
      <h2 className="text-xl font-semibold mb-4">Upload Document</h2>

      <input type="file" accept=".pdf" onChange={handleChange} />

      {loading && <p className="mt-3">Uploading...</p>}
    </div>
  );
}

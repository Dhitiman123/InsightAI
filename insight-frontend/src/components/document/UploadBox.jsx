import { uploadDocument } from "../../api/document";

export default function UploadBox({ refresh }) {
  async function handleUpload(e) {
    const file = e.target.files[0];

    if (!file) return;

    try {
      await uploadDocument(file);
      alert("Upload Successful");
      refresh();
    } catch (err) {
      console.error(err);
      alert("Upload Failed");
    }
  }

  return (
    <div className="bg-white p-6 rounded-xl shadow">
      <h2 className="text-xl font-semibold mb-4">Upload PDF</h2>

      <input type="file" accept=".pdf" onChange={handleUpload} />
    </div>
  );
}

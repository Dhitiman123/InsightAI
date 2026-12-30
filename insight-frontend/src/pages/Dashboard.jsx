import { useEffect, useState } from "react";
import Layout from "../components/layout/Layout";
import UploadBox from "../components/document/UploadBox";
import DocumentList from "../components/document/DocumentList";

import { getDocument } from "../api/document";

export default function Dashboard() {
  const [documents, setDocuments] = useState([]);

  async function loadDocuments() {
    try {
      const data = await getDocument();
      setDocuments(data);
    } catch (err) {
      console.error(err);
    }
  }

  useEffect(() => {
    loadDocuments();
  }, []);

  return (
    <Layout>
      <h1 className="text-3xl font-bold mb-8">Dashboard</h1>

      <div className="grid grid-cols-2 gap-6">
        <UploadBox refresh={loadDocuments} />

        <DocumentList documents={documents} refresh={loadDocuments} />
      </div>
    </Layout>
  );
}

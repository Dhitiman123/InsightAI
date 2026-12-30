import { useNavigate } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";

export default function Navbar() {
  const { logout } = useAuth();
  const navigate = useNavigate();

  function handleLogout() {
    logout();
    navigate("/login");
  }

  return (
    <nav className="bg-white shadow-md">
      <div className="max-w-7xl mx-auto flex items-center justify-between px-6 py-4">
        <h1 className="text-2xl font-bold text-blue-600">InsightAI</h1>

        <div className="flex items-center gap-6">
          <button
            onClick={() => navigate("/dashboard")}
            className="hover:text-blue-600"
          >
            Dashboard
          </button>

          <button
            onClick={() => navigate("/chat")}
            className="hover:text-blue-600"
          >
            Chat
          </button>

          <button
            onClick={handleLogout}
            className="bg-red-500 text-white px-4 py-2 rounded-lg"
          >
            Logout
          </button>
        </div>
      </div>
    </nav>
  );
}

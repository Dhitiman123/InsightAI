import { NavLink, useNavigate } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";

export default function Sidebar() {
  const { logout } = useAuth();
  const navigate = useNavigate();

  function handleLogout() {
    logout();
    navigate("/login");
  }

  const linkClass = ({ isActive }) =>
    `block px-4 py-3 rounded-lg transition ${
      isActive ? "bg-blue-600 text-white" : "hover:bg-gray-200"
    }`;

  return (
    <aside className="w-64 bg-white shadow-lg p-6">
      <h1 className="text-3xl font-bold text-blue-600 mb-10">InsightAI</h1>

      <nav className="space-y-2">
        <NavLink to="/dashboard" className={linkClass}>
          Dashboard
        </NavLink>

        <NavLink to="/chat" className={linkClass}>
          Chat
        </NavLink>

        <button
          onClick={handleLogout}
          className="w-full mt-10 bg-red-500 text-white rounded-lg py-3"
        >
          Logout
        </button>
      </nav>
    </aside>
  );
}

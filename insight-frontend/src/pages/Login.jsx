import { Link, useNavigate } from "react-router-dom";
import { useForm } from "react-hook-form";
import { useAuth } from "../context/AuthContext";

import Input from "../components/common/Input";
import Button from "../components/common/Button";

export default function Login() {
  const { register, handleSubmit } = useForm();

  const { login } = useAuth();

  const navigate = useNavigate();

  async function onSubmit(data) {
    try {
      await login(data.email, data.password);

      navigate("/dashboard");
    } catch (error) {
      console.error(error);
      alert("Invalid email or password");
    }
  }

  return (
    <div className="min-h-screen bg-slate-100 flex justify-center items-center">
      <div className="w-full max-w-md bg-white p-8 rounded-xl shadow-lg">
        <h1 className="text-4xl font-bold text-center">InsightAI</h1>

        <p className="text-center text-gray-500 mt-2 mb-8">
          AI Business Analyst
        </p>

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-5">
          <Input label="Email" type="email" {...register("email")} />

          <Input label="Password" type="password" {...register("password")} />

          <Button>Login</Button>
        </form>

        <p className="text-center mt-6">
          Don't have an account?
          <Link to="/register" className="text-blue-600 ml-2">
            Register
          </Link>
        </p>
      </div>
    </div>
  );
}

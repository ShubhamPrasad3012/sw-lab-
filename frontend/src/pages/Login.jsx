import { useNavigate } from "react-router-dom";

export default function Login() {
  const navigate = useNavigate();

  return (
    <div className="container">
      <div className="card">
        <h2 className="title">Login</h2>

        <input id="username" className="input" placeholder="Username" />
        <input id="password" className="input" placeholder="Password" />

        <button
          id="loginBtn"
          className="button"
          onClick={() => navigate("/form")}
        >
          Login
        </button>
      </div>
    </div>
  );
}
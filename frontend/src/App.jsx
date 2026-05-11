import { BrowserRouter, Routes, Route } from "react-router-dom";
import Login from "./pages/Login";
import HealthForm from "./pages/Healthform";
import Result from "./pages/Result";
import "./index.css";

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Login />} />
        <Route path="/form" element={<HealthForm />} />
        <Route path="/result" element={<Result />} />
      </Routes>
    </BrowserRouter>
  );
}
import { useNavigate } from "react-router-dom";
import { useState } from "react";

export default function Healthform() {
  const navigate = useNavigate();

  const [data, setData] = useState({
    age: "",
    weight: "",
    height: ""
  });

  const handleSubmit = () => {
    localStorage.setItem("healthData", JSON.stringify(data));
    navigate("/result");
  };

  return (
    <div className="container">
      <div className="card">
        <h2 className="title">Health Details</h2>

        <input
          id="age"
          className="input"
          placeholder="Age"
          onChange={(e) => setData({ ...data, age: e.target.value })}
        />

        <input
          id="weight"
          className="input"
          placeholder="Weight (kg)"
          onChange={(e) => setData({ ...data, weight: e.target.value })}
        />

        <input
          id="height"
          className="input"
          placeholder="Height (cm)"
          onChange={(e) => setData({ ...data, height: e.target.value })}
        />

        <button id="submitBtn" className="button" onClick={handleSubmit}>
          Generate Result
        </button>
      </div>
    </div>
  );
}
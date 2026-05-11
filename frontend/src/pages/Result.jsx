export default function Result() {
  const data = JSON.parse(localStorage.getItem("healthData"));

  let bmi = 0;
  if (data) {
    bmi = data.weight / ((data.height / 100) ** 2);
  }

  let diet = "Maintain balanced diet";
  if (bmi > 25) diet = "Low calorie diet recommended";
  if (bmi < 18) diet = "High calorie diet recommended";

  return (
    <div className="container">
      <div className="card">
        <h2 className="title">Your Result</h2>

        <p id="bmi">BMI: {bmi.toFixed(2)}</p>

        <div className="result-box">
          <p id="diet">{diet}</p>
        </div>
      </div>
    </div>
  );
}
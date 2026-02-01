import { useState } from "react";
import UploadCSV from "./components/UploadCSV";
import Charts from "./components/Charts";
import "./styles/app.css";   // 👈 CSS import

function App() {
  const [data, setData] = useState(null);

  return (
    <div className="container">
      <h2>Chemical Equipment Visualizer</h2>
      <UploadCSV setData={setData} />
      <div className="chart-box">
        <Charts data={data} />
      </div>
    </div>
  );
}

export default App;


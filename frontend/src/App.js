import React, { useState } from "react";
import axios from "axios";
import "./App.css";

import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend,
} from "chart.js";
import { Doughnut } from "react-chartjs-2";

ChartJS.register(ArcElement, Tooltip, Legend);

function App() {
  const [amount, setAmount] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [history, setHistory] = useState([]);

  const handlePredict = async () => {
    if (!amount) return;
    setLoading(true);

    try {
      const res = await axios.post("http://127.0.0.1:8000/predict", {
        Amount: parseFloat(amount),
      });

      setResult(res.data);

      setHistory((prev) => [
        {
          amount,
          risk: res.data.risk_score,
          fraud: res.data.is_fraud,
          time: new Date().toLocaleString(),
        },
        ...prev,
      ]);
    } catch {
      alert("Backend not reachable");
    }

    setLoading(false);
  };

  const chartData = {
    labels: ["Risk", "Safe"],
    datasets: [
      {
        data: result
          ? [result.risk_score, 100 - result.risk_score]
          : [0, 100],
        backgroundColor: ["#ef4444", "#22c55e"],
        borderWidth: 0,
      },
    ],
  };

  return (
    <div className="app">
      <div className="container">

        {/* HEADER */}
        <header className="header depth">
          <h1>AI Fraud Risk Dashboard</h1>
          <p>Real-time fintech transaction intelligence</p>
        </header>

        {/* KPI BOXES */}
        <div className="kpi-row">
          <div className="kpi-card blue depth">
            <span>Transaction Amount</span>
            <h2>${amount || "0.00"}</h2>
          </div>

          <div className="kpi-card amber depth">
            <span>Risk Score</span>
            <h2>{result ? `${result.risk_score}%` : "--"}</h2>
          </div>

          <div className="kpi-card green depth">
            <span>Status</span>
            <h2 className={result?.is_fraud ? "danger" : "safe"}>
              {result ? (result.is_fraud ? "FRAUD" : "SAFE") : "--"}
            </h2>
          </div>
        </div>

        {/* 🔥 SPLIT ANALYSIS + CHART */}
        <div className="analysis-row">

          {/* LEFT CARD */}
          <div className="analysis-card depth">
            <h3>Run Risk Analysis</h3>

            <input
              type="number"
              placeholder="Enter transaction amount"
              value={amount}
              onChange={(e) => setAmount(e.target.value)}
            />

            <button onClick={handlePredict} disabled={loading}>
              {loading ? "Analyzing…" : "Run Analysis"}
            </button>
          </div>

          {/* RIGHT CARD */}
          <div className="chart-card depth">
            <Doughnut data={chartData} />
          </div>

        </div>

        {/* HISTORY */}
        {history.length > 0 && (
          <div className="history-card depth">
            <h3>Transaction History</h3>

            <table>
              <thead>
                <tr>
                  <th>Amount</th>
                  <th>Risk</th>
                  <th>Status</th>
                  <th>Time</th>
                </tr>
              </thead>

              <tbody>
                {history.map((tx, i) => (
                  <tr key={i}>
                    <td>${tx.amount}</td>
                    <td>{tx.risk}%</td>
                    <td className={tx.fraud ? "danger" : "safe"}>
                      {tx.fraud ? "Fraud" : "Safe"}
                    </td>
                    <td>{tx.time}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

      </div>
    </div>
  );
}

export default App;

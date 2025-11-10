import React, { useState } from "react";
import GenerateQuizTab from "./tabs/GenerateQuizTab";
import HistoryTab from "./tabs/HistoryTab";
import "./index.css";

export default function App() {
  const [activeTab, setActiveTab] = useState("generate");

  return (
    <div className="app-container">
      <nav className="navbar">
        <button
          className={activeTab === "generate" ? "active" : ""}
          onClick={() => setActiveTab("generate")}
        >
          Generate Quiz
        </button>
        <button
          className={activeTab === "history" ? "active" : ""}
          onClick={() => setActiveTab("history")}
        >
          History
        </button>
      </nav>

      <div className="tab-content">
        {activeTab === "generate" ? <GenerateQuizTab /> : <HistoryTab />}
      </div>
    </div>
  );
}

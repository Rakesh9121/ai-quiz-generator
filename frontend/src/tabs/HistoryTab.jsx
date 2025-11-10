import React, { useEffect, useState } from "react";
import { fetchHistory, fetchQuizById } from "../services/api";
import Modal from "../components/Modal";
import QuizDisplay from "../components/QuizDisplay";

export default function HistoryTab() {
  const [history, setHistory] = useState([]);
  const [selectedQuiz, setSelectedQuiz] = useState(null);
  const [modalOpen, setModalOpen] = useState(false);

  useEffect(() => {
    fetchHistory().then(setHistory).catch(console.error);
  }, []);

  const handleViewDetails = async (id) => {
    const data = await fetchQuizById(id);
    setSelectedQuiz(data);
    setModalOpen(true);
  };

  return (
    <div>
      <h2>Quiz History</h2>
      <table className="history-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Title</th>
            <th>URL</th>
            <th>Date</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody>
          {history.map((item) => (
            <tr key={item.id}>
              <td>{item.id}</td>
              <td>{item.title}</td>
              <td><a href={item.url} target="_blank">{item.url}</a></td>
              <td>{new Date(item.date_generated).toLocaleString()}</td>
              <td><button onClick={() => handleViewDetails(item.id)}>View</button></td>
            </tr>
          ))}
        </tbody>
      </table>

      <Modal isOpen={modalOpen} onClose={() => setModalOpen(false)}>
        <QuizDisplay quizData={selectedQuiz} />
      </Modal>
    </div>
  );
}

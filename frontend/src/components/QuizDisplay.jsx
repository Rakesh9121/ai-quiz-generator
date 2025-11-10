import React from "react";

export default function QuizDisplay({ quizData }) {
  if (!quizData) return null;

  const { title, questions } = quizData;

  return (
    <div className="quiz-display">
      <h2>{title}</h2>
      <ul>
        {questions.map((q, i) => (
          <li key={i} className="question">
            <p><strong>Q{i + 1}:</strong> {q.question_text}</p>
            <ul>
              {q.options?.map((opt, j) => (
                <li key={j}>{opt}</li>
              ))}
            </ul>
            <p><em>Answer:</em> {q.answer}</p>
          </li>
        ))}
      </ul>
    </div>
  );
}

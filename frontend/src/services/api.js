const BASE_URL = "http://127.0.0.1:8000"; // Adjust if backend runs elsewhere

export async function generateQuiz(url) {
  const res = await fetch(`${BASE_URL}/generate_quiz`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url }),
  });
  if (!res.ok) throw new Error("Failed to generate quiz");
  return await res.json();
}

export async function fetchHistory() {
  const res = await fetch(`${BASE_URL}/history`);
  if (!res.ok) throw new Error("Failed to fetch history");
  return await res.json();
}

export async function fetchQuizById(id) {
  const res = await fetch(`${BASE_URL}/quiz/${id}`);
  if (!res.ok) throw new Error("Failed to fetch quiz details");
  return await res.json();
}

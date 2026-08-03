const API = "http://127.0.0.1:8000";

export async function askAI(filename, question) {
  const response = await fetch(
    `${API}/ai/${filename}?question=${encodeURIComponent(question)}`
  );

  if (!response.ok) {
    throw new Error("Failed to get AI response");
  }

  return await response.json();
}
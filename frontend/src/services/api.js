const API_BASE_URL = "http://127.0.0.1:8000";

export async function generatePlan(problem) {
  const response = await fetch(`${API_BASE_URL}/api/plan`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(problem),
  });

  if (!response.ok) {
    let message = "Failed to generate plan";

    try {
      const error = await response.json();
      message = error.detail || message;
    } catch {
      // Keep the default error message
    }

    throw new Error(message);
  }

  return response.json();
}
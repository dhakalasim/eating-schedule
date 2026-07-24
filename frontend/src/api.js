const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000/api";

export async function getSchedule() {
  const res = await fetch(`${API_URL}/schedule`);
  if (!res.ok) throw new Error("Failed to load schedule");
  return res.json();
}

export async function updateEntry(day, mealType, { time, notes }) {
  const res = await fetch(`${API_URL}/schedule/${day}/${mealType}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ time, notes }),
  });
  if (!res.ok) throw new Error("Failed to update entry");
  return res.json();
}

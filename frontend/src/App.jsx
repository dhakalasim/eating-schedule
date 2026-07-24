import { useEffect, useState } from "react";

import { getSchedule } from "./api.js";
import ScheduleTable from "./components/ScheduleTable.jsx";

export default function App() {
  const [entries, setEntries] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    getSchedule()
      .then(setEntries)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  function handleEntryUpdated(updated) {
    setEntries((prev) =>
      prev.map((e) =>
        e.day_of_week === updated.day_of_week && e.meal_type === updated.meal_type
          ? updated
          : e
      )
    );
  }

  return (
    <div className="app">
      <h1>Weekly Eating Schedule</h1>
      {loading && <p>Loading...</p>}
      {error && <p className="error">Error: {error}</p>}
      {!loading && !error && (
        <ScheduleTable entries={entries} onEntryUpdated={handleEntryUpdated} />
      )}
    </div>
  );
}

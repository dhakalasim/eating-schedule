import { useState } from "react";

import { updateEntry } from "../api.js";

const DAYS = [
  "Sunday",
  "Monday",
  "Tuesday",
  "Wednesday",
  "Thursday",
  "Friday",
  "Saturday",
];
const MEAL_TYPES = ["morning", "lunch", "snacks", "dinner"];
const MEAL_LABELS = {
  morning: "Morning",
  lunch: "Lunch",
  snacks: "Snacks",
  dinner: "Dinner",
};

function formatTime(timeStr) {
  const [h, m] = timeStr.split(":").map(Number);
  const period = h >= 12 ? "PM" : "AM";
  const hour12 = h % 12 === 0 ? 12 : h % 12;
  return `${hour12}:${String(m).padStart(2, "0")} ${period}`;
}

function EditableCell({ entry, onSaved }) {
  const [editing, setEditing] = useState(false);
  const [time, setTime] = useState(entry.time.slice(0, 5));
  const [notes, setNotes] = useState(entry.notes || "");
  const [saving, setSaving] = useState(false);

  async function handleSave() {
    setSaving(true);
    try {
      const updated = await updateEntry(entry.day_of_week, entry.meal_type, {
        time,
        notes,
      });
      onSaved(updated);
      setEditing(false);
    } catch (err) {
      alert(err.message);
    } finally {
      setSaving(false);
    }
  }

  if (editing) {
    return (
      <td className="cell editing">
        <input
          type="time"
          value={time}
          onChange={(e) => setTime(e.target.value)}
        />
        <textarea
          value={notes}
          onChange={(e) => setNotes(e.target.value)}
          placeholder="What to eat..."
          rows={2}
        />
        <div className="cell-actions">
          <button onClick={handleSave} disabled={saving}>
            {saving ? "Saving..." : "Save"}
          </button>
          <button onClick={() => setEditing(false)} disabled={saving}>
            Cancel
          </button>
        </div>
      </td>
    );
  }

  return (
    <td className="cell" onClick={() => setEditing(true)}>
      <div className="cell-time">{formatTime(entry.time)}</div>
      <div className="cell-notes">{entry.notes || "Click to add..."}</div>
    </td>
  );
}

export default function ScheduleTable({ entries, onEntryUpdated }) {
  const byDayAndMeal = {};
  for (const entry of entries) {
    byDayAndMeal[`${entry.day_of_week}:${entry.meal_type}`] = entry;
  }

  return (
    <table className="schedule-table">
      <thead>
        <tr>
          <th>Day</th>
          {MEAL_TYPES.map((meal) => (
            <th key={meal}>{MEAL_LABELS[meal]}</th>
          ))}
        </tr>
      </thead>
      <tbody>
        {DAYS.map((day) => (
          <tr key={day}>
            <th className="day-label">{day}</th>
            {MEAL_TYPES.map((meal) => {
              const entry = byDayAndMeal[`${day}:${meal}`];
              if (!entry) return <td key={meal} className="cell" />;
              return (
                <EditableCell
                  key={meal}
                  entry={entry}
                  onSaved={onEntryUpdated}
                />
              );
            })}
          </tr>
        ))}
      </tbody>
    </table>
  );
}

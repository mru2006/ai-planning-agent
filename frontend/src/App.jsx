import { useState } from "react";
import { generatePlan } from "./services/api";
import "./App.css";

function App() {
  const [problemType, setProblemType] = useState("Timetable Planning");
  const [algorithm, setAlgorithm] = useState("Backtracking");
  const [classes, setClasses] = useState(5);
  const [rooms, setRooms] = useState(2);
  const [slots, setSlots] = useState(4);

  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleGenerate = async () => {
    const problem = {
      subjects: [
        {
          id: "S1",
          name: "Artificial Intelligence",
          teacher_id: "T1",
          student_count: Number(classes) * 10,
        },
        {
          id: "S2",
          name: "Data Structures",
          teacher_id: "T2",
          student_count: Number(classes) * 10,
        },
      ],

      teachers: [
        {
          id: "T1",
          name: "Dr. Sharma",
        },
        {
          id: "T2",
          name: "Dr. Kumar",
        },
      ],

      rooms: Array.from({ length: Number(rooms) }, (_, index) => ({
        id: `R${index + 1}`,
        name: `Room ${index + 1}`,
        capacity: 60,
      })),

      time_slots: Array.from({ length: Number(slots) }, (_, index) => ({
        id: `TS${index + 1}`,
        day: "Monday",
        period: index + 1,
      })),

      algorithm: algorithm,
    };

    console.log("Sending problem to AI:", problem);

    try {
      setLoading(true);
      setResult(null);

      const response = await generatePlan(problem);

      console.log("AI response:", response);

      setResult(response);
    } catch (error) {
      console.error("AI backend error:", error);

      alert(`Failed to generate plan: ${error.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <div>
          <h1>🤖 AI Planning Agent</h1>
          <p>Intelligent Problem Solving & Optimization</p>
        </div>

        <div className="status">
          <span className="status-dot"></span>
          AI Ready
        </div>
      </header>

      <main className="dashboard">
        <section className="card">
          <h2>Choose Problem</h2>

          <label>Problem Type</label>

          <select
            value={problemType}
            onChange={(e) => setProblemType(e.target.value)}
          >
            <option>Timetable Planning</option>
            <option>Route Planning</option>
            <option>Task Scheduling</option>
            <option>Resource Allocation</option>
          </select>
        </section>

        <section className="card">
          <h2>Problem Details</h2>

          <div className="inputs">
            <div>
              <label>Number of Classes</label>
              <input
                type="number"
                min="1"
                value={classes}
                onChange={(e) => setClasses(e.target.value)}
              />
            </div>

            <div>
              <label>Number of Rooms</label>
              <input
                type="number"
                min="1"
                value={rooms}
                onChange={(e) => setRooms(e.target.value)}
              />
            </div>

            <div>
              <label>Available Time Slots</label>
              <input
                type="number"
                min="1"
                value={slots}
                onChange={(e) => setSlots(e.target.value)}
              />
            </div>
          </div>
        </section>

        <section className="card">
          <h2>AI Algorithm</h2>

          <div className="algorithm-options">
            {["Backtracking", "A*", "Genetic Algorithm"].map((item) => (
              <label
                className={`algorithm ${
                  algorithm === item ? "selected" : ""
                }`}
                key={item}
              >
                <input
                  type="radio"
                  name="algorithm"
                  value={item}
                  checked={algorithm === item}
                  onChange={(e) => setAlgorithm(e.target.value)}
                />

                <span>{item}</span>
              </label>
            ))}
          </div>
        </section>

        <button
          className="generate-button"
          onClick={handleGenerate}
          disabled={loading}
        >
          {loading ? "AI is Planning..." : "Generate AI Plan"}
        </button>

        <section className="card result-card">
          <div className="result-header">
            <div>
              <h2>Generated Solution</h2>
              <p>Your AI-generated plan will appear here.</p>
            </div>

            <span className="badge">
              {loading ? "Processing" : result ? "Solution Found" : "Awaiting AI"}
            </span>
          </div>

          {loading ? (
            <div className="empty-result">
              <div className="robot">🤖</div>
              <h3>AI is thinking...</h3>
              <p>
                Searching the problem space using {algorithm}.
              </p>
            </div>
          ) : result ? (
            <div className="solution">
              <div className="solution-summary">
                <h3>✅ Solution Found</h3>

                <p>
                  Algorithm: <strong>{result.algorithm}</strong>
                </p>

                <p>
                  Nodes explored:{" "}
                  <strong>{result.statistics?.nodes_explored}</strong>
                </p>

                <p>
                  Backtracks:{" "}
                  <strong>{result.statistics?.backtracks}</strong>
                </p>
              </div>

              <table className="solution-table">
                <thead>
                  <tr>
                    <th>Subject</th>
                    <th>Teacher</th>
                    <th>Room</th>
                    <th>Time Slot</th>
                  </tr>
                </thead>

                <tbody>
                  {result.solution?.map((item, index) => (
                    <tr key={index}>
                      <td>{item.subject_id}</td>
                      <td>{item.teacher_id}</td>
                      <td>{item.room_id}</td>
                      <td>{item.time_slot_id}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : (
            <div className="empty-result">
              <div className="robot">🤖</div>
              <h3>No solution generated yet</h3>
              <p>
                Configure your problem and select an algorithm to generate an
                optimized solution.
              </p>
            </div>
          )}
        </section>
      </main>

      <footer>
        <p>AI Planning Agent • Search & Optimization • Unit I</p>
      </footer>
    </div>
  );
}

export default App;
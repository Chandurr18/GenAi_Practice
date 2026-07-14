import { useState } from "react";
import "./App.css";

function App() {
  const [message, setMessage] = useState("");
  const [prompt, setPrompt] = useState("");

  const getLLMResponse = async () => {
    if (!prompt.trim()) return;

    setPrompt("");

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/getResponse?prompt=${encodeURIComponent(prompt)}`,
      );

      const reader = response.body.getReader();
      const decoder = new TextDecoder();

      let done = false;

      while (!done) {
        const { value, done: doneReading } = await reader.read();
        done = doneReading;

        const chunk = decoder.decode(value || new Uint8Array());

        setMessage((prev) => prev + chunk);
      }
    } catch (error) {
      console.error(error);
      setMessages("⚠️ Error fetching response");
    }
  };

  return (
    <div style={{ textAlign: "center", marginTop: "50px" }}>
      <h1>Vite + React + FastAPI</h1>
      <input onChange={(e) => setPrompt(e.target.value)}></input>
      <button onClick={getLLMResponse}>Submit</button>
      <p>{message}</p>
    </div>
  );
}

export default App;

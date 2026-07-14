import { useState } from "react";
import "./App.css";

function App() {
  const [message, setMessage] = useState("");
  const [prompt, setPrompt] = useState("");

  const getLLMReponse = () => {
    fetch(`http://127.0.0.1:8000/getResponse?prompt=${prompt}`)
      .then((res) => res.json())
      .then((data) => {
        console.log("--- llm response", data);
        setMessage(data.message);
      })
      .catch((err) => console.error(err));
  };

  return (
    <div style={{ textAlign: "center", marginTop: "50px" }}>
      <h1>Vite + React + FastAPI</h1>
      <input onChange={e => setPrompt(e.target.value)}></input>
      <button onClick={getLLMReponse}>Submit</button>
      <p>{message}</p>
    </div>
  );
}

export default App;

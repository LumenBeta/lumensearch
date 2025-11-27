import { useState } from "react";
import "./styles.css";

function App() {
  const [q, setQ] = useState("");
  const [results, setResults] = useState([]);

  async function doSearch() {
    if (!q) return;
    // Replace with your actual API domain after Tunnel/DNS config
    const api = "https://api.lumensearch.example/search";
    const res = await fetch(`${api}?q=${encodeURIComponent(q)}`);
    const json = await res.json();
    setResults(json.results || []);
  }

  return (
    <div className="container">
      <h1 className="logo">LUMEN<span className="search">Search</span></h1>
      <div className="searchbar">
        <input value={q} onChange={(e)=>setQ(e.target.value)} placeholder="Search the web..." />
        <button onClick={doSearch}>Search</button>
      </div>
      <div className="results">
        {results.map((r, i) => (
          <div key={i} className="result">
            <a href={r.url} target="_blank" rel="noreferrer" className="title">{r.title || r.url}</a>
            <p className="snippet">{r.snippet}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;

import React, { useState } from "react";
import { createRoot } from "react-dom/client";

// App decides what appears on the page.
function App() {
    // Start with an empty text box.
    const [query, setQuery] = useState("");
    const [answer, setAnswer] = useState("");

    async function handleAsk() {
        setAnswer("Waiting for a reply...");

        try {
            // Send the text from the box to your Python API as JSON.
            const response = await fetch("http://localhost:8000/research", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ query }),
            });

            // Check whether the API accepted the request.
            if (!response.ok) {
                setAnswer(`The API returned an error (${response.status}).`);
                return;
            }

            // Read the JSON reply and save its "answer" field.
            const data = await response.json();
            setAnswer(data.answer);
        } catch {
            setAnswer("Couldn’t read a reply from the API.");
        }
    }

    return (
        <>
            <h1>WebSearch Agent!</h1>
            <input
                type="text"
                aria-label="Research question"
                value={query}
                onChange={(event) => setQuery(event.target.value)}
            />
            <button type="button" onClick={handleAsk}>Ask</button>
            <p>{answer}</p>
        </>
    );
}


// Find the div in index.html and tell React to display App there.
const root = createRoot(document.getElementById("root"));
root.render(<App />);

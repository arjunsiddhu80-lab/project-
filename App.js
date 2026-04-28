
import React, { useState } from "react";

function App() {
  const [message, setMessage] = useState("");
  const [chat, setChat] = useState([]);

  const sendMessage = async () => {
    const res = await fetch("http://localhost:8002/chat", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({message})
    });
    const data = await res.json();
    setChat([...chat, {user: message, bot: data.response}]);
    setMessage("");
  };

  return (
    <div style={{padding:20}}>
      <h2>Banking AI (Multi-Agent + RAG)</h2>
      {chat.map((c,i)=>(
        <div key={i}>
          <b>You:</b> {c.user}<br/>
          <b>Bot:</b> {c.bot}<br/><br/>
        </div>
      ))}
      <input value={message} onChange={(e)=>setMessage(e.target.value)} />
      <button onClick={sendMessage}>Send</button>
    </div>
  );
}

export default App;

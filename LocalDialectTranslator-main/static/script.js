function translateText() {
    const inputText = document.getElementById("inputText").value;
  
    fetch("http://127.0.0.1:5000/translate", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ text: inputText }),
    })
      .then((response) => response.json())
      .then((data) => {
        document.getElementById("output").innerText = "Translation: " + data.translation;
      })
      .catch((error) => {
        document.getElementById("output").innerText = "Error: " + error;
      });
  }
  
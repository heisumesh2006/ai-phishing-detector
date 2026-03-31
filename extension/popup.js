chrome.tabs.query({ active: true, currentWindow: true }, function (tabs) {
  let url = tabs[0].url;

  let card = document.getElementById("card");

  fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ url: url }),
  })
    .then((response) => response.json())
    .then((data) => {
      let confidence = (data.confidence * 100).toFixed(2);

      if (data.prediction === 1) {
        card.className = "card phishing";
        card.innerHTML = `
                ⚠️ Phishing Detected<br>
                <strong>${confidence}% risk</strong>
            `;
      } else {
        card.className = "card safe";
        card.innerHTML = `
                ✅ Safe Website<br>
                <strong>${confidence}% confidence</strong>
            `;
      }
    })
    .catch((err) => {
      card.className = "card";
      card.innerText = "Error connecting to API";
    });
});

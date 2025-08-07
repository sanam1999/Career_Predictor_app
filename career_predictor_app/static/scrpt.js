const dataContainer = document.querySelector(".data");
    const resultBox = document.querySelector(".result");

    document.querySelector('form').addEventListener('submit', async function(event) {
        event.preventDefault();  

        const formData = new FormData(this);
        const data = {};
        formData.forEach((value, key) => {
            data[key] = value;
        });

        const response = await fetch('/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });

        const result = await response.json();
        console.log(result);

        if (!result.error) {
            resultBox.style.visibility = "visible";
            resultBox.style.border = "3px solid green";
            dataContainer.innerHTML = `
                <h3>Predicted Job Level: ${result.prediction}</h3>
                <p>Confidence: ${result.confidence}%</p>`;
        } else {
            resultBox.style.border = "3px solid red";
            resultBox.style.visibility = "visible";
            dataContainer.innerHTML = `
                <h3>An error occurred</h3>
                <p>${result.error}</p>`;
        }
    });

    function TryAgain(){
    document.querySelector('form').reset();  // Clears form inputs
    formData = null;
    resultBox.style.visibility = "hidden";
    dataContainer.innerHTML = "";
    }
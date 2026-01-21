function findRoute() {
    const source = document.getElementById("source").value;
    const destination = document.getElementById("destination").value;

    fetch("/find-route", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            source: source,
            destination: destination
        })
    })
    .then(res => res.json())
    .then(data => {
        const resultDiv = document.getElementById("result");

        if (!data.success) {
            resultDiv.innerHTML = "❌ No route found.";
            return;
        }

        resultDiv.innerHTML = `
            <h3>✈ Route Details</h3>
            <p><strong>Path:</strong> ${data.path.join(" → ")}</p>
            <p><strong>Stops:</strong> ${data.stops}</p>
            <p><strong>Total Distance:</strong> ${data.distance} km</p>
            <p><strong>Estimated Time:</strong> ${data.time} hours</p>
        `;
    });
}

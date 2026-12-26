function trainModel() {
    document.getElementById("trainResult").innerText = "Training model...";
    
    fetch("/train", {
        method: "POST"
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === "success") {
            document.getElementById("trainResult").innerText = data.message;
        } else {
            document.getElementById("trainResult").innerText = "Error: " + (data.error || "Unknown error");
        }
    })
    .catch(error => {
        console.error("Error:", error);
        document.getElementById("trainResult").innerText = "Error training model: " + error.message;
    });
}

function predict() {
    // Collect all required features for your model
    const payload = {
        data: {
            gender: document.getElementById("gender").value || "Female",
            SeniorCitizen: document.getElementById("SeniorCitizen").value || "No",
            Partner: document.getElementById("Partner").value || "No",
            Dependents: document.getElementById("Dependents").value || "No",
            tenure: Number(document.getElementById("tenure").value) || 1.0,
            PhoneService: document.getElementById("PhoneService").value || "Yes",
            MultipleLines: document.getElementById("MultipleLines").value || "No",
            InternetService: document.getElementById("InternetService").value || "DSL",
            OnlineSecurity: document.getElementById("OnlineSecurity").value || "No",
            OnlineBackup: document.getElementById("OnlineBackup").value || "No",
            DeviceProtection: document.getElementById("DeviceProtection").value || "No",
            TechSupport: document.getElementById("TechSupport").value || "No",
            StreamingTV: document.getElementById("StreamingTV").value || "No",
            StreamingMovies: document.getElementById("StreamingMovies").value || "No",
            Contract: document.getElementById("Contract").value || "Month-to-month",
            PaperlessBilling: document.getElementById("PaperlessBilling").value || "Yes",
            PaymentMethod: document.getElementById("PaymentMethod").value || "Electronic check",
            MonthlyCharges: Number(document.getElementById("MonthlyCharges").value) || 50.0
        },
        threshold: 0.5
    };

    document.getElementById("predictResult").innerText = "Predicting...";

    fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
    })
    .then(response => response.json())
    .then(data => {
    console.log("Response:", data);
    if (data.error) {
        document.getElementById("predictResult").innerText = "Error: " + data.error;
    } else if (data[0]) {
        const probYes = (data[0].Probability_Yes * 100).toFixed(2);
        const probNo = (100 - probYes).toFixed(2);

        document.getElementById("predictResult").innerText =
            "Prediction: " + data[0].Prediction +
            " | Probability (Churn): " + probYes + "%" +
            " | Probability (No Churn): " + probNo + "%";
    } else {
        document.getElementById("predictResult").innerText = "Unexpected response format";
    }
})

    .catch(error => {
        console.error("Error:", error);
        document.getElementById("predictResult").innerText = "Prediction error: " + error.message;
    });
}
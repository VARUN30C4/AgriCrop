async function uploadImage() {

    const file = document.getElementById("imageInput").files[0];

    if (!file) {
        alert("Please select an image");
        return;
    }

    document.getElementById("preview").src =
        URL.createObjectURL(file);

    const formData = new FormData();
    formData.append("file", file);

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/predict",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        document.getElementById("result").innerHTML = `
            <h2>Disease: ${data.disease}</h2>
            <h3>Confidence: ${data.confidence}%</h3>
        `;

    } catch (error) {

        console.error(error);

        document.getElementById("result").innerHTML = `
            <h2>Error connecting to server</h2>
        `;
    }
}
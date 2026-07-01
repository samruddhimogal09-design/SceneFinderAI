async function analyzeVideo() {

    let file = document.getElementById("videoFile").files[0];

    if (!file) {
        alert("Please select a video first!");
        return;
    }

    let formData = new FormData();
    formData.append("video", file);

    document.getElementById("result").innerHTML = `
        <div class="loading-card">
            <h2>🎬 Analyzing Video...</h2>
            <p>Please wait while Gemini analyzes the frames.</p>
        </div>
    `;

    let response = await fetch("/analyze", {
        method: "POST",
        body: formData
    });

    let data = await response.json();

    document.getElementById("result").innerHTML = `
<div class="movie-card">

    <img src="${data.poster}"
         class="movie-poster">

    <div class="movie-info">

        <h2>${data.title}</h2>

        <p>⭐ IMDb Rating: ${data.rating}</p>

        <p>🎭 Genre: ${data.genre}</p>

        <p>📅 Year: ${data.year}</p>

        <p>${data.plot}</p>

    </div>

</div>
`;
}
// ============================
// 📊 CHART
// ============================
window.threatChart = new Chart(document.getElementById("barChart"), {
    type: 'line',
    data: {
        labels: ["Low", "Medium", "High"],
        datasets: [{
            label: "Threat Analysis",
            data: [0, 0, 0],
            borderColor: "#38bdf8",
            backgroundColor: "rgba(56,189,248,0.2)",
            tension: 0.4,
            fill: true,
            pointBackgroundColor: "#fff",
            pointRadius: 6
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                labels: { color: "white" }
            }
        },
        scales: {
            x: { ticks: { color: "white" } },
            y: { ticks: { color: "white" } }
        }
    }
});

// ============================
// 📜 HISTORY BUTTON
// ============================
document.getElementById("historyBtn").addEventListener("click", function () {
    let section = document.getElementById("historySection");

    if (section.style.display === "none") {
        section.style.display = "block";
        loadHistory();
    } else {
        section.style.display = "none";
    }
});

// ============================
// 📜 LOAD HISTORY
// ============================
function loadHistory() {
    fetch('/get-history')
        .then(response => response.json())
        .then(data => {
            let list = document.getElementById("scanList");
            list.innerHTML = "";

            data.forEach(item => {
                let li = document.createElement("li");
                li.innerText =
                    "📌 " + item.name + " → " + item.risk + " (" + item.percent + "%)";
                list.appendChild(li);
            });
        });
}

// ============================
// 🌐 LIVE FEED BUTTON
// ============================
document.getElementById("liveFeedBtn").addEventListener("click", function () {

    let section = document.getElementById("liveFeedSection");

    if (section.style.display === "none") {
        section.style.display = "block";
        loadLiveFeed();
    } else {
        section.style.display = "none";
    }
});

// ============================
// 🌐 LOAD LIVE FEED
// ============================
function loadLiveFeed() {
    fetch('/live-feed')
        .then(res => res.json())
        .then(data => {
            let list = document.getElementById("liveFeedList");
            list.innerHTML = "";

            data.forEach(item => {
                let li = document.createElement("li");

                li.innerText =
                    "🌍 " + item.country + " → " + item.attack + " (" + item.level + ")";

                list.appendChild(li);
            });
        });
}
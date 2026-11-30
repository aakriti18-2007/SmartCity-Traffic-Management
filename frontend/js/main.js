
async function loadDashboard() {
    try {
        const response = await fetch("/api/dashboard");

        if (!response.ok) {
            throw new Error("Dashboard data could not be loaded");
        }

        const data = await response.json();

        document.getElementById("totalLocations").textContent =
            data.total_locations;

        document.getElementById("totalRoads").textContent =
            data.total_roads;

        document.getElementById("averageTraffic").textContent =
            data.average_traffic + " / 5";

        document.getElementById("congestedRoads").textContent =
            data.congested_roads;

    } catch (error) {
        console.error("Dashboard error:", error);
    }
}

document.addEventListener("DOMContentLoaded", loadDashboard);

let stockChart = null;

async function fetchPrice() {
    const ticker = document.getElementById("ticker").value;
    if (!ticker) return;

    const res = await fetch(`http://localhost:8000/price/${ticker}`);
    const data = await res.json();

    const priceElement = document.getElementById("price");

    if (data.detail) {
        priceElement.innerText = `Error: ${data.detail}`;
        return;
    }

    // Show latest closing price
    const latest = data.closing_prices[data.closing_prices.length - 1];
    priceElement.innerText = `${data.ticker} (latest close): $${latest.toFixed(2)}`;

    const ctx = document.getElementById('chart').getContext('2d');

    // Destroy old chart if it exists
    if (stockChart) {
        stockChart.destroy();
    }

    // Create new chart with 30-day data
    stockChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.dates,
            datasets: [{
                label: `${data.ticker} Closing Prices (Last 30 Days)`,
                data: data.closing_prices,
                fill: false,
                borderColor: 'rgba(54, 162, 235, 1)',
                backgroundColor: 'rgba(54, 162, 235, 0.5)',
                tension: 0.2
            }]
        },
        options: {
            scales: {
                y: { beginAtZero: false },
                x: { ticks: { maxRotation: 90, minRotation: 45 } }
            }
        }
    });
}

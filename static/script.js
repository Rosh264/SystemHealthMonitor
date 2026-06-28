// ==========================================
// CONFIGURATION & STATE
// ==========================================
const API_URL = '/api/devices';
const REFRESH_RATE = 5000; // 5 seconds
const OFFLINE_THRESHOLD = 15000; // 15 seconds in milliseconds
const MAX_CHART_POINTS = 30;

// Chart Instances
let fleetCpuChart, fleetRamChart;

// ==========================================
// INITIALIZATION
// ==========================================
document.addEventListener('DOMContentLoaded', () => {
    initCharts();
    fetchData(); // Initial fetch
    setInterval(fetchData, REFRESH_RATE); // Background loop
});

// ==========================================
// API FETCH & DATA PROCESSING
// ==========================================
async function fetchData() {
    try {
        const response = await fetch(API_URL);
        if (!response.ok) throw new Error("Network response was not ok");
        
        const data = await response.json();
        processTelemetry(data);
    } catch (error) {
        console.error("Dashboard Error: Failed to fetch device data.", error);
    }
}

function processTelemetry(devices) {
    const now = new Date();
    let onlineCount = 0;
    let offlineCount = 0;
    let totalCpu = 0;
    let totalRam = 0;

    const deviceContainer = document.getElementById('device-container');
    deviceContainer.innerHTML = ''; // Clear loading state or old data

    // Loop through each device from our Python backend
    for (const [deviceId, telemetry] of Object.entries(devices)) {
        
        // 1. Calculate Offline Status
        const lastSeen = new Date(telemetry.last_seen);
        const timeDiff = now - lastSeen;
        const isOffline = timeDiff > OFFLINE_THRESHOLD;

        if (isOffline) {
            offlineCount++;
        } else {
            onlineCount++;
            totalCpu += telemetry.cpu.percent;
            totalRam += telemetry.ram.percent;
        }

        // 2. Build the Device Card HTML
        const cardHtml = createDeviceCard(telemetry, isOffline);
        deviceContainer.insertAdjacentHTML('beforeend', cardHtml);
    }

    // 3. Update Global Fleet Stats
    const avgCpu = onlineCount > 0 ? (totalCpu / onlineCount).toFixed(1) : 0;
    const avgRam = onlineCount > 0 ? (totalRam / onlineCount).toFixed(1) : 0;

    document.getElementById('global-online').innerText = onlineCount;
    document.getElementById('global-offline').innerText = offlineCount;
    document.getElementById('global-cpu').innerText = `${avgCpu}%`;
    document.getElementById('global-ram').innerText = `${avgRam}%`;

    // 4. Update Charts
    updateCharts(avgCpu, avgRam);
}

// ==========================================
// UI COMPONENT BUILDER
// ==========================================
function createDeviceCard(device, isOffline) {
    const statusClass = isOffline ? 'status-offline' : 'status-online';
    const statusText = isOffline ? 'OFFLINE' : 'ONLINE';
    const cardOpacity = isOffline ? 'opacity: 0.6; filter: grayscale(1);' : '';

    return `
        <div class="device-card" style="${cardOpacity}">
            <div class="device-header">
                <div class="device-title">💻 ${device.hostname}</div>
                <div class="status-badge ${statusClass}">${statusText}</div>
            </div>
            
            <div class="metric-row">
                <span class="metric-label">OS:</span>
                <span class="metric-value">${device.os}</span>
            </div>
            <div class="metric-row">
                <span class="metric-label">CPU Usage:</span>
                <span class="metric-value">${device.cpu.percent}% (${device.cpu.cores} Cores)</span>
            </div>
            <div class="metric-row">
                <span class="metric-label">RAM Usage:</span>
                <span class="metric-value">${device.ram.used} / ${device.ram.total} (${device.ram.percent}%)</span>
            </div>
            <div class="metric-row">
                <span class="metric-label">Disk Usage:</span>
                <span class="metric-value">${device.disk.used} / ${device.disk.total} (${device.disk.percent}%)</span>
            </div>
            <div class="metric-row">
                <span class="metric-label">Battery:</span>
                <span class="metric-value">${device.battery.percent}% ${device.battery.charging ? '⚡ (Charging)' : '🔋'}</span>
            </div>
            <div class="metric-row" style="margin-top: 10px; font-size: 0.8rem; color: #94a3b8;">
                <span>Last update: ${new Date(device.last_seen).toLocaleTimeString()}</span>
            </div>
        </div>
    `;
}

// ==========================================
// CHART.JS LOGIC
// ==========================================
function initCharts() {
    const commonOptions = {
        responsive: true,
        maintainAspectRatio: false,
        animation: { duration: 400 },
        scales: {
            y: { beginAtZero: true, max: 100 }
        },
        plugins: { legend: { display: false } }
    };

    const ctxCpu = document.getElementById('cpuChart').getContext('2d');
    fleetCpuChart = new Chart(ctxCpu, {
        type: 'line',
        data: {
            labels: [], // Time stamps
            datasets: [{
                label: 'Fleet CPU %',
                data: [],
                borderColor: '#2563eb',
                backgroundColor: 'rgba(37, 99, 235, 0.1)',
                fill: true,
                tension: 0.4
            }]
        },
        options: commonOptions
    });

    const ctxRam = document.getElementById('ramChart').getContext('2d');
    fleetRamChart = new Chart(ctxRam, {
        type: 'line',
        data: {
            labels: [],
            datasets: [{
                label: 'Fleet RAM %',
                data: [],
                borderColor: '#10b981',
                backgroundColor: 'rgba(16, 185, 129, 0.1)',
                fill: true,
                tension: 0.4
            }]
        },
        options: commonOptions
    });
}

function updateCharts(cpuVal, ramVal) {
    const timeLabel = new Date().toLocaleTimeString();

    // Helper function to update a specific chart
    const pushData = (chart, val) => {
        chart.data.labels.push(timeLabel);
        chart.data.datasets[0].data.push(val);

        // Keep only the last 30 data points
        if (chart.data.labels.length > MAX_CHART_POINTS) {
            chart.data.labels.shift();
            chart.data.datasets[0].data.shift();
        }
        chart.update();
    };

    pushData(fleetCpuChart, cpuVal);
    pushData(fleetRamChart, ramVal);
}
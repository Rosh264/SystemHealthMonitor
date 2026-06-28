document.addEventListener('DOMContentLoaded', () => {
    fetchAlerts();
    fetchHistory();
});

async function fetchAlerts() {
    try {
        const response = await fetch('/api/alerts');
        const alerts = await response.json();
        
        const container = document.getElementById('alerts-container');
        container.innerHTML = '';

        if (alerts.length === 0) {
            container.innerHTML = '<p style="color: var(--status-online);">No recent alerts. System is healthy.</p>';
            return;
        }

        alerts.forEach(alert => {
            const color = alert.level === 'critical' ? 'var(--status-critical)' : '#f59e0b'; // Red or Orange
            const html = `
                <div style="padding: 0.75rem; border-left: 4px solid ${color}; background: #f8fafc; margin-bottom: 0.5rem; border-radius: 4px;">
                    <strong>[${new Date(alert.timestamp).toLocaleString()}]</strong> 
                    ${alert.device} - <span style="color: ${color}; font-weight: bold;">${alert.message}</span>
                </div>
            `;
            container.insertAdjacentHTML('beforeend', html);
        });

    } catch (error) {
        console.error("Failed to fetch alerts", error);
    }
}

async function fetchHistory() {
    try {
        const response = await fetch('/api/history');
        const logs = await response.json();
        
        const tbody = document.getElementById('history-table-body');
        tbody.innerHTML = '';

        if (logs.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" style="padding: 1rem;">No history data found.</td></tr>';
            return;
        }

        // Render the logs into table rows
        logs.forEach(log => {
            const html = `
                <tr style="border-bottom: 1px solid var(--border-color);">
                    <td style="padding: 1rem;">${new Date(log.timestamp).toLocaleString()}</td>
                    <td style="padding: 1rem; font-weight: bold;">${log.device_id}</td>
                    <td style="padding: 1rem;">${log.cpu.percent}%</td>
                    <td style="padding: 1rem;">${log.ram.percent}%</td>
                    <td style="padding: 1rem;">${log.disk.percent}%</td>
                </tr>
            `;
            tbody.insertAdjacentHTML('beforeend', html);
        });

    } catch (error) {
        console.error("Failed to fetch history", error);
    }
}
// Admin Dashboard JavaScript
document.addEventListener('DOMContentLoaded', function() {
    const chartDataEl = document.getElementById('chart-data');
    if (chartDataEl) {
        const vehicleData = JSON.parse(chartDataEl.getAttribute('data-vehicle-distribution'));
        
        if (vehicleData && vehicleData.length > 0) {
            const ctx = document.getElementById('vehicle-chart').getContext('2d');
            new Chart(ctx, {
                type: 'doughnut',
                data: {
                    labels: vehicleData.map(v => v[0]),
                    datasets: [{
                        data: vehicleData.map(v => v[1]),
                        backgroundColor: ['#00d4ff', '#ff6b35', '#4CAF50', '#9c27b0']
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false
                }
            });
        }
    }
});

// Telemetry Dashboard JavaScript
let telemetrySocket;
let charts = {};

document.addEventListener('DOMContentLoaded', function() {
    const vehicleDataEl = document.getElementById('vehicle-data');
    if (vehicleDataEl) {
        const vehicleId = vehicleDataEl.getAttribute('data-vehicle-id');
        initTelemetry(vehicleId);
    }
});

function initTelemetry(vehicleId) {
    telemetrySocket = io('/telemetry');
    
    telemetrySocket.on('connect', function() {
        console.log('Connected to telemetry server');
        telemetrySocket.emit('request_telemetry', {vehicle_id: vehicleId});
    });
    
    telemetrySocket.on('telemetry_update', function(data) {
        updateDashboard(data);
    });
    
    telemetrySocket.on('critical_alert', function(alert) {
        showAlert(alert);
    });
    
    setInterval(() => {
        telemetrySocket.emit('request_telemetry', {vehicle_id: vehicleId});
    }, 2000);
}

function updateDashboard(data) {
    document.getElementById('battery-percentage').textContent = data.battery_percentage.toFixed(1) + '%';
    updateGauge('battery-gauge', data.battery_percentage);
    
    document.getElementById('current-speed').textContent = data.speed.toFixed(0) + ' km/h';
    updateGauge('speed-gauge', data.speed);
    
    const temp = data.motor_temperature.toFixed(1);
    document.getElementById('motor-temp').textContent = temp + '°C';
    updateGauge('temp-gauge', data.motor_temperature);
    
    const tempStatus = document.getElementById('temp-status');
    if (temp > 70) {
        tempStatus.textContent = 'High';
        tempStatus.className = 'status-indicator warning';
    } else {
        tempStatus.textContent = 'Normal';
        tempStatus.className = 'status-indicator success';
    }
    
    if (data.battery_percentage < 20) {
        addAlert('Low battery: ' + data.battery_percentage.toFixed(1) + '%', 'danger');
    }
    
    if (data.motor_temperature > 70) {
        addAlert('High temperature: ' + temp + '°C', 'warning');
    }
}

function updateGauge(canvasId, value) {
    const canvas = document.getElementById(canvasId);
    if (!canvas) return;
    
    if (!charts[canvasId]) {
        charts[canvasId] = new Chart(canvas, {
            type: 'doughnut',
            data: {
                datasets: [{
                    data: [value, 100 - value],
                    backgroundColor: ['#4CAF50', '#e0e0e0'],
                    borderWidth: 0
                }]
            },
            options: {
                circumference: 180,
                rotation: 270,
                cutout: '70%',
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { display: false },
                    tooltip: { enabled: false }
                }
            }
        });
    } else {
        charts[canvasId].data.datasets[0].data = [value, 100 - value];
        charts[canvasId].update('none');
    }
}

function addAlert(message, type) {
    const container = document.getElementById('alerts-container');
    if (!container) return;
    
    const alert = document.createElement('p');
    alert.className = 'alert-item ' + type;
    alert.innerHTML = '<i class="fas fa-exclamation-circle"></i> ' + message;
    container.insertBefore(alert, container.firstChild);
    
    while (container.children.length > 5) {
        container.removeChild(container.lastChild);
    }
}

function showAlert(alert) {
    if (typeof OlaElectric !== 'undefined') {
        OlaElectric.showToast(alert.message, alert.severity);
    }
    addAlert(alert.message, alert.severity);
}

// VC/VT Overview page JavaScript

let enrollmentChart = null;
let capacityChart = null;

document.addEventListener('DOMContentLoaded', function() {
    loadEnrollmentChart();
    loadCapacityData();
    
    // Auto-refresh every 45 seconds
    setInterval(() => {
        loadEnrollmentChart();
        loadCapacityData();
        showRefreshIndicator();
    }, 45000);
});

// Load enrollment chart
async function loadEnrollmentChart() {
    try {
        const response = await fetch('/api/vc-vt/enrollment');
        const data = await response.json();
        
        const ctx = document.getElementById('vcVtEnrollmentChart');
        if (enrollmentChart) {
            enrollmentChart.destroy();
        }
        
        enrollmentChart = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: data.labels,
                datasets: [{
                    data: data.data,
                    backgroundColor: [
                        'rgba(153, 102, 255, 0.6)',
                        'rgba(255, 159, 64, 0.6)'
                    ],
                    borderColor: [
                        'rgba(153, 102, 255, 1)',
                        'rgba(255, 159, 64, 1)'
                    ],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true
            }
        });
    } catch (error) {
        console.error('Error loading enrollment chart:', error);
    }
}

// Load capacity data
async function loadCapacityData() {
    try {
        const response = await fetch('/api/vc-vt/capacity');
        const data = await response.json();
        
        // Update VC data
        document.getElementById('vc-capacity').textContent = data.vc.total_capacity.toLocaleString();
        document.getElementById('vc-enrollment').textContent = data.vc.current_enrollment.toLocaleString();
        const vcPercent = data.vc.total_capacity > 0 
            ? Math.round((data.vc.current_enrollment / data.vc.total_capacity) * 100) 
            : 0;
        document.getElementById('vc-progress').style.width = `${vcPercent}%`;
        document.getElementById('vc-progress').textContent = `${vcPercent}%`;
        document.getElementById('vc-progress').setAttribute('aria-valuenow', vcPercent);
        
        // Update VT data
        document.getElementById('vt-capacity').textContent = data.vt.total_capacity.toLocaleString();
        document.getElementById('vt-enrollment').textContent = data.vt.current_enrollment.toLocaleString();
        const vtPercent = data.vt.total_capacity > 0 
            ? Math.round((data.vt.current_enrollment / data.vt.total_capacity) * 100) 
            : 0;
        document.getElementById('vt-progress').style.width = `${vtPercent}%`;
        document.getElementById('vt-progress').textContent = `${vtPercent}%`;
        document.getElementById('vt-progress').setAttribute('aria-valuenow', vtPercent);
        
        // Update capacity chart
        const ctx = document.getElementById('capacityChart');
        if (capacityChart) {
            capacityChart.destroy();
        }
        
        capacityChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: ['VC Centers', 'VT Centers'],
                datasets: [
                    {
                        label: 'Total Capacity',
                        data: [data.vc.total_capacity, data.vt.total_capacity],
                        backgroundColor: 'rgba(54, 162, 235, 0.6)',
                        borderColor: 'rgba(54, 162, 235, 1)',
                        borderWidth: 1
                    },
                    {
                        label: 'Current Enrollment',
                        data: [data.vc.current_enrollment, data.vt.current_enrollment],
                        backgroundColor: 'rgba(75, 192, 192, 0.6)',
                        borderColor: 'rgba(75, 192, 192, 1)',
                        borderWidth: 1
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });
    } catch (error) {
        console.error('Error loading capacity data:', error);
    }
}

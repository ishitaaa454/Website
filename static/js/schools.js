// Schools page JavaScript

let schoolsChart = null;
let schoolsDistrictChart = null;
let schoolsSizeChart = null;
let currentPage = 1;

document.addEventListener('DOMContentLoaded', function() {
    loadSchoolsChart();
    loadSchoolsDistrictChart();
    loadSchoolsSizeChart();
    loadSchoolsTable();
    
    // Pagination handlers
    document.getElementById('prev-page').addEventListener('click', () => {
        if (currentPage > 1) {
            currentPage--;
            loadSchoolsTable();
        }
    });
    
    document.getElementById('next-page').addEventListener('click', () => {
        currentPage++;
        loadSchoolsTable();
    });
    
    // Auto-refresh every 45 seconds
    setInterval(() => {
        loadSchoolsChart();
        loadSchoolsDistrictChart();
        loadSchoolsSizeChart();
        loadSchoolsTable();
        showRefreshIndicator();
    }, 45000);
});

// Load schools chart
async function loadSchoolsChart() {
    try {
        const response = await fetch('/api/schools/by_state');
        const data = await response.json();
        
        const ctx = document.getElementById('schoolsChart');
        if (schoolsChart) {
            schoolsChart.destroy();
        }
        
        schoolsChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Number of Schools',
                    data: data.data,
                    backgroundColor: ['#FFD6E8', '#D6E8FF', '#D6FFE8', '#E8D6FF', '#FFF6D6'],
                    borderColor: ['#FFB8D6', '#B8D6FF', '#B8FFD6', '#D6B8FF', '#FFE6B8'],
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: { color: '#5a5a5a' },
                        grid: { color: 'rgba(0, 0, 0, 0.05)' }
                    },
                    x: {
                        ticks: { color: '#5a5a5a' },
                        grid: { color: 'rgba(0, 0, 0, 0.05)' }
                    }
                }
            }
        });
    } catch (error) {
        console.error('Error loading schools chart:', error);
    }
}

// Load schools table
async function loadSchoolsTable() {
    try {
        const response = await fetch(`/api/schools/list?page=${currentPage}`);
        const data = await response.json();
        
        const tbody = document.getElementById('schools-table');
        const pageInfo = document.getElementById('page-info');
        const prevBtn = document.getElementById('prev-page');
        const nextBtn = document.getElementById('next-page');
        
        if (data.schools && data.schools.length > 0) {
            tbody.innerHTML = data.schools.map(school => `
                <tr>
                    <td>${school.id}</td>
                    <td>${school.name || '-'}</td>
                    <td>${school.code || '-'}</td>
                    <td>${school.state || '-'}</td>
                    <td>${school.district || '-'}</td>
                    <td>${school.total_students || 0}</td>
                    <td>${school.total_teachers || 0}</td>
                    <td>${school.established_year || '-'}</td>
                </tr>
            `).join('');
            
            const totalPages = Math.ceil(data.total / data.per_page);
            pageInfo.textContent = `Page ${currentPage} of ${totalPages}`;
            
            prevBtn.disabled = currentPage === 1;
            nextBtn.disabled = currentPage >= totalPages;
        } else {
            tbody.innerHTML = '<tr><td colspan="8" class="text-center">No data available</td></tr>';
            prevBtn.disabled = true;
            nextBtn.disabled = true;
        }
    } catch (error) {
        console.error('Error loading schools table:', error);
    }
}

// Load schools by district chart
async function loadSchoolsDistrictChart() {
    try {
        const response = await fetch('/api/schools/by_district');
        const data = await response.json();
        
        const ctx = document.getElementById('schoolsDistrictChart');
        if (schoolsDistrictChart) {
            schoolsDistrictChart.destroy();
        }
        
        schoolsDistrictChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Schools',
                    data: data.data,
                    backgroundColor: '#E8D6FF',
                    borderColor: '#D6B8FF',
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                indexAxis: 'y',
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        ticks: { color: '#5a5a5a' },
                        grid: { color: 'rgba(0, 0, 0, 0.05)' }
                    },
                    x: {
                        beginAtZero: true,
                        ticks: { color: '#5a5a5a' },
                        grid: { color: 'rgba(0, 0, 0, 0.05)' }
                    }
                }
            }
        });
    } catch (error) {
        console.error('Error loading schools district chart:', error);
    }
}

// Load schools size chart
async function loadSchoolsSizeChart() {
    try {
        const response = await fetch('/api/schools/students_distribution');
        const data = await response.json();
        
        const ctx = document.getElementById('schoolsSizeChart');
        if (schoolsSizeChart) {
            schoolsSizeChart.destroy();
        }
        
        schoolsSizeChart = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: data.labels,
                datasets: [{
                    data: data.data,
                    backgroundColor: ['#FFD6E8', '#D6E8FF', '#D6FFE8', '#E8D6FF'],
                    borderColor: ['#FFB8D6', '#B8D6FF', '#B8FFD6', '#D6B8FF'],
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                plugins: {
                    legend: {
                        labels: { color: '#5a5a5a' }
                    }
                }
            }
        });
    } catch (error) {
        console.error('Error loading schools size chart:', error);
    }
}

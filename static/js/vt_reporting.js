// VT Reporting page JavaScript

let vtReportingChart = null;
let currentPage = 1;

document.addEventListener('DOMContentLoaded', function() {
    loadVTReportingChart();
    loadVTReportingTable();
    
    // Pagination handlers
    document.getElementById('prev-page').addEventListener('click', () => {
        if (currentPage > 1) {
            currentPage--;
            loadVTReportingTable();
        }
    });
    
    document.getElementById('next-page').addEventListener('click', () => {
        currentPage++;
        loadVTReportingTable();
    });
    
    // Auto-refresh every 45 seconds
    setInterval(() => {
        loadVTReportingChart();
        loadVTReportingTable();
        showRefreshIndicator();
    }, 45000);
});

// Load VT reporting chart
async function loadVTReportingChart() {
    try {
        const response = await fetch('/api/vt-reporting/status');
        const data = await response.json();
        
        const ctx = document.getElementById('vtReportingChart');
        if (vtReportingChart) {
            vtReportingChart.destroy();
        }
        
        vtReportingChart = new Chart(ctx, {
            type: 'pie',
            data: {
                labels: data.labels,
                datasets: [{
                    data: data.data,
                    backgroundColor: [
                        'rgba(255, 99, 132, 0.6)',
                        'rgba(54, 162, 235, 0.6)',
                        'rgba(255, 206, 86, 0.6)',
                        'rgba(75, 192, 192, 0.6)'
                    ],
                    borderColor: [
                        'rgba(255, 99, 132, 1)',
                        'rgba(54, 162, 235, 1)',
                        'rgba(255, 206, 86, 1)',
                        'rgba(75, 192, 192, 1)'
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
        console.error('Error loading VT reporting chart:', error);
    }
}

// Load VT reporting table
async function loadVTReportingTable() {
    try {
        const response = await fetch(`/api/vt-reporting/list?page=${currentPage}`);
        const data = await response.json();
        
        const tbody = document.getElementById('vt-reporting-table');
        const pageInfo = document.getElementById('page-info');
        const prevBtn = document.getElementById('prev-page');
        const nextBtn = document.getElementById('next-page');
        
        if (data.reports && data.reports.length > 0) {
            tbody.innerHTML = data.reports.map(report => `
                <tr>
                    <td>${report.id}</td>
                    <td>${report.vt_name || '-'}</td>
                    <td>${report.report_type || '-'}</td>
                    <td>${formatDate(report.report_date)}</td>
                    <td>${report.attendance_count || 0}</td>
                    <td>${report.activities_completed || 0}</td>
                    <td><span class="badge bg-${getStatusColor(report.status)}">${report.status || '-'}</span></td>
                </tr>
            `).join('');
            
            const totalPages = Math.ceil(data.total / data.per_page);
            pageInfo.textContent = `Page ${currentPage} of ${totalPages}`;
            
            prevBtn.disabled = currentPage === 1;
            nextBtn.disabled = currentPage >= totalPages;
        } else {
            tbody.innerHTML = '<tr><td colspan="7" class="text-center">No data available</td></tr>';
            prevBtn.disabled = true;
            nextBtn.disabled = true;
        }
    } catch (error) {
        console.error('Error loading VT reporting table:', error);
    }
}

// Get status color for badge
function getStatusColor(status) {
    const colors = {
        'Submitted': 'info',
        'Pending': 'warning',
        'Approved': 'success',
        'Rejected': 'danger'
    };
    return colors[status] || 'secondary';
}

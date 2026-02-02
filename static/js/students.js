// Students page JavaScript

let studentsChart = null;
let currentPage = 1;

document.addEventListener('DOMContentLoaded', function() {
    loadStudentsChart();
    loadStudentsTable();
    
    // Pagination handlers
    document.getElementById('prev-page').addEventListener('click', () => {
        if (currentPage > 1) {
            currentPage--;
            loadStudentsTable();
        }
    });
    
    document.getElementById('next-page').addEventListener('click', () => {
        currentPage++;
        loadStudentsTable();
    });
    
    // Auto-refresh every 45 seconds
    setInterval(() => {
        loadStudentsChart();
        loadStudentsTable();
        showRefreshIndicator();
    }, 45000);
});

// Load students chart
async function loadStudentsChart() {
    try {
        const response = await fetch('/api/students/by_day');
        const data = await response.json();
        
        const ctx = document.getElementById('studentsChart');
        if (studentsChart) {
            studentsChart.destroy();
        }
        
        studentsChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Student Registrations',
                    data: data.data,
                    borderColor: 'rgba(75, 192, 192, 1)',
                    backgroundColor: 'rgba(75, 192, 192, 0.2)',
                    tension: 0.4,
                    fill: true
                }]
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
        console.error('Error loading students chart:', error);
    }
}

// Load students table
async function loadStudentsTable() {
    try {
        const response = await fetch(`/api/students/list?page=${currentPage}`);
        const data = await response.json();
        
        const tbody = document.getElementById('students-table');
        const pageInfo = document.getElementById('page-info');
        const prevBtn = document.getElementById('prev-page');
        const nextBtn = document.getElementById('next-page');
        
        if (data.students && data.students.length > 0) {
            tbody.innerHTML = data.students.map(student => `
                <tr>
                    <td>${student.id}</td>
                    <td>${student.student_name || '-'}</td>
                    <td>${student.school_name || '-'}</td>
                    <td>${student.class_level || '-'}</td>
                    <td>${student.age || '-'}</td>
                    <td>${student.gender || '-'}</td>
                    <td>${formatDate(student.registration_date)}</td>
                    <td><span class="badge bg-${student.status === 'active' ? 'success' : 'secondary'}">${student.status || '-'}</span></td>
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
        console.error('Error loading students table:', error);
    }
}

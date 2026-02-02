// Dashboard JavaScript

let charts = {};
let currentPage = {
    schools: 1,
    students: 1
};

// Initialize dashboard
document.addEventListener('DOMContentLoaded', function() {
    loadDashboardData();
    loadRecentData();
    
    // Auto-refresh every 30 seconds
    setInterval(() => {
        loadDashboardData();
        loadRecentData();
        showRefreshIndicator();
    }, 30000);
});

// Load dashboard summary data
async function loadDashboardData() {
    try {
        const response = await fetch('/api/dashboard/summary');
        const data = await response.json();
        
        // Update KPI cards
        document.getElementById('kpi-schools').textContent = data.total_schools.toLocaleString();
        document.getElementById('kpi-students').textContent = data.total_students.toLocaleString();
        document.getElementById('kpi-reports').textContent = data.total_reports.toLocaleString();
        document.getElementById('kpi-centers').textContent = (data.total_vc + data.total_vt).toLocaleString();
        
        // Load charts
        loadSchoolsByStateChart();
        loadStudentsByDayChart();
        loadVTReportingStatusChart();
        loadVCVTEnrollmentChart();
        loadStudentsByClassChart();
        loadStudentsByGenderChart();
        loadSchoolsByDistrictChart();
        loadSchoolsSizeChart();
        loadStudentsStatusChart();
        loadVTReportingTypeChart();
        loadProgramsStatusChart();
        loadVTAttendanceTrendChart();
    } catch (error) {
        console.error('Error loading dashboard data:', error);
    }
}

// Load schools by state chart
async function loadSchoolsByStateChart() {
    try {
        const response = await fetch('/api/schools/by_state');
        const data = await response.json();
        
        const ctx = document.getElementById('schoolsByStateChart');
        if (charts.schoolsByState) {
            charts.schoolsByState.destroy();
        }
        
        charts.schoolsByState = new Chart(ctx, {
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
                        ticks: {
                            color: '#5a5a5a'
                        },
                        grid: {
                            color: 'rgba(0, 0, 0, 0.05)'
                        }
                    },
                    x: {
                        ticks: {
                            color: '#5a5a5a'
                        },
                        grid: {
                            color: 'rgba(0, 0, 0, 0.05)'
                        }
                    }
                }
            }
        });
    } catch (error) {
        console.error('Error loading schools chart:', error);
    }
}

// Load students by day chart
async function loadStudentsByDayChart() {
    try {
        const response = await fetch('/api/students/by_day');
        const data = await response.json();
        
        const ctx = document.getElementById('studentsByDayChart');
        if (charts.studentsByDay) {
            charts.studentsByDay.destroy();
        }
        
        charts.studentsByDay = new Chart(ctx, {
            type: 'line',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Registrations',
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

// Load VT reporting status chart
async function loadVTReportingStatusChart() {
    try {
        const response = await fetch('/api/vt-reporting/status');
        const data = await response.json();
        
        const ctx = document.getElementById('vtReportingStatusChart');
        if (charts.vtReportingStatus) {
            charts.vtReportingStatus.destroy();
        }
        
        charts.vtReportingStatus = new Chart(ctx, {
            type: 'pie',
            data: {
                labels: data.labels,
                datasets: [{
                    data: data.data,
                    backgroundColor: ['#FFD6E8', '#D6E8FF', '#D6FFE8', '#E8D6FF', '#FFF6D6', '#FFE8D6'],
                    borderColor: ['#FFB8D6', '#B8D6FF', '#B8FFD6', '#D6B8FF', '#FFE6B8', '#FFD8B8'],
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                plugins: {
                    legend: {
                        labels: {
                            color: '#5a5a5a'
                        }
                    }
                }
            }
        });
    } catch (error) {
        console.error('Error loading VT reporting chart:', error);
    }
}

// Load VC/VT enrollment chart
async function loadVCVTEnrollmentChart() {
    try {
        const response = await fetch('/api/vc-vt/enrollment');
        const data = await response.json();
        
        const ctx = document.getElementById('vcVtEnrollmentChart');
        if (charts.vcVtEnrollment) {
            charts.vcVtEnrollment.destroy();
        }
        
        charts.vcVtEnrollment = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: data.labels,
                datasets: [{
                    data: data.data,
                    backgroundColor: ['#D6E8FF', '#FFE8D6'],
                    borderColor: ['#B8D6FF', '#FFD8B8'],
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                plugins: {
                    legend: {
                        labels: {
                            color: '#5a5a5a'
                        }
                    }
                }
            }
        });
    } catch (error) {
        console.error('Error loading VC/VT enrollment chart:', error);
    }
}

// Load recent data tables
async function loadRecentData() {
    await loadRecentSchools();
    await loadRecentStudents();
}

// Load recent schools
async function loadRecentSchools() {
    try {
        const response = await fetch('/api/schools/list?page=1');
        const data = await response.json();
        
        const tbody = document.getElementById('recent-schools-table');
        if (data.schools && data.schools.length > 0) {
            tbody.innerHTML = data.schools.slice(0, 5).map(school => `
                <tr>
                    <td>${school.name || '-'}</td>
                    <td>${school.state || '-'}</td>
                    <td>${school.total_students || 0}</td>
                </tr>
            `).join('');
        } else {
            tbody.innerHTML = '<tr><td colspan="3" class="text-center">No data available</td></tr>';
        }
    } catch (error) {
        console.error('Error loading recent schools:', error);
    }
}

// Load recent students
async function loadRecentStudents() {
    try {
        const response = await fetch('/api/students/list?page=1');
        const data = await response.json();
        
        const tbody = document.getElementById('recent-students-table');
        if (data.students && data.students.length > 0) {
            tbody.innerHTML = data.students.slice(0, 5).map(student => `
                <tr>
                    <td>${student.student_name || '-'}</td>
                    <td>${student.class_level || '-'}</td>
                    <td><span class="badge bg-${student.status === 'active' ? 'success' : 'secondary'}">${student.status || '-'}</span></td>
                </tr>
            `).join('');
        } else {
            tbody.innerHTML = '<tr><td colspan="3" class="text-center">No data available</td></tr>';
        }
    } catch (error) {
        console.error('Error loading recent students:', error);
    }
}

// Load students by class chart
async function loadStudentsByClassChart() {
    try {
        const response = await fetch('/api/students/by_class');
        const data = await response.json();
        
        const ctx = document.getElementById('studentsByClassChart');
        if (charts.studentsByClass) {
            charts.studentsByClass.destroy();
        }
        
        charts.studentsByClass = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Students',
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
        console.error('Error loading students by class chart:', error);
    }
}

// Load students by gender chart
async function loadStudentsByGenderChart() {
    try {
        const response = await fetch('/api/students/by_gender');
        const data = await response.json();
        
        const ctx = document.getElementById('studentsByGenderChart');
        if (charts.studentsByGender) {
            charts.studentsByGender.destroy();
        }
        
        charts.studentsByGender = new Chart(ctx, {
            type: 'pie',
            data: {
                labels: data.labels,
                datasets: [{
                    data: data.data,
                    backgroundColor: ['#FFD6E8', '#D6E8FF', '#D6FFE8'],
                    borderColor: ['#FFB8D6', '#B8D6FF', '#B8FFD6'],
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
        console.error('Error loading students by gender chart:', error);
    }
}

// Load schools by district chart
async function loadSchoolsByDistrictChart() {
    try {
        const response = await fetch('/api/schools/by_district');
        const data = await response.json();
        
        const ctx = document.getElementById('schoolsByDistrictChart');
        if (charts.schoolsByDistrict) {
            charts.schoolsByDistrict.destroy();
        }
        
        charts.schoolsByDistrict = new Chart(ctx, {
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
        console.error('Error loading schools by district chart:', error);
    }
}

// Load schools size distribution chart
async function loadSchoolsSizeChart() {
    try {
        const response = await fetch('/api/schools/students_distribution');
        const data = await response.json();
        
        const ctx = document.getElementById('schoolsSizeChart');
        if (charts.schoolsSize) {
            charts.schoolsSize.destroy();
        }
        
        charts.schoolsSize = new Chart(ctx, {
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

// Load students status chart
async function loadStudentsStatusChart() {
    try {
        const response = await fetch('/api/students/by_status');
        const data = await response.json();
        
        const ctx = document.getElementById('studentsStatusChart');
        if (charts.studentsStatus) {
            charts.studentsStatus.destroy();
        }
        
        charts.studentsStatus = new Chart(ctx, {
            type: 'pie',
            data: {
                labels: data.labels,
                datasets: [{
                    data: data.data,
                    backgroundColor: ['#D6FFE8', '#E8E8E8', '#FFE8D6', '#D6E8FF'],
                    borderColor: ['#B8FFD6', '#D8D8D8', '#FFD8B8', '#B8D6FF'],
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
        console.error('Error loading students status chart:', error);
    }
}

// Load VT reporting by type chart
async function loadVTReportingTypeChart() {
    try {
        const response = await fetch('/api/vt-reporting/by_type');
        const data = await response.json();
        
        const ctx = document.getElementById('vtReportingTypeChart');
        if (charts.vtReportingType) {
            charts.vtReportingType.destroy();
        }
        
        charts.vtReportingType = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Reports',
                    data: data.data,
                    backgroundColor: '#FFF6D6',
                    borderColor: '#FFE6B8',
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
        console.error('Error loading VT reporting type chart:', error);
    }
}

// Load programs status chart
async function loadProgramsStatusChart() {
    try {
        const response = await fetch('/api/programs/by_status');
        const data = await response.json();
        
        const ctx = document.getElementById('programsStatusChart');
        if (charts.programsStatus) {
            charts.programsStatus.destroy();
        }
        
        charts.programsStatus = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: data.labels,
                datasets: [{
                    data: data.data,
                    backgroundColor: ['#D6FFE8', '#E8E8E8', '#FFE8D6', '#D6E8FF'],
                    borderColor: ['#B8FFD6', '#D8D8D8', '#FFD8B8', '#B8D6FF'],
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
        console.error('Error loading programs status chart:', error);
    }
}

// Load VT attendance trend chart
async function loadVTAttendanceTrendChart() {
    try {
        const response = await fetch('/api/vt-reporting/attendance_trend');
        const data = await response.json();
        
        const ctx = document.getElementById('vtAttendanceTrendChart');
        if (charts.vtAttendanceTrend) {
            charts.vtAttendanceTrend.destroy();
        }
        
        charts.vtAttendanceTrend = new Chart(ctx, {
            type: 'line',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Average Attendance',
                    data: data.data,
                    borderColor: '#FFD6E8',
                    backgroundColor: 'rgba(255, 214, 232, 0.3)',
                    tension: 0.4,
                    fill: true,
                    borderWidth: 3
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                plugins: {
                    legend: {
                        labels: { color: '#5a5a5a' }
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
        console.error('Error loading VT attendance trend chart:', error);
    }
}

// Main JavaScript file for Nacsanjeevan Website

// Utility function to format dates
function formatDate(dateString) {
    if (!dateString) return '-';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { 
        year: 'numeric', 
        month: 'short', 
        day: 'numeric' 
    });
}

// Utility function to format timestamps
function formatDateTime(dateString) {
    if (!dateString) return '-';
    const date = new Date(dateString);
    return date.toLocaleString('en-US', { 
        year: 'numeric', 
        month: 'short', 
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// Show auto-refresh indicator
function showRefreshIndicator() {
    const indicator = document.getElementById('refresh-indicator');
    if (indicator) {
        indicator.classList.add('active');
        setTimeout(() => {
            indicator.classList.remove('active');
        }, 2000);
    }
}

// Create refresh indicator element if it doesn't exist
if (document.body) {
    const indicator = document.createElement('div');
    indicator.id = 'refresh-indicator';
    indicator.className = 'auto-refresh-indicator';
    indicator.textContent = '🔄 Data refreshed';
    document.body.appendChild(indicator);
}

// ================================
// GLOBAL STATE
// ================================

let departmentChart = null;
let categoryChart = null;
let forecastChart = null;

// ================================
// INITIALIZATION
// ================================

document.addEventListener('DOMContentLoaded', () => {
    setupNavigation();
    loadDashboard();
    setupChat();
    loadForecast();
});

// ================================
// NAVIGATION
// ================================

function setupNavigation() {
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const target = link.getAttribute('href').substring(1);
            navigateToSection(target);
        });
    });
}

function navigateToSection(sectionId) {
    // Hide all sections
    document.querySelectorAll('.section').forEach(section => {
        section.classList.remove('active');
    });

    // Show target section
    const targetSection = document.getElementById(sectionId);
    if (targetSection) {
        targetSection.classList.add('active');
    }

    // Update nav links
    document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === `#${sectionId}`) {
            link.classList.add('active');
        }
    });

    // Redraw charts if needed
    if (sectionId === 'forecast' && forecastChart) {
        forecastChart.resize();
    }
}

// ================================
// DASHBOARD
// ================================

async function loadDashboard() {
    try {
        const response = await fetch('/api/dashboard');
        const data = await response.json();

        // Update total expense
        document.getElementById('totalExpense').textContent = 
            `₹${data.total_expense.toLocaleString('en-IN', { maximumFractionDigits: 2 })}`;

        // Load charts
        loadDepartmentChart(data.by_department);
        loadCategoryChart(data.by_category);

        // Load recent transactions
        loadRecentTransactions(data.recent_transactions);
    } catch (error) {
        console.error('Error loading dashboard:', error);
        showError('Failed to load dashboard data');
    }
}

function loadDepartmentChart(data) {
    const ctx = document.getElementById('departmentChart').getContext('2d');
    
    if (departmentChart) {
        departmentChart.destroy();
    }

    departmentChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: Object.keys(data),
            datasets: [{
                data: Object.values(data),
                backgroundColor: [
                    '#667eea',
                    '#764ba2',
                    '#f093fb',
                    '#4facfe',
                    '#00f2fe',
                    '#43e97b',
                    '#fa709a'
                ],
                borderColor: 'white',
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 15,
                        font: { size: 12, weight: '500' }
                    }
                },
                tooltip: {
                    callbacks: {
                        label: (context) => {
                            const total = context.dataset.data.reduce((a, b) => a + b, 0);
                            const percentage = ((context.parsed / total) * 100).toFixed(1);
                            return `₹${context.parsed.toLocaleString('en-IN')} (${percentage}%)`;
                        }
                    }
                }
            }
        }
    });
}

function loadCategoryChart(data) {
    const ctx = document.getElementById('categoryChart').getContext('2d');
    
    if (categoryChart) {
        categoryChart.destroy();
    }

    categoryChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: Object.keys(data),
            datasets: [{
                label: 'Expenses (₹)',
                data: Object.values(data),
                backgroundColor: '#667eea',
                borderRadius: 8,
                borderSkipped: false
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            indexAxis: 'y',
            plugins: {
                legend: {
                    display: true,
                    labels: {
                        font: { size: 12, weight: '500' }
                    }
                },
                tooltip: {
                    callbacks: {
                        label: (context) => {
                            return `₹${context.parsed.x.toLocaleString('en-IN')}`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    ticks: {
                        callback: (value) => `₹${value.toLocaleString('en-IN')}`
                    }
                }
            }
        }
    });
}

function loadRecentTransactions(transactions) {
    const tbody = document.getElementById('recentTransactions');
    tbody.innerHTML = '';

    if (transactions.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="loading">No transactions found</td></tr>';
        return;
    }

    transactions.forEach(tx => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${tx.date}</td>
            <td><span class="badge">${tx.department}</span></td>
            <td>${tx.category}</td>
            <td>${tx.vendor}</td>
            <td class="amount">₹${tx.amount.toLocaleString('en-IN', { maximumFractionDigits: 2 })}</td>
        `;
        tbody.appendChild(row);
    });
}

// ================================
// CHAT
// ================================

function setupChat() {
    const messageInput = document.getElementById('messageInput');
    const sendBtn = document.getElementById('sendBtn');

    sendBtn.addEventListener('click', sendMessage);
    messageInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendMessage();
    });
}

async function sendMessage() {
    const messageInput = document.getElementById('messageInput');
    const message = messageInput.value.trim();

    if (!message) return;

    // Add user message to chat
    addMessageToChat(message, 'user');
    messageInput.value = '';

    // Send to backend
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message })
        });

        const data = await response.json();

        if (response.ok) {
            addMessageToChat(data.response, 'bot');
        } else {
            addMessageToChat('❌ Error: ' + (data.error || 'Unknown error'), 'bot');
        }
    } catch (error) {
        console.error('Chat error:', error);
        addMessageToChat('❌ Failed to get response. Please try again.', 'bot');
    }
}

function addMessageToChat(content, sender) {
    const chatMessages = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}`;

    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.textContent = content;

    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);

    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// ================================
// FORECAST
// ================================

async function loadForecast() {
    try {
        const response = await fetch('/api/forecast');
        const forecast = await response.json();

        if (response.ok) {
            loadForecastChart(forecast);
            loadForecastTable(forecast);
        } else {
            console.error('Forecast error:', forecast.error);
        }
    } catch (error) {
        console.error('Error loading forecast:', error);
    }
}

function loadForecastChart(forecast) {
    const ctx = document.getElementById('forecastChart').getContext('2d');
    
    if (forecastChart) {
        forecastChart.destroy();
    }

    const labels = Object.keys(forecast).map(key => key.replace('Month +', 'M+'));
    const data = Object.values(forecast);

    forecastChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Projected Expenses (₹)',
                data: data,
                borderColor: '#667eea',
                backgroundColor: 'rgba(102, 126, 234, 0.1)',
                borderWidth: 3,
                fill: true,
                tension: 0.4,
                pointRadius: 6,
                pointBackgroundColor: '#667eea',
                pointBorderColor: 'white',
                pointBorderWidth: 2,
                pointHoverRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: true,
                    labels: {
                        font: { size: 12, weight: '500' }
                    }
                },
                tooltip: {
                    callbacks: {
                        label: (context) => {
                            return `₹${context.parsed.y.toLocaleString('en-IN')}`;
                        }
                    },
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    padding: 12,
                    titleFont: { size: 13 },
                    bodyFont: { size: 12 }
                }
            },
            scales: {
                y: {
                    ticks: {
                        callback: (value) => `₹${value.toLocaleString('en-IN')}`
                    }
                }
            }
        }
    });
}

function loadForecastTable(forecast) {
    const tbody = document.getElementById('forecastTable');
    tbody.innerHTML = '';

    Object.entries(forecast).forEach(([period, amount]) => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${period}</td>
            <td>₹${amount.toLocaleString('en-IN')}</td>
        `;
        tbody.appendChild(row);
    });
}

// ================================
// ERROR HANDLING
// ================================

function showError(message) {
    console.error(message);
    alert('⚠️ ' + message);
}

// ================================
// UTILITIES
// ================================

function formatCurrency(value) {
    return `₹${value.toLocaleString('en-IN', { maximumFractionDigits: 2 })}`;
}

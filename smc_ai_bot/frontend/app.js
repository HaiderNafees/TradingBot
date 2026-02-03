// SMC AI Trading Assistant - Frontend JavaScript
// Handles real-time data fetching and UI updates

// Configuration
const API_BASE_URL = 'http://localhost:5000';
const UPDATE_INTERVAL = 5000; // 5 seconds

// Global variables
let isConnected = false;
let uptime = 0;
let updateCount = 0;

// DOM Elements
const elements = {
    statusDot: document.getElementById('statusDot'),
    statusText: document.getElementById('statusText'),
    symbol: document.getElementById('symbol'),
    timeframe: document.getElementById('timeframe'),
    price: document.getElementById('price'),
    session: document.getElementById('session'),
    bias: document.getElementById('bias'),
    score: document.getElementById('score'),
    scoreFill: document.getElementById('scoreFill'),
    signal: document.getElementById('signal'),
    lastUpdate: document.getElementById('lastUpdate'),
    lastUpdateTime: document.getElementById('lastUpdateTime'),
    serverStatus: document.getElementById('serverStatus'),
    uptime: document.getElementById('uptime')
};

/**
 * Initialize the dashboard
 */
function init() {
    console.log('🚀 Initializing SMC AI Dashboard...');
    
    // Start uptime counter
    startUptimeCounter();
    
    // Initial data fetch
    fetchLatestTrade();
    
    // Set up periodic updates
    setInterval(fetchLatestTrade, UPDATE_INTERVAL);
    
    console.log('✅ Dashboard initialized successfully');
}

/**
 * Start the uptime counter
 */
function startUptimeCounter() {
    setInterval(() => {
        uptime++;
        elements.uptime.textContent = formatUptime(uptime);
    }, 1000);
}

/**
 * Format uptime in seconds to readable format
 */
function formatUptime(seconds) {
    if (seconds < 60) return `${seconds}s`;
    if (seconds < 3600) return `${Math.floor(seconds / 60)}m ${seconds % 60}s`;
    return `${Math.floor(seconds / 3600)}h ${Math.floor((seconds % 3600) / 60)}m`;
}

/**
 * Fetch the latest trade data from the API
 */
async function fetchLatestTrade() {
    try {
        updateCount++;
        console.log(`📊 Fetching latest trade (Update #${updateCount})...`);
        
        const response = await fetch(`${API_BASE_URL}/latest`);
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        
        const data = await response.json();
        
        // Check if server returned "No trades yet"
        if (data.status === 'No trades yet') {
            updateNoTradesDisplay();
            return;
        }
        
        // Update UI with trade data
        updateTradeDisplay(data);
        updateConnectionStatus(true);
        
        console.log('✅ Trade data updated successfully');
        
    } catch (error) {
        console.error('❌ Error fetching trade data:', error);
        updateConnectionStatus(false);
        showErrorMessage('Failed to connect to server');
    }
}

/**
 * Update UI with trade data
 */
function updateTradeDisplay(data) {
    // Update basic info
    elements.symbol.textContent = data.symbol || '--';
    elements.timeframe.textContent = data.timeframe || '--';
    elements.price.textContent = data.price ? data.price.toFixed(5) : '--';
    elements.session.textContent = data.session || '--';
    
    // Update bias with styling
    const bias = data.bias || 'NEUTRAL';
    elements.bias.textContent = bias;
    elements.bias.className = `bias-value ${bias}`;
    
    // Update score and progress bar
    const score = data.score || 0;
    elements.score.textContent = `${score}/9`;
    elements.scoreFill.style.width = `${(score / 9) * 100}%`;
    
    // Update signal with styling
    const signal = data.signal || 'NO TRADE';
    elements.signal.textContent = signal;
    
    // Set signal class for styling
    elements.signal.className = 'signal';
    if (signal.includes('HIGH')) {
        elements.signal.classList.add('HIGH');
    } else if (signal.includes('WAIT')) {
        elements.signal.classList.add('WAIT');
    } else {
        elements.signal.classList.add('NO');
    }
    
    // Update timestamps
    const now = new Date();
    elements.lastUpdate.textContent = 'Just now';
    elements.lastUpdateTime.textContent = now.toLocaleTimeString();
    
    // Update server status
    elements.serverStatus.textContent = 'Online';
    elements.serverStatus.style.color = '#3fb950';
}

/**
 * Update display when no trades are available
 */
function updateNoTradesDisplay() {
    elements.symbol.textContent = '--';
    elements.timeframe.textContent = '--';
    elements.price.textContent = '--';
    elements.session.textContent = '--';
    elements.bias.textContent = 'NEUTRAL';
    elements.bias.className = 'bias-value NEUTRAL';
    elements.score.textContent = '0/9';
    elements.scoreFill.style.width = '0%';
    elements.signal.textContent = 'NO TRADE';
    elements.signal.className = 'signal NO';
    elements.lastUpdate.textContent = 'No trades yet';
    elements.lastUpdateTime.textContent = 'Never';
    
    updateConnectionStatus(true);
    elements.serverStatus.textContent = 'Ready';
    elements.serverStatus.style.color = '#3fb950';
}

/**
 * Update connection status indicator
 */
function updateConnectionStatus(connected) {
    isConnected = connected;
    
    if (connected) {
        elements.statusDot.classList.add('connected');
        elements.statusDot.classList.remove('connecting');
        elements.statusText.textContent = 'Connected';
    } else {
        elements.statusDot.classList.remove('connected');
        elements.statusDot.classList.add('connecting');
        elements.statusText.textContent = 'Server not connected';
        elements.serverStatus.textContent = 'Offline';
        elements.serverStatus.style.color = '#f85149';
    }
}

/**
 * Show error message in the display
 */
function showErrorMessage(message) {
    elements.symbol.textContent = 'Error';
    elements.signal.textContent = 'CONNECTION ERROR';
    elements.signal.className = 'signal NO';
    elements.lastUpdate.textContent = message;
    elements.lastUpdateTime.textContent = new Date().toLocaleTimeString();
}

/**
 * Handle keyboard shortcuts
 */
document.addEventListener('keydown', (event) => {
    // Press 'R' to refresh data immediately
    if (event.key === 'r' || event.key === 'R') {
        console.log('🔄 Manual refresh triggered');
        fetchLatestTrade();
    }
    
    // Press 'C' to clear connection status
    if (event.key === 'c' || event.key === 'C') {
        console.log('🔧 Clearing connection status');
        updateConnectionStatus(false);
    }
});

/**
 * Add click handler to status for manual refresh
 */
elements.statusDot.addEventListener('click', () => {
    console.log('🔄 Manual refresh via status click');
    fetchLatestTrade();
});

/**
 * Handle page visibility changes
 */
document.addEventListener('visibilitychange', () => {
    if (!document.hidden) {
        console.log('👁️ Page became visible, refreshing data...');
        fetchLatestTrade();
    }
});

/**
 * Handle network connection changes
 */
window.addEventListener('online', () => {
    console.log('🌐 Network connection restored');
    fetchLatestTrade();
});

window.addEventListener('offline', () => {
    console.log('📵 Network connection lost');
    updateConnectionStatus(false);
});

// Initialize dashboard when DOM is loaded
document.addEventListener('DOMContentLoaded', init);

// Error handling for unhandled promise rejections
window.addEventListener('unhandledrejection', (event) => {
    console.error('❌ Unhandled promise rejection:', event.reason);
});

// Log initialization
console.log('📱 SMC AI Trading Assistant Dashboard loaded');

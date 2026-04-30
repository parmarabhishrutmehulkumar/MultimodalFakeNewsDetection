document.addEventListener('DOMContentLoaded', () => {
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    // Check backend status
    checkBackendStatus();
    setInterval(checkBackendStatus, 10000);

    // Tab switching logic
    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const tabId = btn.getAttribute('data-tab');
            
            tabBtns.forEach(b => b.classList.remove('active'));
            tabContents.forEach(c => c.classList.remove('active'));
            
            btn.classList.add('active');
            document.getElementById(tabId).classList.add('active');
        });
    });
});

// Toast notification system
function showToast(message, type = 'info') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast show ${type}`;
    setTimeout(() => { toast.className = 'toast'; }, 3000);
}

const API_BASE_URL = 'http://localhost:8000/api';

async function checkBackendStatus() {
    const dot = document.querySelector('.status-dot');
    const text = document.querySelector('.db-status').childNodes[2];
    try {
        const response = await fetch('http://localhost:8000/');
        if (response.ok) {
            dot.style.background = '#22c55e';
            dot.style.boxShadow = '0 0 10px #22c55e';
            if (text) text.textContent = ' System Online';
        } else {
            throw new Error();
        }
    } catch (e) {
        dot.style.background = '#ef4444';
        dot.style.boxShadow = '0 0 10px #ef4444';
        if (text) text.textContent = ' System Offline';
    }
}

async function submitFeedback(module, inputData, prediction, feedback) {
    try {
        const response = await fetch(`${API_BASE_URL}/feedback`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                module_type: module,
                input_data: inputData,
                prediction: prediction,
                user_feedback: feedback
            })
        });
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Feedback error:', error);
    }
}

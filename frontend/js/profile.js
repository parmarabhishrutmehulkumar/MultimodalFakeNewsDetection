document.getElementById('check-profile-btn').addEventListener('click', async () => {
    const btn = document.getElementById('check-profile-btn');
    const data = {
        username: document.getElementById('prof-username').value,
        followers: parseInt(document.getElementById('prof-followers').value),
        following: parseInt(document.getElementById('prof-following').value),
        posts: parseInt(document.getElementById('prof-posts').value),
        account_age_days: parseInt(document.getElementById('prof-age').value)
    };

    if (!data.username) {
        alert('Please enter a username');
        return;
    }

    btn.disabled = true;
    btn.textContent = 'Auditing...';

    try {
        const response = await fetch('http://localhost:8000/api/profile/check', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        displayProfileResult(result, data.username);
    } catch (error) {
        console.error('Error:', error);
    } finally {
        btn.disabled = false;
        btn.textContent = 'Analyze Profile Risk';
    }
});

function displayProfileResult(data, username) {
    const resultDiv = document.getElementById('profile-result');
    resultDiv.classList.remove('hidden');
    
    const isSuspicious = data.prediction === 'Suspicious';
    const badgeClass = isSuspicious ? 'badge-fake' : 'badge-real';
    
    resultDiv.innerHTML = `
        <div class="result-header">
            <div>
                <h3>Audit for ${username}</h3>
                <span class="prediction-badge ${badgeClass}">${data.prediction}</span>
            </div>
            <div class="confidence-ring" style="border-color: ${isSuspicious ? '#ef4444' : '#22c55e'}">
                ${data.risk_score}%
                <small style="display:block; font-size: 0.6rem;">RISK</small>
            </div>
        </div>
        <div class="explanation-section">
            <h4>Risk Factors</h4>
            <ul>
                ${data.explanation.map(item => `<li style="font-size: 0.9rem; margin-bottom: 5px;">${item}</li>`).join('')}
            </ul>
        </div>
    `;
}

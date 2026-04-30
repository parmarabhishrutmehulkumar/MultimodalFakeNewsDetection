document.getElementById('check-news-btn').addEventListener('click', async () => {
    const text = document.getElementById('news-text').value;
    const resultDiv = document.getElementById('news-result');
    const btn = document.getElementById('check-news-btn');

    if (text.length < 50) {
        alert('Please enter a longer text for better analysis.');
        return;
    }

    btn.disabled = true;
    btn.textContent = 'Analyzing...';

    try {
        const response = await fetch('http://localhost:8000/api/news/check', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text })
        });
        
        const data = await response.json();
        
        displayNewsResult(data, text);
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to connect to backend.');
    } finally {
        btn.disabled = false;
        btn.textContent = 'Verify Authenticity';
    }
});

function displayNewsResult(data, originalText) {
    const resultDiv = document.getElementById('news-result');
    resultDiv.classList.remove('hidden');
    
    const isReal = data.prediction === 'Real';
    const badgeClass = isReal ? 'badge-real' : 'badge-fake';
    
    resultDiv.innerHTML = `
        <div class="result-header">
            <div>
                <h3>Analysis Result</h3>
                <span class="prediction-badge ${badgeClass}">${data.prediction}</span>
            </div>
            <div class="confidence-ring" style="border-color: ${isReal ? '#22c55e' : '#ef4444'}">
                ${Math.round(data.confidence * 100)}%
            </div>
        </div>
        <div class="explanation-section">
            <h4>Key Indicators</h4>
            <div class="explanation-chips">
                ${data.explanation.map(word => `<span class="chip">${word}</span>`).join('')}
            </div>
            <p style="margin-top: 15px; font-size: 0.9rem; color: #94a3b8;">
                The model identified the above terms as significant contributors to the <strong>${data.prediction}</strong> classification.
            </p>
        </div>
        <div class="feedback-actions">
            <button onclick="handleFeedback('news', '${originalText.substring(0, 50)}', '${data.prediction}', 'Correct')" class="feedback-btn">👍 Correct</button>
            <button onclick="handleFeedback('news', '${originalText.substring(0, 50)}', '${data.prediction}', 'Incorrect')" class="feedback-btn">👎 Incorrect</button>
        </div>
    `;
}

async function handleFeedback(module, input, prediction, userFeedback) {
    await submitFeedback(module, input, prediction, userFeedback);
    alert('Thank you for your feedback!');
}

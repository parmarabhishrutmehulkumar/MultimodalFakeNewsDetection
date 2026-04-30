const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('image-upload');
const preview = document.getElementById('image-preview');
const previewImg = preview.querySelector('img');

dropZone.addEventListener('click', () => fileInput.click());

fileInput.addEventListener('change', handleFile);

function handleFile(e) {
    const file = e.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = (e) => {
            previewImg.src = e.target.result;
            preview.classList.remove('hidden');
            dropZone.classList.add('hidden');
        };
        reader.readAsDataURL(file);
    }
}

document.getElementById('check-image-btn').addEventListener('click', async () => {
    const btn = document.getElementById('check-image-btn');
    const file = fileInput.files[0];
    
    if (!file) return;

    btn.disabled = true;
    btn.textContent = 'Analyzing Pixels...';

    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch('http://localhost:8000/api/image/check', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        displayImageResult(data);
    } catch (error) {
        console.error('Error:', error);
    } finally {
        btn.disabled = false;
        btn.textContent = 'Run Forensic Analysis';
    }
});

function displayImageResult(data) {
    const resultDiv = document.getElementById('image-result');
    resultDiv.classList.remove('hidden');
    
    const isTampered = data.prediction === 'Tampered';
    const badgeClass = isTampered ? 'badge-fake' : 'badge-real';
    
    resultDiv.innerHTML = `
        <div class="result-header">
            <div>
                <h3>Forensic Report</h3>
                <span class="prediction-badge ${badgeClass}">${data.prediction}</span>
            </div>
            <div class="confidence-ring" style="border-color: ${isTampered ? '#ef4444' : '#22c55e'}">
                ${Math.round(data.confidence * 100)}%
            </div>
        </div>
        <div class="explanation-section">
            <p><strong>ELA Score:</strong> ${data.ela_score || 'N/A'}</p>
            <p style="font-size: 0.85rem; color: #94a3b8; margin-top: 10px;">
                ${isTampered 
                    ? 'Error Level Analysis detected inconsistent compression patterns suggestive of manipulation.' 
                    : 'Image compression levels appear uniform across the canvas.'}
            </p>
        </div>
    `;
}

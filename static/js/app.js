// DOM Elements
const fileInput = document.getElementById('fileInput');
const uploadBox = document.getElementById('uploadBox');
const previewSection = document.getElementById('previewSection');
const previewImage = document.getElementById('previewImage');
const predictBtn = document.getElementById('predictBtn');
const clearBtn = document.getElementById('clearBtn');
const resultsSection = document.getElementById('resultsSection');
const loadingOverlay = document.getElementById('loadingOverlay');
const predictedClass = document.getElementById('predictedClass');
const confidenceScore = document.getElementById('confidenceScore');
const allPredictions = document.getElementById('allPredictions');

let selectedFile = null;

// Event Listeners
fileInput.addEventListener('change', handleFileSelect);
uploadBox.addEventListener('dragover', handleDragOver);
uploadBox.addEventListener('dragleave', handleDragLeave);
uploadBox.addEventListener('drop', handleDrop);
predictBtn.addEventListener('click', handlePredict);
clearBtn.addEventListener('click', handleClear);

// File Selection
function handleFileSelect(e) {
    const file = e.target.files[0];
    if (file && file.type.startsWith('image/')) {
        selectedFile = file;
        displayPreview(file);
    }
}

// Drag and Drop
function handleDragOver(e) {
    e.preventDefault();
    uploadBox.style.borderColor = '#6366f1';
    uploadBox.style.background = 'rgba(99, 102, 241, 0.2)';
}

function handleDragLeave(e) {
    e.preventDefault();
    uploadBox.style.borderColor = '#334155';
    uploadBox.style.background = 'rgba(99, 102, 241, 0.05)';
}

function handleDrop(e) {
    e.preventDefault();
    handleDragLeave(e);
    
    const file = e.dataTransfer.files[0];
    if (file && file.type.startsWith('image/')) {
        selectedFile = file;
        displayPreview(file);
    } else {
        showError('Please select a valid image file');
    }
}

// Preview Display
function displayPreview(file) {
    const reader = new FileReader();
    reader.onload = (e) => {
        previewImage.src = e.target.result;
        previewSection.style.display = 'block';
        predictBtn.disabled = false;
        resultsSection.style.display = 'none';
    };
    reader.readAsDataURL(file);
}

// Prediction
async function handlePredict() {
    if (!selectedFile) {
        showError('Please select an image first');
        return;
    }
    
    showLoading(true);
    
    try {
        const formData = new FormData();
        formData.append('file', selectedFile);
        
        const response = await fetch('/predict', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResults(data);
        } else {
            showError(data.error || 'Prediction failed');
        }
    } catch (error) {
        console.error('Error:', error);
        showError('Failed to connect to server');
    } finally {
        showLoading(false);
    }
}

// Display Results
function displayResults(data) {
    // Main prediction
    predictedClass.textContent = data.predicted_class;
    confidenceScore.textContent = `Confidence: ${data.confidence}%`;
    
    // All predictions
    const predictionsList = document.createElement('div');
    predictionsList.className = 'prediction-list';
    
    data.predictions.forEach((pred, index) => {
        const item = document.createElement('div');
        item.className = 'prediction-item';
        
        const classDiv = document.createElement('div');
        classDiv.className = 'prediction-class';
        classDiv.textContent = `${index + 1}. ${pred.class}`;
        
        const percentageDiv = document.createElement('div');
        percentageDiv.className = 'prediction-percentage';
        percentageDiv.textContent = `${pred.confidence}%`;
        
        const progressBar = document.createElement('div');
        progressBar.className = 'progress-bar';
        const progressFill = document.createElement('div');
        progressFill.className = 'progress-fill';
        progressFill.style.width = `${pred.confidence}%`;
        progressBar.appendChild(progressFill);
        
        item.appendChild(classDiv);
        item.appendChild(percentageDiv);
        item.appendChild(progressBar);
        predictionsList.appendChild(item);
    });
    
    allPredictions.innerHTML = '';
    allPredictions.appendChild(predictionsList);
    
    resultsSection.style.display = 'block';
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Clear
function handleClear() {
    selectedFile = null;
    fileInput.value = '';
    previewSection.style.display = 'none';
    resultsSection.style.display = 'none';
    predictBtn.disabled = true;
}

// Loading Overlay
function showLoading(show) {
    if (show) {
        loadingOverlay.classList.add('active');
    } else {
        loadingOverlay.classList.remove('active');
    }
}

// Error Display
function showError(message) {
    alert(message); // In a production app, you'd want a nicer error display
}

// Initialize
console.log('CNN Image Classifier initialized');



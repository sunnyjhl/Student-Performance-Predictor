/* Student Performance Predictor - JavaScript */

// Configuration
const API_URL = 'http://localhost:5000/predict';

// DOM Elements
const predictionForm = document.getElementById('predictionForm');
const resultContainer = document.getElementById('resultContainer');
const errorContainer = document.getElementById('errorContainer');
const predictedScoreElement = document.getElementById('predictedScore');
const resultDetailsElement = document.getElementById('resultDetails');
const errorMessageElement = document.getElementById('errorMessage');

// Event Listeners
document.addEventListener('DOMContentLoaded', () => {
    predictionForm.addEventListener('submit', handleFormSubmit);
});

// Handle Form Submission
async function handleFormSubmit(event) {
    event.preventDefault();
    
    // Hide previous results
    hideResults();
    hideError();
    
    // Get form data
    const formData = getFormData();
    
    // Validate form data
    if (!validateFormData(formData)) {
        showError('Please fill in all fields with valid values.');
        return;
    }
    
    // Disable submit button during prediction
    const submitButton = predictionForm.querySelector('.btn-submit');
    submitButton.disabled = true;
    submitButton.textContent = 'Predicting...';
    
    try {
        // Send prediction request
        const prediction = await makePrediction(formData);
        
        // Display results
        displayResult(prediction, formData);
        
    } catch (error) {
        console.error('Prediction error:', error);
        showError(error.message || 'Failed to get prediction. Please try again.');
    } finally {
        // Re-enable submit button
        submitButton.disabled = false;
        submitButton.textContent = 'Predict Performance';
    }
}

// Get Form Data
function getFormData() {
    return {
        study_hours: parseFloat(document.getElementById('studyHours').value),
        previous_score: parseFloat(document.getElementById('previousScore').value),
        attendance: parseFloat(document.getElementById('attendance').value),
        sleep_hours: parseFloat(document.getElementById('sleepHours').value),
        extracurricular: parseFloat(document.getElementById('extracurricular').value),
        homework_hours: parseFloat(document.getElementById('homeworkHours').value)
    };
}

// Validate Form Data
function validateFormData(data) {
    const validations = [
        { field: 'study_hours', min: 0, max: 24 },
        { field: 'previous_score', min: 0, max: 100 },
        { field: 'attendance', min: 0, max: 100 },
        { field: 'sleep_hours', min: 0, max: 24 },
        { field: 'extracurricular', min: 0, max: 40 },
        { field: 'homework_hours', min: 0, max: 50 }
    ];
    
    for (const validation of validations) {
        const value = data[validation.field];
        if (isNaN(value) || value < validation.min || value > validation.max) {
            return false;
        }
    }
    
    return true;
}

// Make Prediction Request
async function makePrediction(data) {
    const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    });
    
    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || `HTTP error! status: ${response.status}`);
    }
    
    return await response.json();
}

// Display Result
function displayResult(prediction, inputData) {
    // Display predicted score
    const score = prediction.predicted_score;
    predictedScoreElement.textContent = `${score.toFixed(1)}%`;
    
    // Generate performance feedback
    let feedback = '';
    if (score >= 90) {
        feedback = '🌟 Excellent performance! Keep up the great work!';
    } else if (score >= 80) {
        feedback = '👍 Great job! You\'re performing very well.';
    } else if (score >= 70) {
        feedback = '💪 Good effort! Keep studying consistently.';
    } else if (score >= 60) {
        feedback = '📚 Fair performance. Consider improving study habits.';
    } else {
        feedback = '⚠️ Needs improvement. Try to increase study hours and attendance.';
    }
    
    resultDetailsElement.innerHTML = `
        <p><strong>${feedback}</strong></p>
        <p style="margin-top: 10px; font-size: 0.9rem; color: #666;">
            Based on your inputs: ${inputData.study_hours} study hours/day, 
            ${inputData.previous_score}% previous score, 
            ${inputData.attendance}% attendance rate
        </p>
    `;
    
    resultContainer.style.display = 'block';
}

// Show Error Message
function showError(message) {
    errorMessageElement.textContent = message;
    errorContainer.style.display = 'block';
}

// Hide Results
function hideResults() {
    resultContainer.style.display = 'none';
}

// Hide Error
function hideError() {
    errorContainer.style.display = 'none';
}

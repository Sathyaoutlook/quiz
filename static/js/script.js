// =====================================
// Quiz System JavaScript
// =====================================

// Initialize tooltips and popovers
document.addEventListener('DOMContentLoaded', function() {
    // Bootstrap tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Auto-close alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Smooth scroll on anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href !== '#') {
                e.preventDefault();
                const target = document.querySelector(href);
                if (target) {
                    target.scrollIntoView({ behavior: 'smooth' });
                }
            }
        });
    });
});

// Quiz Timer
class QuizTimer {
    constructor(durationMinutes, onTimeUp = null) {
        this.durationMinutes = durationMinutes;
        this.totalSeconds = durationMinutes * 60;
        this.remainingSeconds = this.totalSeconds;
        this.onTimeUp = onTimeUp;
        this.timerInterval = null;
    }

    start() {
        this.timerInterval = setInterval(() => this.tick(), 1000);
    }

    stop() {
        if (this.timerInterval) {
            clearInterval(this.timerInterval);
        }
    }

    tick() {
        if (this.remainingSeconds <= 0) {
            this.stop();
            if (this.onTimeUp) {
                this.onTimeUp();
            }
            return;
        }

        this.remainingSeconds--;
        this.updateDisplay();
    }

    updateDisplay() {
        const timerElement = document.getElementById('timer');
        const timeDisplay = document.getElementById('time');

        if (!timerElement || !timeDisplay) return;

        const minutes = Math.floor(this.remainingSeconds / 60);
        const seconds = this.remainingSeconds % 60;
        timeDisplay.textContent = String(minutes).padStart(2, '0') + ':' + String(seconds).padStart(2, '0');

        // Update timer styling based on remaining time
        timerElement.classList.remove('warning', 'danger');

        if (this.remainingSeconds <= 60) {
            timerElement.classList.add('danger');
        } else if (this.remainingSeconds <= 300) {
            timerElement.classList.add('warning');
        }
    }

    getRemainingSeconds() {
        return this.remainingSeconds;
    }

    getFormattedTime() {
        const minutes = Math.floor(this.remainingSeconds / 60);
        const seconds = this.remainingSeconds % 60;
        return String(minutes).padStart(2, '0') + ':' + String(seconds).padStart(2, '0');
    }
}

// Choice Selection Handler
function initializeChoiceSelection() {
    const choiceInputs = document.querySelectorAll('.choice-input');
    choiceInputs.forEach(input => {
        input.addEventListener('change', function() {
            // Remove selection from other inputs in the same question
            const questionId = this.name;
            const questionInputs = document.querySelectorAll(`input[name="${questionId}"]`);
            questionInputs.forEach(inp => {
                if (inp !== this) {
                    inp.checked = false;
                }
            });
        });
    });
}

// Form Validation
function initializeFormValidation() {
    const forms = document.querySelectorAll('.needs-validation');
    Array.from(forms).forEach(form => {
        form.addEventListener('submit', event => {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });
}

// Quiz Submit with Confirmation
function initializeQuizSubmit() {
    const quizForm = document.getElementById('quizForm');
    if (quizForm) {
        quizForm.addEventListener('submit', function(e) {
            const confirmSubmit = confirm('Are you sure you want to submit? You cannot change your answers after submission.');
            if (!confirmSubmit) {
                e.preventDefault();
                return false;
            }
        });
    }
}

// Prevent accidental page close during quiz
window.addEventListener('beforeunload', function(e) {
    const quizForm = document.getElementById('quizForm');
    if (quizForm && !quizForm.classList.contains('submitted')) {
        e.preventDefault();
        e.returnValue = '';
        return '';
    }
});

// Initialize features on page load
document.addEventListener('DOMContentLoaded', function() {
    initializeChoiceSelection();
    initializeFormValidation();
    initializeQuizSubmit();
});

// Utility function to show toast notifications
function showToast(message, type = 'info') {
    const toastHTML = `
        <div class="alert alert-${type} alert-dismissible fade show" role="alert" style="position: fixed; top: 20px; right: 20px; z-index: 9999;">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        </div>
    `;
    
    const container = document.body;
    container.insertAdjacentHTML('beforeend', toastHTML);
}

// Export QuizTimer for use in templates
window.QuizTimer = QuizTimer;

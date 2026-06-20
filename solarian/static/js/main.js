// SOLARIAN Solar Website - Main JavaScript

// Document Ready
document.addEventListener('DOMContentLoaded', function() {
    console.log('SOLARIAN Website Loaded');
    
    // Initialize tooltips if using Bootstrap
    if (typeof bootstrap !== 'undefined') {
        document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => {
            new bootstrap.Tooltip(el);
        });
    }
    
    // Smooth scrolling for anchor links
    setupSmoothScroll();
    
    // Initialize animations
    animateOnScroll();
    
    // Add loading states to forms
    setupFormStates();
});

// Smooth Scroll
function setupSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// Animate elements on scroll
function animateOnScroll() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in-up');
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.1
    });
    
    document.querySelectorAll('.card, .stat-box').forEach(el => {
        observer.observe(el);
    });
}

// Form State Management
function setupFormStates() {
    document.querySelectorAll('form').forEach(form => {
        form.addEventListener('submit', function(e) {
            const submitBtn = this.querySelector('[type="submit"]');
            if (submitBtn && !submitBtn.hasAttribute('data-no-loading')) {
                submitBtn.disabled = true;
                const originalText = submitBtn.innerHTML;
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
                
                // Re-enable after 3 seconds as fallback
                setTimeout(() => {
                    submitBtn.disabled = false;
                    submitBtn.innerHTML = originalText;
                }, 3000);
            }
        });
    });
}

// Navbar effect on scroll
window.addEventListener('scroll', function() {
    const navbar = document.querySelector('.navbar');
    if (navbar && window.scrollY > 50) {
        navbar.classList.add('shadow');
    } else if (navbar) {
        navbar.classList.remove('shadow');
    }
});

// Counter animation for statistics
function animateCounter(element, target, duration = 2000) {
    let current = 0;
    const increment = target / (duration / 16);
    
    const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
            element.textContent = target;
            clearInterval(timer);
        } else {
            element.textContent = Math.floor(current);
        }
    }, 16);
}

// Initialize counters when visible
function initializeCounters() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting && !entry.target.dataset.animated) {
                const value = parseInt(entry.target.textContent);
                animateCounter(entry.target, value);
                entry.target.dataset.animated = 'true';
                observer.unobserve(entry.target);
            }
        });
    });
    
    document.querySelectorAll('[data-counter]').forEach(el => {
        observer.observe(el);
    });
}

// Utility: Show notification
function showNotification(message, type = 'info', duration = 5000) {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.setAttribute('role', 'alert');
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.insertBefore(alertDiv, document.body.firstChild);
    
    setTimeout(() => {
        alertDiv.remove();
    }, duration);
}

// Utility: Format currency
function formatCurrency(value) {
    return new Intl.NumberFormat('en-IN', {
        style: 'currency',
        currency: 'INR'
    }).format(value);
}

// Utility: Validate email
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Utility: Validate phone number
function validatePhoneNumber(phone) {
    const re = /^[6-9]\d{9}$/;
    return re.test(phone);
}

// Loading overlay
function showLoadingOverlay(show = true) {
    let overlay = document.getElementById('loading-overlay');
    
    if (!overlay) {
        overlay = document.createElement('div');
        overlay.id = 'loading-overlay';
        overlay.className = 'position-fixed top-0 start-0 w-100 h-100 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center';
        overlay.style.zIndex = '9999';
        overlay.style.display = 'none';
        overlay.innerHTML = '<div class="spinner-border text-light" role="status"><span class="visually-hidden">Loading...</span></div>';
        document.body.appendChild(overlay);
    }
    
    overlay.style.display = show ? 'flex' : 'none';
}

// Export functions for global use
window.SOLARIAN = {
    showNotification,
    formatCurrency,
    validateEmail,
    validatePhoneNumber,
    showLoadingOverlay,
    animateCounter,
    initializeCounters
};

// Initialize counters on page load
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeCounters);
} else {
    initializeCounters();
}

// Log helpful info
console.log('%cSOLARIAN', 'color: #1e88e5; font-size: 20px; font-weight: bold;');
console.log('Solar Energy Solutions for a Better Future');
console.log('Contact: solariansales@gmail.com | WhatsApp: +91 99523 36884');

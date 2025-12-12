// CareerMatch AI - Enhanced Interactivity & Features
// ==================================================

document.addEventListener('DOMContentLoaded', function() {
    // Initialize all features
    animateStatNumbers();
    setupScrollToTop();
    addRippleEffect();
    lazyLoadJobCards();
    setupJobLinkCopy();
    animateSkillRecommendations();
    trackUserInteractions();
    consoleBranding();
});

// Animate stat numbers from 0 to target
function animateStatNumbers() {
    const stats = document.querySelectorAll('.stat-number');
    stats.forEach(stat => {
        const target = parseInt(stat.textContent);
        if (isNaN(target)) return;
        
        let current = 0;
        const increment = target / 50;
        stat.textContent = '0';
        
        const timer = setInterval(() => {
            current += increment;
            if (current >= target) {
                stat.textContent = target;
                clearInterval(timer);
            } else {
                stat.textContent = Math.floor(current);
            }
        }, 20);
    });
}

// Scroll to top button
function setupScrollToTop() {
    let scrollBtn = null;
    
    window.addEventListener('scroll', () => {
        const scrollPos = window.pageYOffset || document.documentElement.scrollTop;
        
        if (scrollPos > 300) {
            if (!scrollBtn) {
                scrollBtn = createScrollButton();
                document.body.appendChild(scrollBtn);
                setTimeout(() => scrollBtn.classList.add('show'), 10);
            }
        } else if (scrollBtn) {
            scrollBtn.classList.remove('show');
            setTimeout(() => {
                if (scrollBtn && scrollBtn.parentNode) {
                    scrollBtn.remove();
                    scrollBtn = null;
                }
            }, 300);
        }
    });
}

function createScrollButton() {
    const btn = document.createElement('button');
    btn.className = 'scroll-to-top';
    btn.innerHTML = '<i class="fas fa-arrow-up"></i>';
    btn.setAttribute('aria-label', 'Scroll to top');
    btn.onclick = () => window.scrollTo({ top: 0, behavior: 'smooth' });
    return btn;
}

// Material design ripple effect
function addRippleEffect() {
    document.querySelectorAll('.btn, .badge').forEach(button => {
        button.addEventListener('click', function(e) {
            const ripple = document.createElement('span');
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            const x = e.clientX - rect.left - size / 2;
            const y = e.clientY - rect.top - size / 2;
            
            ripple.className = 'ripple';
            ripple.style.cssText = `
                position: absolute;
                width: ${size}px;
                height: ${size}px;
                left: ${x}px;
                top: ${y}px;
                border-radius: 50%;
                background: rgba(255, 255, 255, 0.6);
                transform: scale(0);
                animation: ripple-animation 0.6s ease-out;
                pointer-events: none;
            `;
            
            this.style.position = 'relative';
            this.style.overflow = 'hidden';
            this.appendChild(ripple);
            setTimeout(() => ripple.remove(), 600);
        });
    });
}

// Lazy load job cards
function lazyLoadJobCards() {
    const cards = document.querySelectorAll('.job-card');
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, { rootMargin: '100px', threshold: 0.05 });
    
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = `all 0.3s ease ${index * 0.03}s`;
        observer.observe(card);
    });
}

// Copy job link to clipboard
function setupJobLinkCopy() {
    document.querySelectorAll('.job-card').forEach(card => {
        const viewBtn = card.querySelector('.btn-primary');
        if (!viewBtn) return;
        
        const copyBtn = document.createElement('button');
        copyBtn.className = 'btn btn-outline-secondary btn-sm ms-2';
        copyBtn.innerHTML = '<i class="fas fa-copy"></i>';
        copyBtn.title = 'Copy job link';
        
        copyBtn.addEventListener('click', (e) => {
            e.preventDefault();
            navigator.clipboard.writeText(viewBtn.getAttribute('href')).then(() => {
                const icon = copyBtn.querySelector('i');
                icon.className = 'fas fa-check';
                copyBtn.classList.add('btn-success');
                copyBtn.classList.remove('btn-outline-secondary');
                
                setTimeout(() => {
                    icon.className = 'fas fa-copy';
                    copyBtn.classList.remove('btn-success');
                    copyBtn.classList.add('btn-outline-secondary');
                }, 2000);
            });
        });
        
        viewBtn.parentElement.appendChild(copyBtn);
    });
}

// Animate skill recommendations
function animateSkillRecommendations() {
    document.querySelectorAll('.skill-recommendation').forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateX(-20px)';
        setTimeout(() => {
            card.style.transition = 'all 0.3s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateX(0)';
        }, 50 + (index * 30));
    });
}

// Track interactions
function trackUserInteractions() {
    document.querySelectorAll('.job-card .btn-primary').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const jobTitle = e.target.closest('.job-card').querySelector('h5').textContent;
            console.log('Job viewed:', jobTitle);
        });
    });
}

// Console branding
function consoleBranding() {
    console.log('%c🚀 CareerMatch AI', 'color: #00d4ff; font-size: 24px; font-weight: bold;');
    console.log('%c✨ AI-Powered Job Matching', 'color: #00ffaa; font-size: 16px;');
    console.log('%c💻 Flask + Python + scikit-learn', 'color: #fff; font-size: 12px;');
}

// Toggle skills view (called from HTML)
window.toggleAllSkills = function() {
    const preview = document.getElementById('skillsPreview');
    const full = document.getElementById('skillsFull');
    const toggleText = document.getElementById('toggleText');
    
    if (full.style.display === 'none') {
        preview.style.display = 'none';
        full.style.display = 'block';
        toggleText.textContent = 'Show Less';
    } else {
        preview.style.display = 'block';
        full.style.display = 'none';
        toggleText.textContent = 'Show All';
    }
};

// File validation
function validateFileSize(input) {
    const file = input.files[0];
    const maxSize = 16 * 1024 * 1024;
    if (file && file.size > maxSize) {
        alert('File size exceeds 16MB');
        input.value = '';
        return false;
    }
    return true;
}

function validateFileType(input) {
    const file = input.files[0];
    const allowed = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'];
    if (file && !allowed.includes(file.type)) {
        alert('Please upload PDF or DOCX only');
        input.value = '';
        return false;
    }
    return true;
}

// Create circular progress indicator
function createCircularProgress(elementId, percentage) {
    const element = document.getElementById(elementId);
    if (!element) return;

    const color = getScoreColor(percentage);
    element.style.background = `conic-gradient(${color} ${percentage * 3.6}deg, #e9ecef 0deg)`;
}

// Smooth scroll to element
function scrollToElement(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
}

// Copy text to clipboard
function copyToClipboard(text, successMessage = 'Copied to clipboard!') {
    navigator.clipboard.writeText(text).then(() => {
        showToast(successMessage, 'success');
    }).catch(err => {
        console.error('Failed to copy:', err);
        showToast('Failed to copy', 'error');
    });
}

// Show toast notification
function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `toast-notification toast-${type}`;
    toast.textContent = message;
    toast.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        background: ${type === 'success' ? '#28a745' : type === 'error' ? '#dc3545' : '#007bff'};
        color: white;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        z-index: 10000;
        animation: slideInRight 0.3s ease;
    `;
    
    document.body.appendChild(toast);
    
    setTimeout(() => {
        toast.style.animation = 'slideOutRight 0.3s ease';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// Filter jobs by match score
function filterJobsByScore(minScore) {
    const jobCards = document.querySelectorAll('.job-card');
    jobCards.forEach(card => {
        const score = parseFloat(card.getAttribute('data-score'));
        if (score >= minScore) {
            card.style.display = 'block';
            card.style.animation = 'fadeInUp 0.5s ease';
        } else {
            card.style.display = 'none';
        }
    });
}

// Sort jobs
function sortJobs(criteria) {
    const container = document.querySelector('.jobs-container');
    if (!container) return;

    const jobs = Array.from(container.children);
    
    jobs.sort((a, b) => {
        if (criteria === 'score') {
            return parseFloat(b.getAttribute('data-score')) - parseFloat(a.getAttribute('data-score'));
        } else if (criteria === 'date') {
            return new Date(b.getAttribute('data-date')) - new Date(a.getAttribute('data-date'));
        }
        return 0;
    });
    
    jobs.forEach(job => container.appendChild(job));
}

// Calculate and display statistics
function calculateStatistics(jobs) {
    const scores = jobs.map(job => parseFloat(job.match_score));
    const avgScore = scores.reduce((a, b) => a + b, 0) / scores.length;
    const excellentMatches = scores.filter(s => s >= 80).length;
    const goodMatches = scores.filter(s => s >= 65 && s < 80).length;
    
    return {
        average: avgScore.toFixed(1),
        excellent: excellentMatches,
        good: goodMatches,
        total: jobs.length
    };
}

// Export to JSON
function exportToJSON(data) {
    const dataStr = JSON.stringify(data, null, 2);
    const blob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `job_matches_${new Date().toISOString().split('T')[0]}.json`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
}

// Add CSS animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

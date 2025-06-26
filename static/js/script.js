// Mobile Navigation Toggle
const mobileMenu = document.getElementById('mobile-menu');
const navMenu = document.getElementById('nav-menu');

mobileMenu.addEventListener('click', () => {
    mobileMenu.classList.toggle('active');
    navMenu.classList.toggle('active');
});

// Close mobile menu when clicking on a link
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', () => {
        mobileMenu.classList.remove('active');
        navMenu.classList.remove('active');
    });
});

// Theme Toggle Functionality
const themeToggle = document.getElementById('theme-toggle');
const body = document.body;

// Check for saved theme preference or default to light mode
const currentTheme = localStorage.getItem('theme') || 'light';
body.setAttribute('data-theme', currentTheme);

// Update theme toggle appearance based on current theme
function updateThemeToggle() {
    const isDark = body.getAttribute('data-theme') === 'dark';
    themeToggle.setAttribute('aria-label', isDark ? 'Switch to light mode' : 'Switch to dark mode');
}

updateThemeToggle();

themeToggle.addEventListener('click', () => {
    const currentTheme = body.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    // Add transition class for smooth theme change
    body.style.transition = 'all 0.3s ease';
    
    body.setAttribute('data-theme', newTheme);
    localStorage.setItem('theme', newTheme);
    updateThemeToggle();
    
    // Remove transition after animation completes
    setTimeout(() => {
        body.style.transition = '';
    }, 300);
});

// Navbar scroll effect
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});

// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            const headerOffset = 80;
            const elementPosition = target.offsetTop;
            const offsetPosition = elementPosition - headerOffset;

            window.scrollTo({
                top: offsetPosition,
                behavior: 'smooth'
            });
        }
    });
});

// Form validation and submission
const contactForm = document.getElementById('contact-form');
const submitBtn = contactForm.querySelector('button[type="submit"]');

// Add success message element
const successMessage = document.createElement('div');
successMessage.className = 'success-message';
successMessage.textContent = 'Thank you! Your enrollment request has been submitted successfully. We will contact you soon.';
contactForm.insertBefore(successMessage, contactForm.firstChild);

// Form validation functions
function validateName(name) {
    return name.trim().length >= 2 && /^[a-zA-Z\s]+$/.test(name.trim());
}

function validatePhone(phone) {
    return /^[\+]?[1-9][\d]{0,15}$/.test(phone.replace(/\s/g, ''));
}

function validateDate(date) {
    const selectedDate = new Date(date);
    const today = new Date();
    const minDate = new Date();
    minDate.setFullYear(today.getFullYear() - 6);
    const maxDate = new Date();
    maxDate.setFullYear(today.getFullYear() - 2);
    
    return selectedDate >= minDate && selectedDate <= maxDate;
}

function validateAddress(address) {
    return address.trim().length >= 10;
}

// Real-time validation
function addValidation(input, validationFn, errorMessage) {
    const errorElement = document.createElement('div');
    errorElement.className = 'error-message';
    errorElement.style.color = 'var(--primary-color)';
    errorElement.style.fontSize = '0.9rem';
    errorElement.style.marginTop = '5px';
    errorElement.style.display = 'none';
    input.parentNode.appendChild(errorElement);

    function validateInput() {
        const isValid = validationFn(input.value);
        if (!isValid && input.value) {
            errorElement.textContent = errorMessage;
            errorElement.style.display = 'block';
            input.style.borderColor = 'var(--primary-color)';
        } else {
            errorElement.style.display = 'none';
            input.style.borderColor = 'var(--border-color)';
        }
        return isValid || !input.value;
    }

    input.addEventListener('blur', validateInput);
    input.addEventListener('input', () => {
        if (errorElement.style.display === 'block') {
            validateInput();
        }
    });

    return validateInput;
}

// Add validation to form fields
const fatherNameInput = document.getElementById('father-name');
const motherNameInput = document.getElementById('mother-name');
const phoneInput = document.getElementById('phone');
const dobInput = document.getElementById('child-dob');
const addressInput = document.getElementById('address');

const validateFatherName = addValidation(fatherNameInput, validateName, 'Please enter a valid father\'s name (letters only, minimum 2 characters)');
const validateMotherName = addValidation(motherNameInput, validateName, 'Please enter a valid mother\'s name (letters only, minimum 2 characters)');
const validatePhoneNumber = addValidation(phoneInput, validatePhone, 'Please enter a valid phone number');
const validateBirthDate = addValidation(dobInput, validateDate, 'Please select a valid birth date (child must be between 2-6 years old)');
const validateAddressField = addValidation(addressInput, validateAddress, 'Please enter a complete address (minimum 10 characters)');

// Phone number formatting
phoneInput.addEventListener('input', function(e) {
    let value = e.target.value.replace(/\D/g, '');
    if (value.length > 0) {
        if (value.length <= 3) {
            value = `(${value}`;
        } else if (value.length <= 6) {
            value = `(${value.slice(0, 3)}) ${value.slice(3)}`;
        } else {
            value = `(${value.slice(0, 3)}) ${value.slice(3, 6)}-${value.slice(6, 10)}`;
        }
    }
    e.target.value = value;
});

// Form submission
contactForm.addEventListener('submit', function(e) {
    e.preventDefault();
    
    // Validate all fields
    const isValid = validateFatherName() && 
                   validateMotherName() && 
                   validatePhoneNumber() && 
                   validateBirthDate() && 
                   validateAddressField() &&
                   document.getElementById('child-gender').value !== '' &&
                   document.getElementById('child-age').value !== '';

    if (!isValid) {
        // Show error for empty required fields
        const requiredFields = contactForm.querySelectorAll('[required]');
        requiredFields.forEach(field => {
            if (!field.value) {
                field.style.borderColor = 'var(--primary-color)';
                field.focus();
            }
        });
        return;
    }

    // Show loading state
    submitBtn.classList.add('btn-loading');
    submitBtn.textContent = '';
    
    // Simulate form submission
    setTimeout(() => {
        // Hide loading state
        submitBtn.classList.remove('btn-loading');
        submitBtn.textContent = 'Submit Enrollment';
        
        // Show success message
        successMessage.classList.add('show');
        
        // Reset form
        contactForm.reset();
        
        // Hide success message after 5 seconds
        setTimeout(() => {
            successMessage.classList.remove('show');
        }, 5000);
        
        // Reset field styles
        const allInputs = contactForm.querySelectorAll('input, select, textarea');
        allInputs.forEach(input => {
            input.style.borderColor = 'var(--border-color)';
        });
        
        // Hide error messages
        const errorMessages = contactForm.querySelectorAll('.error-message');
        errorMessages.forEach(error => {
            error.style.display = 'none';
        });
        
    }, 2000);
});

// Intersection Observer for animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe elements for animation
document.addEventListener('DOMContentLoaded', () => {
    const animateElements = document.querySelectorAll('.about-card, .program-card, .contact-card');
    
    animateElements.forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(30px)';
        el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(el);
    });
});

// Parallax effect for hero section
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const heroImage = document.querySelector('.hero-img');
    const shapes = document.querySelectorAll('.shape');
    
    if (heroImage) {
        heroImage.style.transform = `translateY(${scrolled * 0.3}px)`;
    }
    
    shapes.forEach((shape, index) => {
        const speed = 0.5 + (index * 0.2);
        shape.style.transform = `translateY(${scrolled * speed}px)`;
    });
});

// Add hover effects to cards
document.querySelectorAll('.about-card, .program-card, .contact-card').forEach(card => {
    card.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-5px)';
    });
    
    card.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0)';
    });
});

// Age calculation based on birth date
const ageSelect = document.getElementById('child-age');
const dobInput2 = document.getElementById('child-dob');

dobInput2.addEventListener('change', function() {
    const birthDate = new Date(this.value);
    const today = new Date();
    const age = today.getFullYear() - birthDate.getFullYear();
    
    if (age >= 2 && age <= 5) {
        ageSelect.value = age.toString();
    }
});

// Prevent form submission on Enter key (except for textarea)
contactForm.addEventListener('keypress', function(e) {
    if (e.key === 'Enter' && e.target.tagName !== 'TEXTAREA') {
        e.preventDefault();
    }
});

// Auto-resize textarea
const textarea = document.getElementById('address');
textarea.addEventListener('input', function() {
    this.style.height = 'auto';
    this.style.height = this.scrollHeight + 'px';
});

// Scroll to top functionality
let scrollToTopBtn = document.createElement('button');
scrollToTopBtn.innerHTML = '<i class="fas fa-arrow-up"></i>';
scrollToTopBtn.className = 'scroll-to-top';
scrollToTopBtn.style.cssText = `
    position: fixed;
    bottom: 30px;
    right: 30px;
    width: 50px;
    height: 50px;
    background: var(--primary-color);
    color: white;
    border: none;
    border-radius: 50%;
    cursor: pointer;
    font-size: 1.2rem;
    box-shadow: var(--shadow);
    opacity: 0;
    visibility: hidden;
    transition: var(--transition);
    z-index: 1000;
`;

document.body.appendChild(scrollToTopBtn);

window.addEventListener('scroll', () => {
    if (window.pageYOffset > 300) {
        scrollToTopBtn.style.opacity = '1';
        scrollToTopBtn.style.visibility = 'visible';
    } else {
        scrollToTopBtn.style.opacity = '0';
        scrollToTopBtn.style.visibility = 'hidden';
    }
});

scrollToTopBtn.addEventListener('click', () => {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
});

// Add loading animation for images
document.querySelectorAll('img').forEach(img => {
    img.addEventListener('load', function() {
        this.style.opacity = '1';
    });
    
    img.style.opacity = '0';
    img.style.transition = 'opacity 0.3s ease';
});

// Theme-aware console message
function logWelcomeMessage() {
    const isDark = body.getAttribute('data-theme') === 'dark';
    const emoji = isDark ? '🌙' : '🌟';
    console.log(`Little Stars Kindergarten website loaded successfully! ${emoji}`);
}

logWelcomeMessage();

// Update console message when theme changes
const observer2 = new MutationObserver((mutations) => {
    mutations.forEach((mutation) => {
        if (mutation.type === 'attributes' && mutation.attributeName === 'data-theme') {
            logWelcomeMessage();
        }
    });
});

observer2.observe(body, { attributes: true });
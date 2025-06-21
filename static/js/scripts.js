// Mobile navigation toggle
document.addEventListener("DOMContentLoaded", () => {
  const navbarToggle = document.querySelector(".navbar-toggle");
  const navbar = document.querySelector(".navbar");
  
  if (navbarToggle) {
    navbarToggle.addEventListener("click", () => {
      navbar.classList.toggle("active");
    });
  }
  
  // Close mobile menu when clicking outside
  document.addEventListener("click", (e) => {
    if (navbar.classList.contains("active") && 
        !e.target.closest(".navbar")) {
      navbar.classList.remove("active");
    }
  });
});

// Intersection Observer for scroll animations
const observerOptions = {
  threshold: 0.1,
  rootMargin: "0px 0px -50px 0px",
};

const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add("animated");
    }
  });
}, observerOptions);

// Observe all elements with animate-on-scroll class
document.addEventListener("DOMContentLoaded", () => {
  const animatedElements = document.querySelectorAll(".animate-on-scroll");
  animatedElements.forEach((el) => observer.observe(el));
});

// Footer newsletter form submission
document.addEventListener("DOMContentLoaded", () => {
  const footerForm = document.querySelector(".footer-form");
  
  if (footerForm) {
    footerForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const emailInput = footerForm.querySelector("input[type='email']");
      
      if (emailInput.value) {
        // Here you would typically send this to your backend
        // For now, we'll just show a success message
        const originalButtonText = footerForm.querySelector("button").textContent;
        footerForm.querySelector("button").textContent = "Subscribed!";
        emailInput.value = "";
        
        // Reset button text after 2 seconds
        setTimeout(() => {
          footerForm.querySelector("button").textContent = originalButtonText;
        }, 2000);
      }
    });
  }
  
  // Add animation to footer sections
  const footerSections = document.querySelectorAll(".footer-section");
  footerSections.forEach((section) => {
    observer.observe(section);
    section.classList.add("animate-on-scroll");
  });
});

// Modal functionality
document.addEventListener("DOMContentLoaded", () => {
  // Modal triggers
  const modalTriggers = document.querySelectorAll(".modal-trigger");
  modalTriggers.forEach(trigger => {
    trigger.addEventListener("click", (e) => {
      e.preventDefault();
      const modalId = trigger.getAttribute("data-modal");
      const modal = document.getElementById(modalId);
      
      if (modal) {
        openModal(modal);
      }
    });
  });
  
  // Close buttons
  const closeButtons = document.querySelectorAll(".modal-close, .modal-close-btn");
  closeButtons.forEach(button => {
    button.addEventListener("click", () => {
      const modalId = button.getAttribute("data-modal");
      const modal = document.getElementById(modalId);
      
      if (modal) {
        closeModal(modal);
      }
    });
  });
  
  // Close modal when clicking outside
  window.addEventListener("click", (e) => {
    if (e.target.classList.contains("modal")) {
      closeModal(e.target);
    }
  });
  
  // Close modal with Escape key
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      const openModal = document.querySelector(".modal.show");
      if (openModal) {
        closeModal(openModal);
      }
    }
  });
  
  // Cookie consent banner
  setTimeout(() => {
    const cookieConsent = document.createElement("div");
    cookieConsent.className = "cookie-consent";
    cookieConsent.innerHTML = `
      <div class="cookie-text">
        <h3>We use cookies</h3>
        <p>We use cookies to improve your experience on our site. By continuing to use our site, you consent to our use of cookies.</p>
      </div>
      <div class="cookie-buttons">
        <button class="cookie-btn accept">Accept All</button>
        <button class="cookie-btn settings modal-trigger" data-modal="cookieModal">Cookie Settings</button>
      </div>
    `;
    
    document.body.appendChild(cookieConsent);
    
    // Show the banner after a small delay
    setTimeout(() => {
      cookieConsent.classList.add("show");
    }, 100);
    
    // Accept button
    const acceptBtn = cookieConsent.querySelector(".cookie-btn.accept");
    acceptBtn.addEventListener("click", () => {
      localStorage.setItem("cookieConsent", "accepted");
      cookieConsent.classList.remove("show");
      // Grant Google consent
      if (typeof gtag === "function") {
        gtag('consent', 'update', {
          'ad_storage': 'granted',
          'ad_user_data': 'granted',
          'ad_personalization': 'granted',
          'analytics_storage': 'granted',
          'functionality_storage': 'granted',
          'personalization_storage': 'granted',
          'security_storage': 'granted'
        });
      }
      setTimeout(() => {
        cookieConsent.remove();
      }, 500);
    });
    
    // Only show if consent not already given
    if (localStorage.getItem("cookieConsent") === "accepted") {
      cookieConsent.remove();
    }
    
    // Settings button
    const settingsBtn = cookieConsent.querySelector(".cookie-btn.settings");
    settingsBtn.addEventListener("click", (e) => {
      e.preventDefault();
      const modalId = settingsBtn.getAttribute("data-modal");
      const modal = document.getElementById(modalId);
      
      if (modal) {
        openModal(modal);
      }
    });
  }, 2000);
});

// Helper functions for modals
function openModal(modal) {
  modal.classList.add("show");
  document.body.style.overflow = "hidden";
}

function closeModal(modal) {
  modal.classList.remove("show");
  document.body.style.overflow = "";
}

// Smooth scrolling for anchor links
document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
  anchor.addEventListener("click", function (e) {
    e.preventDefault();
    const target = document.querySelector(this.getAttribute("href"));
    if (target) {
      target.scrollIntoView({
        behavior: "smooth",
        block: "start",
      });
    }
  });
});

// Add stagger animation to tool cards
document.addEventListener("DOMContentLoaded", () => {
  const toolCards = document.querySelectorAll(".tool-card");
  toolCards.forEach((card, index) => {
    card.style.animationDelay = `${index * 0.1}s`;
  });
});

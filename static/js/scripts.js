document.addEventListener("DOMContentLoaded", () => {
  // Mobile navigation toggle
  const navbarToggle = document.querySelector(".navbar-toggle");
  const navbar = document.querySelector(".navbar");

  if (navbarToggle) {
    navbarToggle.addEventListener("click", () => {
      navbar.classList.toggle("active");
    });
  }

  // Close mobile menu when clicking outside
  document.addEventListener("click", (e) => {
    if (navbar.classList.contains("active") && !e.target.closest(".navbar")) {
      navbar.classList.remove("active");
    }
  });

  // Animate elements on scroll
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

  document.querySelectorAll(".animate-on-scroll").forEach((el) => observer.observe(el));

  // Newsletter AJAX submission
  const footerForm = document.getElementById("newsletter-form");
  const messageDiv = document.getElementById("newsletter-message");

  if (footerForm) {
    footerForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const formData = new FormData(footerForm);

      fetch(footerForm.action, {
        method: "POST",
        headers: {
          "X-Requested-With": "XMLHttpRequest",
          "X-CSRFToken": formData.get("csrfmiddlewaretoken"),
        },
        body: formData,
      })
        .then((res) => res.json())
        .then((data) => {
          messageDiv.innerHTML = `<div class="newsletter-msg ${data.tag}">${data.message}</div>`;
          messageDiv.style.opacity = 1;
          messageDiv.style.transition = "opacity 0.5s";

          if (data.tag === "success") footerForm.reset();

          setTimeout(() => {
            messageDiv.style.opacity = 0;
          }, 3000);
        })
        .catch(() => {
          messageDiv.innerHTML = `<div class="newsletter-msg error">An error occurred. Please try again.</div>`;
          messageDiv.style.opacity = 1;
          setTimeout(() => {
            messageDiv.style.opacity = 0;
          }, 3000);
        });
    });
  }

  // MODAL Logic
  const modalTriggers = document.querySelectorAll(".modal-trigger");
  const closeButtons = document.querySelectorAll(".modal-close, .modal-close-btn");
  const pathToModalMap = {
    "/privacy-policy": "privacyModal",
    "/terms-of-service": "termsModal",
    "/cookie-policy": "cookieModal",
  };

  modalTriggers.forEach(trigger => {
    trigger.addEventListener("click", (e) => {
      e.preventDefault();
      const modalId = trigger.getAttribute("data-modal");
      const modal = document.getElementById(modalId);

      if (modal) {
        openModal(modal);
        const href = trigger.getAttribute("href");
        if (href && href !== "#") {
          history.pushState({ modalId }, "", href);
        }
      }
    });
  });

  closeButtons.forEach(button => {
    button.addEventListener("click", () => {
      const modalId = button.getAttribute("data-modal");
      const modal = document.getElementById(modalId);
      if (modal) {
        closeModal(modal);
        history.pushState({}, "", "/");
      }
    });
  });

  // Handle browser back/forward
  window.addEventListener("popstate", (event) => {
    document.querySelectorAll(".modal").forEach(modal => closeModal(modal));
    if (event.state?.modalId) {
      const modal = document.getElementById(event.state.modalId);
      if (modal) openModal(modal);
    }
  });

  // Open modal on direct page load
  const currentPath = window.location.pathname;
  if (pathToModalMap[currentPath]) {
    const modal = document.getElementById(pathToModalMap[currentPath]);
    if (modal) openModal(modal);
  }

  // Click outside modal to close
  window.addEventListener("click", (e) => {
    if (e.target.classList.contains("modal")) {
      closeModal(e.target);
      history.pushState({}, "", "/");
    }
  });

  // Escape key to close
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      const openModalEl = document.querySelector(".modal.show");
      if (openModalEl) {
        closeModal(openModalEl);
        history.pushState({}, "", "/");
      }
    }
  });

  // Cookie consent banner
  setTimeout(() => {
    if (localStorage.getItem("cookieConsent") === "accepted") return;

    const cookieConsent = document.createElement("div");
    cookieConsent.className = "cookie-consent";
    cookieConsent.innerHTML = `
      <div class="cookie-text">
        <h3>We use cookies</h3>
        <p>We use cookies to improve your experience on our site. By continuing to use our site, you consent to our use of cookies.</p>
      </div>
      <div class="cookie-buttons">
        <button class="cookie-btn accept">Accept All</button>
        <button class="cookie-btn settings modal-trigger" data-modal="cookieModal" href="/cookie-policy">Cookie Settings</button>
      </div>
    `;
    document.body.appendChild(cookieConsent);

    setTimeout(() => cookieConsent.classList.add("show"), 100);

    cookieConsent.querySelector(".cookie-btn.accept").addEventListener("click", () => {
      localStorage.setItem("cookieConsent", "accepted");
      cookieConsent.classList.remove("show");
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
      setTimeout(() => cookieConsent.remove(), 500);
    });

    cookieConsent.querySelector(".cookie-btn.settings").addEventListener("click", (e) => {
      e.preventDefault();
      const modalId = e.target.getAttribute("data-modal");
      const modal = document.getElementById(modalId);
      if (modal) openModal(modal);
      history.pushState({ modalId }, "", e.target.getAttribute("href"));
    });
  }, 2000);

  // Smooth scrolling
  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener("click", function (e) {
      e.preventDefault();
      const target = document.querySelector(this.getAttribute("href"));
      if (target) {
        target.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    });
  });

  // Staggered animation for tool cards
  const toolCards = document.querySelectorAll(".tool-card");
  toolCards.forEach((card, index) => {
    card.style.animationDelay = `${index * 0.1}s`;
  });
});

// Modal helpers
function openModal(modal) {
  modal.classList.add("show");
  document.body.style.overflow = "hidden";
}

function closeModal(modal) {
  modal.classList.remove("show");
  document.body.style.overflow = "";
}

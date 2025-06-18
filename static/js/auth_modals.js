document.addEventListener("DOMContentLoaded", () => {
  // Update navbar buttons to trigger modals
  const loginBtn = document.querySelector(".navbar-btn.login");
  const signupBtn = document.querySelector(".navbar-btn.signup");
  
  if (loginBtn) {
    loginBtn.setAttribute("data-modal", "loginModal");
    loginBtn.classList.add("modal-trigger");
  }
  
  if (signupBtn) {
    signupBtn.setAttribute("data-modal", "signupModal");
    signupBtn.classList.add("modal-trigger");
  }
  
  // Handle modal switching
  const modalSwitchers = document.querySelectorAll(".modal-switch");
  modalSwitchers.forEach(switcher => {
    switcher.addEventListener("click", (e) => {
      e.preventDefault();
      
      const closeModalId = switcher.getAttribute("data-close");
      const openModalId = switcher.getAttribute("data-open");
      
      const closeModal = document.getElementById(closeModalId);
      const openModal = document.getElementById(openModalId);
      
      if (closeModal && openModal) {
        // Close current modal
        closeModal.classList.remove("show");
        
        // Open target modal after a short delay
        setTimeout(() => {
          openModal.classList.add("show");
        }, 300);
      }
    });
  });
  
  // Handle form submissions
  const loginForm = document.getElementById("loginForm");
  const signupForm = document.getElementById("signupForm");
  
  if (loginForm) {
    loginForm.addEventListener("submit", (e) => {
      e.preventDefault();
      
      // Get form data
      const formData = new FormData(loginForm);
      const username = formData.get("username");
      const password = formData.get("password");
      const remember = formData.get("remember") === "on";
      
      // Here you would typically send this data to your backend
      console.log("Login attempt:", { username, password, remember });
      
      // For demo purposes, show success message
      const submitBtn = loginForm.querySelector(".auth-button");
      const originalText = submitBtn.textContent;
      submitBtn.textContent = "Logging in...";
      
      // Simulate API call
      setTimeout(() => {
        submitBtn.textContent = "Success!";
        
        // Close modal after success
        setTimeout(() => {
          document.getElementById("loginModal").classList.remove("show");
          document.body.style.overflow = "";
          submitBtn.textContent = originalText;
        }, 1000);
      }, 1500);
    });
  }
  
  if (signupForm) {
    signupForm.addEventListener("submit", (e) => {
      e.preventDefault();
      
      // Get form data
      const formData = new FormData(signupForm);
      const fullname = formData.get("fullname");
      const email = formData.get("email");
      const password = formData.get("password");
      const confirmPassword = formData.get("confirm_password");
      const terms = formData.get("terms") === "on";
      
      // Validate passwords match
      if (password !== confirmPassword) {
        alert("Passwords do not match!");
        return;
      }
      
      // Here you would typically send this data to your backend
      console.log("Signup attempt:", { fullname, email, password, terms });
      
      // For demo purposes, show success message
      const submitBtn = signupForm.querySelector(".auth-button");
      const originalText = submitBtn.textContent;
      submitBtn.textContent = "Creating account...";
      
      // Simulate API call
      setTimeout(() => {
        submitBtn.textContent = "Account created!";
        
        // Close modal after success
        setTimeout(() => {
          document.getElementById("signupModal").classList.remove("show");
          document.body.style.overflow = "";
          submitBtn.textContent = originalText;
        }, 1000);
      }, 1500);
    });
  }
});
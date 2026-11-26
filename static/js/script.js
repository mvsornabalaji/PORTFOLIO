/**
 * Sorna Balaji Portfolio - Client-Side Interactive Engine
 */

document.addEventListener('DOMContentLoaded', () => {
  initThemeToggle();
  initTypingEffect();
  initNavbarScroll();
  initMobileMenu();
  initSkillBars();
  initProjectFilters();
  initProjectModal();
  initCounterAnimation();
  initContactForm();
  initBackToTop();
  initRailwayTelemetrySim();
});

/* -------------------------------------------------------------------------
 * 1. Theme Switcher (Dark / Light)
 * ------------------------------------------------------------------------- */
function initThemeToggle() {
  const toggleBtn = document.getElementById('themeToggleBtn');
  if (!toggleBtn) return;

  const currentTheme = localStorage.getItem('theme') || 'dark';
  document.documentElement.setAttribute('data-theme', currentTheme);
  updateThemeIcon(currentTheme);

  toggleBtn.addEventListener('click', () => {
    const theme = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);
    updateThemeIcon(theme);
  });
}

function updateThemeIcon(theme) {
  const icon = document.querySelector('#themeToggleBtn i');
  if (!icon) return;
  if (theme === 'light') {
    icon.className = 'fas fa-moon';
  } else {
    icon.className = 'fas fa-sun';
  }
}

/* -------------------------------------------------------------------------
 * 2. Typing Effect in Hero Section
 * ------------------------------------------------------------------------- */
function initTypingEffect() {
  const target = document.getElementById('typingText');
  if (!target) return;

  const phrases = [
    'Web Developer',
    'Python & Flask Specialist',
    'PHP Developer',
    'Railway Signalling Professional'
  ];

  let phraseIndex = 0;
  let charIndex = 0;
  let isDeleting = false;

  function type() {
    const currentPhrase = phrases[phraseIndex];
    
    if (isDeleting) {
      target.textContent = currentPhrase.substring(0, charIndex - 1);
      charIndex--;
    } else {
      target.textContent = currentPhrase.substring(0, charIndex + 1);
      charIndex++;
    }

    let typeSpeed = isDeleting ? 40 : 80;

    if (!isDeleting && charIndex === currentPhrase.length) {
      typeSpeed = 2000; // Pause at full phrase
      isDeleting = true;
    } else if (isDeleting && charIndex === 0) {
      isDeleting = false;
      phraseIndex = (phraseIndex + 1) % phrases.length;
      typeSpeed = 500;
    }

    setTimeout(type, typeSpeed);
  }

  type();
}

/* -------------------------------------------------------------------------
 * 3. Navbar Scroll Effect & Active Highlight
 * ------------------------------------------------------------------------- */
function initNavbarScroll() {
  const navbar = document.querySelector('.navbar');
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-link');

  window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
      navbar?.classList.add('scrolled');
    } else {
      navbar?.classList.remove('scrolled');
    }

    // Active Section Highlighting
    let current = '';
    sections.forEach(section => {
      const sectionTop = section.offsetTop - 120;
      const sectionHeight = section.offsetHeight;
      if (window.scrollY >= sectionTop && window.scrollY < sectionTop + sectionHeight) {
        current = section.getAttribute('id');
      }
    });

    navLinks.forEach(link => {
      link.classList.remove('active');
      if (link.getAttribute('href') === `#${current}`) {
        link.classList.add('active');
      }
    });
  });
}

/* -------------------------------------------------------------------------
 * 4. Mobile Navigation Menu Toggle
 * ------------------------------------------------------------------------- */
function initMobileMenu() {
  const toggleBtn = document.getElementById('mobileMenuToggle');
  const navLinks = document.querySelector('.nav-links');

  if (!toggleBtn || !navLinks) return;

  toggleBtn.addEventListener('click', () => {
    navLinks.classList.toggle('active');
    const icon = toggleBtn.querySelector('i');
    if (icon) {
      icon.className = navLinks.classList.contains('active') ? 'fas fa-times' : 'fas fa-bars';
    }
  });

  // Close menu when clicking a link
  navLinks.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      navLinks.classList.remove('active');
      const icon = toggleBtn.querySelector('i');
      if (icon) icon.className = 'fas fa-bars';
    });
  });
}

/* -------------------------------------------------------------------------
 * 5. Animated Skill Progress Bars (Scroll Observer)
 * ------------------------------------------------------------------------- */
function initSkillBars() {
  const skillSection = document.getElementById('skills');
  const progressFills = document.querySelectorAll('.progress-fill');

  if (!skillSection || progressFills.length === 0) return;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        progressFills.forEach(fill => {
          const targetWidth = fill.getAttribute('data-percent') + '%';
          fill.style.width = targetWidth;
        });
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.2 });

  observer.observe(skillSection);
}

/* -------------------------------------------------------------------------
 * 6. Project Category Filtering
 * ------------------------------------------------------------------------- */
function initProjectFilters() {
  const filterBtns = document.querySelectorAll('.filter-btn');
  const projectCards = document.querySelectorAll('.project-card-wrapper');

  if (filterBtns.length === 0 || projectCards.length === 0) return;

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      const filter = btn.getAttribute('data-filter');

      projectCards.forEach(card => {
        const category = card.getAttribute('data-category');
        if (filter === 'all' || category.toLowerCase() === filter.toLowerCase()) {
          card.style.display = 'block';
          setTimeout(() => {
            card.style.opacity = '1';
            card.style.transform = 'scale(1)';
          }, 50);
        } else {
          card.style.opacity = '0';
          card.style.transform = 'scale(0.95)';
          setTimeout(() => {
            card.style.display = 'none';
          }, 300);
        }
      });
    });
  });
}

/* -------------------------------------------------------------------------
 * 7. Project Details Modal
 * ------------------------------------------------------------------------- */
function initProjectModal() {
  const modalOverlay = document.getElementById('projectModal');
  const modalClose = document.getElementById('modalCloseBtn');
  const modalTitle = document.getElementById('modalTitle');
  const modalCategory = document.getElementById('modalCategory');
  const modalDescription = document.getElementById('modalDescription');
  const modalTech = document.getElementById('modalTech');
  const modalFeatures = document.getElementById('modalFeatures');
  const modalGithub = document.getElementById('modalGithub');
  const modalDemo = document.getElementById('modalDemo');

  if (!modalOverlay) return;

  document.querySelectorAll('.open-project-modal').forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const card = btn.closest('.project-card-wrapper');
      if (!card) return;

      const title = card.getAttribute('data-title');
      const category = card.getAttribute('data-category');
      const description = card.getAttribute('data-description');
      const tech = card.getAttribute('data-tech');
      const featuresRaw = card.getAttribute('data-features');
      const github = card.getAttribute('data-github');
      const demo = card.getAttribute('data-demo');

      if (modalTitle) modalTitle.textContent = title;
      if (modalCategory) modalCategory.textContent = category;
      if (modalDescription) modalDescription.textContent = description;
      if (modalTech) modalTech.textContent = tech;
      if (modalGithub) modalGithub.href = github || '#';
      if (modalDemo) modalDemo.href = demo || '#';

      if (modalFeatures && featuresRaw) {
        const items = featuresRaw.split('||');
        modalFeatures.innerHTML = items.map(item => `<li><i class="fas fa-check-circle"></i> ${item.trim()}</li>`).join('');
      }

      modalOverlay.classList.add('active');
      document.body.style.overflow = 'hidden';
    });
  });

  const closeModal = () => {
    modalOverlay.classList.remove('active');
    document.body.style.overflow = '';
  };

  modalClose?.addEventListener('click', closeModal);
  modalOverlay.addEventListener('click', (e) => {
    if (e.target === modalOverlay) closeModal();
  });
}

/* -------------------------------------------------------------------------
 * 8. Counter Animation for Impact Stats
 * ------------------------------------------------------------------------- */
function initCounterAnimation() {
  const statNumbers = document.querySelectorAll('.stat-number');
  if (statNumbers.length === 0) return;

  let animated = false;

  window.addEventListener('scroll', () => {
    const statsSection = document.getElementById('about');
    if (!statsSection || animated) return;

    const rect = statsSection.getBoundingClientRect();
    if (rect.top <= window.innerHeight * 0.75) {
      animated = true;
      statNumbers.forEach(stat => {
        const target = parseInt(stat.getAttribute('data-target') || '0', 10);
        let current = 0;
        const increment = Math.ceil(target / 40);
        const timer = setInterval(() => {
          current += increment;
          if (current >= target) {
            stat.textContent = target + '+';
            clearInterval(timer);
          } else {
            stat.textContent = current + '+';
          }
        }, 30);
      });
    }
  });
}

/* -------------------------------------------------------------------------
 * 9. AJAX Contact Form Submission with Validation
 * ------------------------------------------------------------------------- */
function initContactForm() {
  const form = document.getElementById('contactForm');
  const alertBox = document.getElementById('formAlert');

  if (!form || !alertBox) return;

  form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn ? submitBtn.innerHTML : 'Send Message';
    
    if (submitBtn) {
      submitBtn.disabled = true;
      submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Sending...';
    }

    alertBox.className = 'form-alert';
    alertBox.style.display = 'none';

    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());

    try {
      const response = await fetch('/contact', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json'
        },
        body: JSON.stringify(data)
      });

      const result = await response.json();

      if (response.ok && result.success) {
        alertBox.className = 'form-alert success';
        alertBox.innerHTML = `<i class="fas fa-check-circle"></i> ${result.message}`;
        alertBox.style.display = 'block';
        form.reset();
      } else {
        alertBox.className = 'form-alert danger';
        const errors = result.errors ? result.errors.join('<br>') : 'An error occurred. Please check your input.';
        alertBox.innerHTML = `<i class="fas fa-exclamation-triangle"></i> ${errors}`;
        alertBox.style.display = 'block';
      }
    } catch (error) {
      alertBox.className = 'form-alert danger';
      alertBox.innerHTML = '<i class="fas fa-exclamation-triangle"></i> Failed to submit. Please check your network connection.';
      alertBox.style.display = 'block';
    } finally {
      if (submitBtn) {
        submitBtn.disabled = false;
        submitBtn.innerHTML = originalText;
      }
    }
  });
}

/* -------------------------------------------------------------------------
 * 10. Back to Top Scroll Button
 * ------------------------------------------------------------------------- */
function initBackToTop() {
  const topBtn = document.getElementById('backToTopBtn');
  if (!topBtn) return;

  window.addEventListener('scroll', () => {
    if (window.scrollY > 400) {
      topBtn.classList.add('visible');
    } else {
      topBtn.classList.remove('visible');
    }
  });

  topBtn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}

/* -------------------------------------------------------------------------
 * 11. Railway Signalling Telemetry Dynamic Simulator
 * ------------------------------------------------------------------------- */
function initRailwayTelemetrySim() {
  const speedEl = document.getElementById('simSpeed');
  const signalTextEl = document.getElementById('simSignalText');
  const greenLight = document.querySelector('.signal-light.green');
  const yellowLight = document.querySelector('.signal-light.yellow');
  const redLight = document.querySelector('.signal-light.red');

  if (!speedEl || !signalTextEl) return;

  const states = [
    { speed: '110 km/h', text: 'CLEAR (GREEN)', green: true, yellow: false, red: false },
    { speed: '75 km/h', text: 'CAUTION (YELLOW)', green: false, yellow: true, red: false },
    { speed: '0 km/h', text: 'STOP / BRAKE (RED)', green: false, yellow: false, red: true }
  ];

  let stateIndex = 0;

  setInterval(() => {
    stateIndex = (stateIndex + 1) % states.length;
    const currentState = states[stateIndex];

    speedEl.textContent = currentState.speed;
    signalTextEl.textContent = currentState.text;

    greenLight?.classList.toggle('active', currentState.green);
    yellowLight?.classList.toggle('active', currentState.yellow);
    redLight?.classList.toggle('active', currentState.red);
  }, 4000);
}

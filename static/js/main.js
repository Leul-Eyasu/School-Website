// Navbar scroll effect
window.addEventListener('scroll', () => {
  const nav = document.getElementById('mainNav');
  if (nav) {
    nav.classList.toggle('scrolled', window.scrollY > 50);
  }
});

// Animate on scroll
const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry, i) => {
    if (entry.isIntersecting) {
      setTimeout(() => {
        entry.target.classList.add('visible');
      }, i * 80);
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.1 });

document.querySelectorAll('.animate-on-scroll').forEach(el => observer.observe(el));

// Marquee animation
const marquee = document.querySelector('.marquee-text');
if (marquee) {
  marquee.style.display = 'inline-block';
  marquee.style.whiteSpace = 'nowrap';
  marquee.style.animation = 'marqueeScroll 30s linear infinite';
  const style = document.createElement('style');
  style.textContent = `@keyframes marqueeScroll { from { transform: translateX(100%); } to { transform: translateX(-100%); } }`;
  document.head.appendChild(style);
}

// Auto-dismiss flash messages after 6s
setTimeout(() => {
  document.querySelectorAll('.success-banner').forEach(el => {
    el.style.transition = 'opacity 0.5s ease';
    el.style.opacity = '0';
    setTimeout(() => el.remove(), 500);
  });
}, 6000);

// Form validation feedback
document.querySelectorAll('form').forEach(form => {
  form.addEventListener('submit', e => {
    const btn = form.querySelector('[type=submit]');
    if (btn && form.checkValidity()) {
      btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Submitting...';
      btn.disabled = true;
    }
  });
});

// Número do WhatsApp: DDI + DDD + número, sem espaços
const WHATSAPP_NUMBER = '5561991658755';

// Links de WhatsApp: qualquer elemento com data-whats="mensagem"
document.querySelectorAll('[data-whats]').forEach((el) => {
  const msg = el.getAttribute('data-whats') || 'Olá! Gostaria de uma análise do meu caso.';
  el.href = `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(msg)}`;
  el.target = '_blank';
  el.rel = 'noopener noreferrer';
});

// Menu mobile
const toggle = document.getElementById('menu-toggle');
const nav = document.getElementById('nav');
if (toggle && nav) {
  const close = () => { nav.classList.remove('is-open'); toggle.setAttribute('aria-expanded', 'false'); };
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('is-open');
    toggle.setAttribute('aria-expanded', String(open));
  });
  nav.querySelectorAll('a').forEach((a) => a.addEventListener('click', close));
}

// Sombra no header ao rolar
const header = document.querySelector('.header');
const onScroll = () => header && header.classList.toggle('is-scrolled', window.scrollY > 8);
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

// Animação suave de entrada
const targets = document.querySelectorAll('.section__head, .card, .step, .value, .about__photo, .about__content, .faq details');
if ('IntersectionObserver' in window) {
  targets.forEach((el) => el.classList.add('reveal'));
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('is-visible'); io.unobserve(e.target); }
    });
  }, { threshold: 0.12 });
  targets.forEach((el) => io.observe(el));
}

// Ano no rodapé
const ano = document.getElementById('ano');
if (ano) ano.textContent = new Date().getFullYear();

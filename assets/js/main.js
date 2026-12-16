/* Portafolio de Gabriel Bartomeu — interacciones en JavaScript a pelo, sin librerías.
   Va todo dentro de un IIFE para no ensuciar el ámbito global. La web se puede
   leer sin JS; esto solo añade tema, menú móvil, animaciones y copiar el correo. */
(function () {
  'use strict';

  var root = document.documentElement;
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Tema claro / oscuro: guardo la elección en localStorage */
  var themeMeta = document.querySelector('meta[name="theme-color"]');
  function applyThemeLabel() {
    var isDark = root.getAttribute('data-theme') === 'dark';
    document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
      btn.setAttribute('aria-label', isDark ? 'Cambiar a tema claro' : 'Cambiar a tema oscuro');
      btn.setAttribute('title', isDark ? 'Cambiar a tema claro' : 'Cambiar a tema oscuro');
    });
    if (themeMeta) themeMeta.setAttribute('content', isDark ? '#0e110c' : '#f3efe4');
  }
  applyThemeLabel();
  document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('gb-theme', next); } catch (e) {}
      applyThemeLabel();
    });
  });

  /* El header se vuelve opaco en cuanto bajas un poco */
  var header = document.querySelector('.site-header');
  function onScroll() {
    if (!header) return;
    header.classList.toggle('is-scrolled', window.scrollY > 8);
  }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* Menú móvil: se cierra al pulsar un enlace, con Escape o al girar a escritorio */
  var menuToggle = document.querySelector('[data-menu-toggle]');
  var nav = document.getElementById('site-nav');
  function closeMenu() {
    if (!menuToggle || !nav) return;
    menuToggle.setAttribute('aria-expanded', 'false');
    nav.classList.remove('is-open');
    document.body.classList.remove('menu-open');
  }
  if (menuToggle && nav) {
    menuToggle.addEventListener('click', function () {
      var open = menuToggle.getAttribute('aria-expanded') === 'true';
      if (open) {
        closeMenu();
      } else {
        menuToggle.setAttribute('aria-expanded', 'true');
        nav.classList.add('is-open');
        document.body.classList.add('menu-open');
      }
    });
    nav.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', closeMenu);
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') closeMenu();
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 920) closeMenu();
    });
  }

  /* Animación de entrada: el observer solo añade .in-view; el movimiento vive en el CSS.
     Si el navegador no lo soporta o el usuario prefiere menos movimiento, se ve todo directamente. */
  var revealItems = document.querySelectorAll('.reveal');
  if (revealItems.length) {
    if (reduceMotion || !('IntersectionObserver' in window)) {
      revealItems.forEach(function (el) { el.classList.add('in-view'); });
    } else {
      var observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('in-view');
            observer.unobserve(entry.target);
          }
        });
      }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
      revealItems.forEach(function (el) { observer.observe(el); });
    }
  }

  /* Tarjetas de proyecto: toda la tarjeta es clicable, salvo los enlaces y botones de dentro */
  document.querySelectorAll('.project-card[data-href]').forEach(function (card) {
    card.addEventListener('click', function (event) {
      if (event.target.closest('a, button')) return;
      var href = card.getAttribute('data-href');
      if (href) window.location.href = href;
    });
  });

  /* Copiar correo + toast. Si navigator.clipboard no está disponible (http, permisos…),
     tiro del viejo textarea + execCommand como plan B. */
  var toast = document.getElementById('toast');
  var toastTimer = null;
  function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add('is-visible');
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(function () {
      toast.classList.remove('is-visible');
    }, 2400);
  }
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var area = document.createElement('textarea');
      area.value = text;
      area.setAttribute('readonly', '');
      area.style.position = 'fixed';
      area.style.opacity = '0';
      document.body.appendChild(area);
      area.select();
      try {
        document.execCommand('copy');
        resolve();
      } catch (error) {
        reject(error);
      } finally {
        document.body.removeChild(area);
      }
    });
  }
  document.querySelectorAll('[data-copy-email]').forEach(function (button) {
    button.addEventListener('click', function () {
      var email = button.getAttribute('data-copy-email') || 'gabrielbartomeu.2004@gmail.com';
      copyText(email).then(function () {
        showToast('Correo copiado al portapapeles');
      }).catch(function () {
        showToast('No se pudo copiar. Escríbeme a ' + email);
      });
    });
  });
})();

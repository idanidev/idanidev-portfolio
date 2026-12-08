/**
 * Scroll to Top Button
 * Shows/hides button based on scroll position and handles smooth scroll
 */

document.addEventListener('DOMContentLoaded', () => {
    const scrollToTopBtn = document.getElementById('scrollToTop');

    if (!scrollToTopBtn) return;

    // Show/hide button based on scroll position (passive + rAF throttled)
    let stBtnTicking = false;
    window.addEventListener('scroll', () => {
        if (stBtnTicking) return;
        stBtnTicking = true;
        requestAnimationFrame(() => {
            if (window.pageYOffset > 300) {
                scrollToTopBtn.classList.add('visible');
            } else {
                scrollToTopBtn.classList.remove('visible');
            }
            stBtnTicking = false;
        });
    }, { passive: true });

    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    scrollToTopBtn.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
        // Devuelve el foco arriba para quien navega con teclado
        const skip = document.querySelector('.skip-link');
        if (skip) skip.focus({ preventScroll: true });

        if (reduceMotion || typeof window.anime !== 'function') return;
        anime({
            targets: scrollToTopBtn,
            scale: [1, 0.9, 1],
            rotate: [0, -10, 0],
            duration: 400,
            easing: 'easeOutElastic(1, .5)'
        });
    });
});

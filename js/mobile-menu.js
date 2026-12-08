/**
 * Menú móvil (≤ 768 px)
 * Accesible: botón con aria-expanded, cierre con Escape o con el botón de dentro,
 * el foco entra al abrir y vuelve al botón al cerrar, y cerrado no se puede tabular.
 */

class MobileMenu {
    constructor() {
        this.isOpen = false;
        this.reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        this.canAnimate = typeof window.anime === 'function' && !this.reduceMotion;
        // Textos según el idioma de la página (<html lang>): la portada existe en español y en inglés.
        this.t = document.documentElement.lang.startsWith('en')
            ? { open: 'Open menu', close: 'Close menu', menu: 'Menu' }
            : { open: 'Abrir menú', close: 'Cerrar menú', menu: 'Menú' };
        this.init();
    }

    init() {
        if (window.innerWidth > 768) return;

        this.injectStyles();
        this.createHamburger();
        this.createMobileMenu();
        this.setupEventListeners();
    }

    injectStyles() {
        if (document.getElementById('mobile-menu-styles')) return;
        const style = document.createElement('style');
        style.id = 'mobile-menu-styles';
        style.textContent = `
            .hamburger {
                display: none;
                flex-direction: column;
                justify-content: center;
                gap: 5px;
                width: 44px;
                height: 44px;
                background: transparent;
                border: none;
                cursor: pointer;
                padding: 10px;
            }

            .hamburger-line {
                width: 24px;
                height: 2px;
                background: var(--text-primary);
                border-radius: 2px;
            }

            .mobile-menu {
                position: fixed;
                top: 0;
                right: 0;
                width: 75%;
                max-width: 320px;
                height: 100vh;
                height: 100dvh;
                background: var(--bg-secondary);
                z-index: 1000;
                padding: 5rem 2rem 2rem;
                box-shadow: -10px 0 30px rgba(0, 0, 0, 0.5);
                transform: translateX(100%);
                visibility: hidden;
                transition: transform 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94), visibility 0s linear 0.4s;
            }

            .mobile-menu.active {
                transform: translateX(0);
                visibility: visible;
                transition: transform 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94), visibility 0s;
            }

            .mobile-menu-close {
                position: absolute;
                top: 1rem;
                right: 1rem;
                width: 44px;
                height: 44px;
                display: flex;
                align-items: center;
                justify-content: center;
                background: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 12px;
                color: var(--text-primary);
                cursor: pointer;
            }

            .mobile-menu-overlay {
                position: fixed;
                inset: 0;
                background: rgba(0, 0, 0, 0.7);
                z-index: 999;
                opacity: 0;
                pointer-events: none;
                transition: opacity 0.3s ease;
            }

            .mobile-menu-overlay.active {
                opacity: 1;
                pointer-events: auto;
            }

            .mobile-menu-links {
                display: flex;
                flex-direction: column;
                gap: 0.5rem;
                list-style: none;
            }

            .mobile-menu-links a {
                display: block;
                color: var(--text-primary);
                font-size: 1.2rem;
                font-weight: 500;
                text-decoration: none;
                padding: 0.75rem 0;
                border-bottom: 1px solid rgba(255, 255, 255, 0.1);
                transition: color 0.3s ease;
            }

            .mobile-menu-links a:hover,
            .mobile-menu-links a:focus-visible {
                color: var(--accent-cyan);
            }

            @media (max-width: 768px) {
                .hamburger {
                    display: flex;
                }

                .nav-links {
                    display: none !important;
                }
            }

            @media (prefers-reduced-motion: reduce) {
                .mobile-menu,
                .mobile-menu.active,
                .mobile-menu-overlay {
                    transition: none;
                }
            }
        `;
        document.head.appendChild(style);
    }

    createHamburger() {
        const nav = document.querySelector('nav');
        const hamburger = document.createElement('button');
        hamburger.type = 'button';
        hamburger.className = 'hamburger';
        hamburger.setAttribute('aria-label', this.t.open);
        hamburger.setAttribute('aria-expanded', 'false');
        hamburger.setAttribute('aria-controls', 'mobile-menu');
        hamburger.innerHTML = `
            <span class="hamburger-line"></span>
            <span class="hamburger-line"></span>
            <span class="hamburger-line"></span>
        `;
        nav.appendChild(hamburger);
        this.hamburger = hamburger;
    }

    createMobileMenu() {
        const overlay = document.createElement('div');
        overlay.className = 'mobile-menu-overlay';
        document.body.appendChild(overlay);
        this.overlay = overlay;

        // div y no <nav>: el selector global "nav" de components.css le pondría los estilos de la barra superior
        const mobileMenu = document.createElement('div');
        mobileMenu.className = 'mobile-menu';
        mobileMenu.id = 'mobile-menu';
        mobileMenu.setAttribute('role', 'dialog');
        mobileMenu.setAttribute('aria-modal', 'true');
        mobileMenu.setAttribute('aria-label', this.t.menu);

        const closeBtn = document.createElement('button');
        closeBtn.type = 'button';
        closeBtn.className = 'mobile-menu-close';
        closeBtn.setAttribute('aria-label', this.t.close);
        closeBtn.innerHTML = '<svg class="icon" width="22" height="22" aria-hidden="true" focusable="false"><use href="#i-x"/></svg>';
        mobileMenu.appendChild(closeBtn);
        this.closeBtn = closeBtn;

        const mobileLinks = document.createElement('ul');
        mobileLinks.className = 'mobile-menu-links';
        document.querySelectorAll('.nav-links a').forEach(link => {
            const li = document.createElement('li');
            li.appendChild(link.cloneNode(true));
            mobileLinks.appendChild(li);
        });
        mobileMenu.appendChild(mobileLinks);

        document.body.appendChild(mobileMenu);
        this.mobileMenu = mobileMenu;
        this.mobileLinks = mobileLinks.querySelectorAll('a');
    }

    setupEventListeners() {
        this.hamburger.addEventListener('click', () => this.toggle());
        this.closeBtn.addEventListener('click', () => this.close());
        this.overlay.addEventListener('click', () => this.close());

        // Los enlaces del menú hacen el scroll suave igual que los del menú de escritorio
        this.mobileLinks.forEach(link => {
            link.addEventListener('click', (e) => {
                const href = link.getAttribute('href');
                // Solo las anclas de esta página (#...); el resto (p. ej. el cambio de idioma) navega normal
                const target = href.startsWith('#') ? document.querySelector(href) : null;
                this.close(false);
                if (!target) return;
                e.preventDefault();
                window.scrollTo({ top: target.offsetTop - 80, behavior: this.reduceMotion ? 'auto' : 'smooth' });
            });
        });

        document.addEventListener('keydown', (e) => {
            if (!this.isOpen) return;
            if (e.key === 'Escape') {
                this.close();
            } else if (e.key === 'Tab') {
                this.trapFocus(e);
            }
        });

        window.addEventListener('resize', () => {
            if (window.innerWidth > 768 && this.isOpen) this.close(false);
        });
    }

    trapFocus(e) {
        const focusables = [this.closeBtn, ...this.mobileLinks];
        const first = focusables[0];
        const last = focusables[focusables.length - 1];
        if (e.shiftKey && document.activeElement === first) {
            e.preventDefault();
            last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
            e.preventDefault();
            first.focus();
        }
    }

    toggle() {
        if (this.isOpen) this.close();
        else this.open();
    }

    open() {
        this.isOpen = true;
        this.hamburger.setAttribute('aria-expanded', 'true');
        this.hamburger.setAttribute('aria-label', this.t.close);
        this.mobileMenu.classList.add('active');
        this.overlay.classList.add('active');
        document.body.style.overflow = 'hidden';
        this.closeBtn.focus();

        if (this.canAnimate) {
            anime({
                targets: this.mobileLinks,
                translateX: [50, 0],
                opacity: [0, 1],
                duration: 400,
                delay: anime.stagger(50, { start: 100 }),
                easing: 'easeOutExpo'
            });
        }
    }

    close(returnFocus = true) {
        if (!this.isOpen) return;
        this.isOpen = false;
        this.hamburger.setAttribute('aria-expanded', 'false');
        this.hamburger.setAttribute('aria-label', this.t.open);
        this.mobileMenu.classList.remove('active');
        this.overlay.classList.remove('active');
        document.body.style.overflow = '';
        if (returnFocus) this.hamburger.focus();
    }
}

document.addEventListener('DOMContentLoaded', () => {
    let menu = new MobileMenu();

    // Si la ventana pasa a tamaño móvil después de cargar, se crea entonces
    let resizeTimer;
    window.addEventListener('resize', () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(() => {
            if (window.innerWidth <= 768 && !document.querySelector('.hamburger')) {
                menu = new MobileMenu();
            }
        }, 250);
    });
});

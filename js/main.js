// main.js - Dieng Travelo Interactivity

document.addEventListener('DOMContentLoaded', () => {
    
    // 1. Sticky Navbar Logic
    const navbar = document.getElementById('navbar');
    
    const handleScroll = () => {
        // Change navbar style when scrolled down 50px
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    };
    
    // Initial check in case page is loaded halfway down
    handleScroll();
    
    // Attach listener
    window.addEventListener('scroll', handleScroll);


    // 2. Mobile Menu Toggle Logic
    const mobileToggle = document.getElementById('mobile-toggle');
    const navLinks = document.getElementById('nav-links');
    
    if (mobileToggle && navLinks) {
        // Toggle menu when hamburger icon is clicked
        mobileToggle.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            
            // Toggle icon visual
            const icon = mobileToggle.querySelector('i');
            if(navLinks.classList.contains('active')){
                icon.classList.replace('ph-list', 'ph-x');
            } else {
                icon.classList.replace('ph-x', 'ph-list');
            }
        });

        // Close menu automatically whenever a link is clicked
        navLinks.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                navLinks.classList.remove('active');
                const icon = mobileToggle.querySelector('i');
                if (icon.classList.contains('ph-x')) {
                    icon.classList.replace('ph-x', 'ph-list');
                }
            });
        });
    }

    // 3. Smooth Scrolling for anchor links (Optional enhancement)
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href');
            if(targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            
            if (targetElement) {
                e.preventDefault();
                targetElement.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });

    // 4. Search Form Dummy Logic (Koneksi ke Katalog)
    const searchForm = document.querySelector('.search-form');
    if (searchForm) {
        searchForm.addEventListener('submit', (e) => {
            e.preventDefault(); // Mencegah reload halaman biasa
            
            const btn = searchForm.querySelector('.search-btn');
            const originalText = btn.innerHTML;
            
            // Efek loading UI
            btn.innerHTML = '<i class="ph ph-spinner"></i> Mencari...';
            btn.style.opacity = '0.8';
            btn.style.pointerEvents = 'none'; // Disable multiple clicks
            
            // Simulasi proses pencarian lalu arahkan ke halaman katalog
            setTimeout(() => {
                window.location.href = 'katalog.html';
            }, 800);
        });
    }

});

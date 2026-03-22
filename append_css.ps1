$css = @"

/* ==========================================================================
   INFO PAGES LAYOUT (Tentang, Syarat, Privasi, Layanan)
   ========================================================================== */

.page-content-wrapper {
    max-width: 1000px;
    margin: 0 auto;
    margin-top: -100px;
    position: relative;
    z-index: 20;
    padding: 0 24px 80px 24px;
}

.info-card {
    background: rgba(255, 255, 255, 0.98);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    padding: 60px 80px;
    border-radius: 32px;
    box-shadow: 0 30px 60px rgba(0, 0, 0, 0.08), 0 10px 20px rgba(0,0,0,0.03);
    border: 1px solid rgba(255, 255, 255, 0.6);
    line-height: 1.9;
    color: var(--clr-gray-700);
    font-size: 1.1rem;
}

.info-card h2 {
    font-weight: 800;
    color: var(--clr-primary-dark) !important;
    margin-bottom: 32px !important;
    font-size: 2.2rem;
    position: relative;
}

.info-card h2::after {
    content: '';
    display: block;
    width: 60px;
    height: 5px;
    background: var(--clr-primary);
    border-radius: 4px;
    margin-top: 20px;
}

/* Elevate Lists inside info-card */
.info-card ul {
    list-style-type: none !important;
    padding-left: 0 !important;
    margin-bottom: 32px !important;
}

.info-card ul li {
    margin-bottom: 20px !important;
    padding-left: 36px !important;
    position: relative;
}

.info-card ul li::before {
    content: '✨';
    position: absolute;
    left: 0;
    top: 2px;
    font-size: 1.2rem;
}

.info-card p {
    margin-bottom: 24px;
}

.info-card a.btn-primary {
    display: inline-block;
    padding: 16px 40px !important;
    font-size: 1.15rem !important;
    font-weight: 700;
    margin-top: 20px;
    transition: all 0.3s ease;
}

.info-card a.btn-primary:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 30px rgba(37, 211, 102, 0.3);
}

/* Responsive adjustments */
@media (max-width: 992px) {
    .page-content-wrapper {
        margin-top: -70px;
        padding: 0 20px 60px 20px;
    }
    .info-card {
        padding: 50px 40px;
    }
}

@media (max-width: 768px) {
    .page-content-wrapper {
        margin-top: -50px;
        padding: 0 16px 40px 16px;
    }
    .info-card {
        padding: 40px 24px;
        border-radius: 20px;
        font-size: 1rem;
    }
    .info-card h2 {
        font-size: 1.75rem;
        margin-bottom: 24px !important;
    }
    .info-card ul li {
        padding-left: 30px !important;
        margin-bottom: 16px !important;
    }
    .info-card a.btn-primary {
        padding: 14px 28px !important;
        font-size: 1rem !important;
        width: 100%;
        display: block;
    }
}

"@

Add-Content -Path "e:\html5\website dieng travelo\css\style.css" -Value $css -Encoding UTF8

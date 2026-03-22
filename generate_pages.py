import os

template = """<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - Dieng Travelo</title>
    
    <!-- Favicon -->
    <link rel="icon" type="image/png" href="img/logo.png">
    <link rel="apple-touch-icon" href="img/logo.png">
    
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    
    <!-- Phosphor Icons -->
    <script src="https://unpkg.com/@phosphor-icons/web"></script>
    
    <!-- Custom CSS -->
    <link rel="stylesheet" href="css/style.css">
    <link rel="stylesheet" href="css/katalog.css">
</head>
<body>

    <!-- Header / Navbar -->
    <header class="navbar" id="navbar">
        <div class="container nav-container">
            <a href="index.html" class="logo">
                <img src="img/logo.png" alt="D'Travelo Logo" class="brand-logo" style="max-height: 48px; width: auto;">
                Dieng<span>Travelo</span>
            </a>
            
            <button class="mobile-toggle" id="mobile-toggle" aria-label="Toggle Menu">
                <i class="ph ph-list"></i>
            </button>
            
            <nav class="nav-links" id="nav-links">
                <a href="index.html">Beranda</a>
                <a href="katalog.html">Paket Trip</a>
                <a href="index.html#promo">Promo</a>
                <a href="tentang.html">Tentang Kami</a>
            </nav>
            
            <a href="#kontak" class="btn-primary-outline nav-cta">Hubungi Kami</a>
        </div>
    </header>

    <!-- Page Header (Mini Hero) -->
    <section class="hero page-hero" style="min-height: 45vh;">
        <div class="hero-bg">
            <img src="img/katalog_hero.png" alt="Pesona Alam Dieng" loading="lazy">
            <div class="hero-overlay" style="background: linear-gradient(rgba(16, 24, 32, 0.8), rgba(16, 24, 32, 0.95))"></div>
        </div>
        <div class="container hero-content" style="animation: fadeInUp 0.8s ease-out; position:relative; z-index:10;">
            <h1 class="hero-headline" style="font-size: clamp(2.5rem, 5vw, 3.5rem); margin-bottom: 10px;">{headline}</h1>
            <p class="hero-subheadline" style="margin-bottom: 0;">{subheadline}</p>
        </div>
    </section>

    <!-- Main Content -->
    <div class="container" style="padding: 60px 24px; max-width: 900px; margin-top: -80px; position:relative; z-index:20;">
        <div class="text-content" style="background: white; padding: 50px; border-radius: 24px; box-shadow: 0 20px 40px rgba(0,0,0,0.08); line-height: 1.8; color: var(--clr-gray-700);">
            {content}
        </div>
    </div>

    <!-- Footer & Floating WA -->
    <footer id="kontak" class="footer mt-5">
        <div class="container">
            <div class="footer-grid">
                <div class="footer-brand">
                    <a href="index.html" class="logo">
                        <img src="img/logo.png" alt="D'Travelo Logo" class="brand-logo" style="max-height: 48px; width: auto;">
                        Dieng<span>Travelo</span>
                    </a>
                    <p style="margin-top:20px;">Partner perjalanan terbaik Anda untuk mengeksplorasi pesona alam Dieng dan kota-kota eksotis di Jawa. Liburan aman, nyaman, dan tak terlupakan.</p>
                    <div class="social-links">
                        <a href="javascript:void(0)" aria-label="Instagram"><i class="ph-fill ph-instagram-logo"></i></a>
                        <a href="javascript:void(0)" aria-label="Facebook"><i class="ph-fill ph-facebook-logo"></i></a>
                        <a href="javascript:void(0)" aria-label="TikTok"><i class="ph-fill ph-tiktok-logo"></i></a>
                        <a href="javascript:void(0)" aria-label="YouTube"><i class="ph-fill ph-youtube-logo"></i></a>
                    </div>
                </div>
                
                <div class="footer-links" style="margin-top:20px;">
                    <h4>Layanan Kami</h4>
                    <ul>
                        <li><a href="katalog.html">Open Trip Dieng</a></li>
                        <li><a href="katalog.html">Private Tour Dieng</a></li>
                        <li><a href="katalog.html">Eksplor Selatan Jawa</a></li>
                        <li><a href="katalog.html">Custom Itinerary</a></li>
                    </ul>
                </div>
                
                <div class="footer-links" style="margin-top:20px;">
                    <h4>Informasi</h4>
                    <ul>
                        <li><a href="tentang.html">Tentang Kami</a></li>
                        <li><a href="syarat.html">Syarat & Ketentuan</a></li>
                        <li><a href="privasi.html">Kebijakan Privasi</a></li>
                        <li><a href="faq.html">FAQ / Bantuan</a></li>
                    </ul>
                </div>
                
                <div class="footer-contact" style="margin-top:20px;">
                    <h4>Hubungi Kami</h4>
                    <ul>
                        <li><i class="ph-fill ph-whatsapp-logo"></i> 0822-2030-2441</li>
                        <li><i class="ph-fill ph-envelope-simple"></i> disyanagroup@gmail.com</li>
                        <li><i class="ph-fill ph-map-pin"></i> Jl. Raya Dieng - Wanayasa, Batur RT 02/08, Banjarnegara 53456</li>
                    </ul>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2026 Dieng Travelo - Disyana Group. All rights reserved.</p>
            </div>
        </div>
    </footer>

    <!-- Floating Live Chat (WA) -->
    <a href="https://wa.me/6282220302441?text=Halo%20Admin%20Dieng%20Travelo,%20saya%20mau%20bertanya..." class="floating-wa" target="_blank" aria-label="Chat via WhatsApp">
        <i class="ph-fill ph-whatsapp-logo"></i>
    </a>

    <script src="js/main.js"></script>
</body>
</html>
"""

pages = {
    "tentang.html": {
        "title": "Tentang Kami",
        "headline": "Tentang Kami",
        "subheadline": "Menyentuh Hati, Menjelajah Nusantara",
        "content": """
            <h2 style="font-weight: 800; color: var(--clr-primary-dark); margin-bottom: 24px;">Visi Dieng Travelo</h2>
            <blockquote style="font-size: 1.2rem; font-style: italic; color: var(--clr-primary); border-left: 4px solid var(--clr-accent); padding-left: 20px; margin-bottom: 32px; line-height:1.6;">"Menjadi agen perjalanan terkemuka yang menjadi jembatan utama bagi wisatawan untuk mengeksplorasi keajaiban Dieng dan destinasi unggulan lainnya di nusantara dengan pelayanan yang menyentuh hati serta berkelanjutan."</blockquote>
            
            <h2 style="font-weight: 800; color: var(--clr-primary-dark); margin-bottom: 20px;">Misi Komitmen Kami</h2>
            <ul style="list-style: none; padding: 0; display:flex; flex-direction:column; gap:20px;">
                <li style="display:flex; gap:16px;">
                    <i class="ph-fill ph-star" style="font-size:32px; color:var(--clr-primary); flex-shrink:0;"></i>
                    <div><strong style="font-size:1.1rem; color:var(--clr-gray-900);">Pelayanan Prima:</strong> Menyediakan paket perjalanan yang aman, nyaman, dan terorganisir dengan standar kualitas tinggi bagi setiap tamu.</div>
                </li>
                <li style="display:flex; gap:16px;">
                    <i class="ph-fill ph-compass" style="font-size:32px; color:var(--clr-primary); flex-shrink:0;"></i>
                    <div><strong style="font-size:1.1rem; color:var(--clr-gray-900);">Pengalaman Autentik:</strong> Menyajikan paket wisata yang mengangkat kearifan lokal, budaya, dan keindahan alam Dieng secara mendalam.</div>
                </li>
                <li style="display:flex; gap:16px;">
                    <i class="ph-fill ph-lightbulb" style="font-size:32px; color:var(--clr-primary); flex-shrink:0;"></i>
                    <div><strong style="font-size:1.1rem; color:var(--clr-gray-900);">Inovasi Produk:</strong> Terus mengembangkan rute dan aktivitas wisata kreatif yang memberikan pengalaman berbeda dari agen perjalanan konvensional.</div>
                </li>
                <li style="display:flex; gap:16px;">
                    <i class="ph-fill ph-leaf" style="font-size:32px; color:var(--clr-primary); flex-shrink:0;"></i>
                    <div><strong style="font-size:1.1rem; color:var(--clr-gray-900);">Pariwisata Berkelanjutan:</strong> Mendukung pelestarian lingkungan dan pemberdayaan ekonomi masyarakat lokal di setiap destinasi.</div>
                </li>
                <li style="display:flex; gap:16px;">
                    <i class="ph-fill ph-device-mobile" style="font-size:32px; color:var(--clr-primary); flex-shrink:0;"></i>
                    <div><strong style="font-size:1.1rem; color:var(--clr-gray-900);">Digitalisasi & Kemudahan:</strong> Mempermudah akses pemesanan dan komunikasi melalui teknologi untuk memberikan pengalaman transaksi yang transparan dan cepat.</div>
                </li>
            </ul>
        """
    },
    "syarat.html": {
        "title": "Syarat & Ketentuan",
        "headline": "Syarat & Ketentuan",
        "subheadline": "Panduan dan regulasi pemesanan layanan Dieng Travelo.",
        "content": """
            <h2 style="font-weight: 800; color: var(--clr-primary-dark); margin-bottom: 24px;">Ketentuan Umum</h2>
            <ul style="padding-left: 20px;">
                <li style="margin-bottom:8px;">Seluruh peserta trip wajib mematuhi arahan tour guide Dieng Travelo demi keamanan bersama.</li>
                <li style="margin-bottom:8px;">Peserta dalam keadaan sehat secara fisik maupun mental saat mengikuti trip. Suhu udara di kawasan Dieng sangat dingin, sehingga kami menyarankan peserta membawa <b>jaket tebal khusus aktivitas outdoor</b>.</li>
            </ul>
            
            <h2 style="font-weight: 800; color: var(--clr-primary-dark); margin-top: 32px; margin-bottom: 24px;">Aturan Usia Anak</h2>
            <ul style="padding-left: 20px;">
                <li style="margin-bottom:8px;"><strong>Di bawah 5 tahun:</strong> GRATIS (Tidak mendapat fasilitas seat/makan, tidur bersama orang tua).</li>
                <li style="margin-bottom:8px;"><strong>Usia 5-7 tahun:</strong> Terdapat aturan khusus / potongan biaya, dikenakan hanya untuk biaya makan & tiket wisata.</li>
                <li style="margin-bottom:8px;"><strong>Di atas 7 tahun:</strong> Dikenakan biaya tiket full price seperti orang dewasa.</li>
            </ul>

            <h2 style="font-weight: 800; color: var(--clr-primary-dark); margin-top: 32px; margin-bottom: 24px;">Sistem Pembayaran / Tanda Jadi</h2>
            <p>Kami menerapkan sistem DP minimum <b>30%</b> dari total biaya. Pembayaran pelunasan (70%) harus diselesaikan maksimal pada saat H-1 atau paling lambat di meeting point keberangkatan via Transfer / Cash.</p>
            <div style="background:var(--clr-gray-100); padding:20px; border-radius:12px; border-left:4px solid var(--clr-primary); margin-top:16px;">
                Rekening resmi pembayaran Anda wajib ditujukan kepada:<br>
                <strong>BNI / BRI Atas Nama: UMIYATI</strong><br>
                <small>Hati-hati penipuan berkedok travel. Transaksi di luar sistem dan atas nama tersebut bukan menjadi tanggung jawab D'Travelo.</small>
            </div>
        """
    },
    "privasi.html": {
        "title": "Kebijakan Privasi",
        "headline": "Kebijakan Privasi Data",
        "subheadline": "Komitmen ketat kami dalam menjaga privasi data Anda.",
        "content": """
            <h2 style="font-weight: 800; color: var(--clr-primary-dark); margin-bottom: 24px;">Pengumpulan Data Pelanggan</h2>
            <p>Kami hanya mengumpulkan informasi yang esensial untuk keperluan pemesanan trip Anda, seperti <strong>Nama Lengkap (KTP)</strong>, <strong>Nomor WhatsApp</strong>, <strong>Email</strong>, dan <strong>Alamat Domisili</strong>. Data ini diwajibkan demi kelancaran administrasi asuransi perjalanan (Jiwa) dan keperluan pendataan ticketing kawasan Dieng.</p>
            
            <h2 style="font-weight: 800; color: var(--clr-primary-dark); margin-top: 32px; margin-bottom: 24px;">Penggunaan Data</h2>
            <p>Data kontak yang diberikan semata-mata dijamin <strong>100% privasinya</strong> dan tidak akan pernah dijual / disebarkan kepada pihak manapun. Akses informasi hanya terhubung internal untuk memudahkan komunikasi logistik dengan pihak Tour Guide lokal, Hotel, dan layanan penjemputan Transportasi eksklusif Anda.</p>
            
            <h2 style="font-weight: 800; color: var(--clr-primary-dark); margin-top: 32px; margin-bottom: 24px;">Media & Dokumentasi Publikasi</h2>
            <p>Apabila Anda memakai jasa layanan Fotografi/Dokumentasi tambahan dari Dieng Travelo, secara *default* kami memiliki hak cipta publikasi minimal atas foto dan video tersebut, serta berhak memajangnya di saluran media portofolio resmi kami (Instagram, Website, TikTok).</p>
            <p>Namun, kami sangat menghargai privasi. Klien diperbolehkan untuk melakukan <b>"Request Private"</b> agar seluruh hasil jepretan menjadi 100% rahasia dan tidak ditayangkan secara publik.</p>
        """
    },
    "faq.html": {
        "title": "FAQ & Bantuan",
        "headline": "Pusat Bantuan",
        "subheadline": "Jawaban cepat untuk pertanyaan yang sering muncul.",
        "content": """
            <div style="margin-bottom: 24px; padding-bottom: 16px; border-bottom: 1px solid var(--clr-gray-200);">
                <h3 style="font-weight: 800; color: var(--clr-primary); margin-bottom: 8px;">1. Apakah harga sudah termasuk biaya tiket liburan?</h3>
                <p>Ya! Semua paket Premium Open Trip maupun Private Tour kami sudah dijamin *all-in* sesuai keterangan. Artinya harga tersebut sudah mencakup biaya shuttle perjalanan lokal, tiket retribusi kawasan Candi Arjuna, Kawah Sikidang, homestay/cabin, dan pengeluaran utamanya.</p>
            </div>
            
            <div style="margin-bottom: 24px; padding-bottom: 16px; border-bottom: 1px solid var(--clr-gray-200);">
                <h3 style="font-weight: 800; color: var(--clr-primary); margin-bottom: 8px;">2. Bagaimana kalau hujan deras saat acara Tour?</h3>
                <p>Tim guide profesional Dieng Travelo sudah terlatih memiliki opsi manajemen (<i>Plan B</i>) rute apabila cuaca tidak dapat diprediksi, dan selalu menyiapkan kelengkapan payung inventaris. Namun, keindahan alam (seperti Sunrise) mungkin tertutup kabut tebal jika cuaca hujan esstrem.</p>
            </div>
            
            <div style="margin-bottom: 24px; padding-bottom: 16px; border-bottom: 1px solid var(--clr-gray-200);">
                <h3 style="font-weight: 800; color: var(--clr-primary); margin-bottom: 8px;">3. Apakah titik penjemputan (Meeting Point) bisa bebas?</h3>
                <p>Untuk Private Tour: Sangat bisa. Meeting Point penjemputan rombongan sangat fleksibel (bisa di Stasiun Purwokerto, Semarang, Bandara YIA Yogyakarta, maupun hotel). Penyesuaian jarak akan memengaruhi sedikit selisih ongkos BBM transportasi.</p>
            </div>
            
            <div style="margin-bottom: 24px; padding-bottom: 16px; border-bottom: 1px solid var(--clr-gray-200);">
                <h3 style="font-weight: 800; color: var(--clr-primary); margin-bottom: 8px;">4. Apakah bisa Refund DP jika terjadi pembatalan dadakan?</h3>
                <p>Menurut regulasi standar asuransi perjalanan, uang tanda pengikat (DP 30%) *Non-Refundable* jika dibatalkan secara sepihak selambatnya H-3 keberangkatan. Akan tetapi, jika Anda sekadar konfirmasi minta *Reschedule* setidaknya seminggu sebelum masa tenggang hari-H, deposit dipastikan aman hingga keberangkatan selanjutnya.</p>
            </div>
        """
    }
}

for filename, data in pages.items():
    html_content = template.replace("{title}", data["title"])
    html_content = html_content.replace("{headline}", data["headline"])
    html_content = html_content.replace("{subheadline}", data["subheadline"])
    html_content = html_content.replace("{content}", data["content"])
    
    # Very minor active tab logic for the navigation
    if filename == "tentang.html":
        html_content = html_content.replace('<a href="tentang.html">Tentang Kami</a>', '<a href="tentang.html" class="active">Tentang Kami</a>')
        
    with open(f"e:/html5/website dieng travelo/{filename}", "w", encoding="utf-8") as f:
        f.write(html_content)

print("Pages generated successfully.")

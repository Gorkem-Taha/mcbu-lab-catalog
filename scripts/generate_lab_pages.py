import os
import json

os.makedirs('pages', exist_ok=True)

template = '''<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{title} Detayları - MCBÜ">
    <title>{title} - MCBÜ</title>

    <link rel="stylesheet" href="../styles/variables.css">
    <link rel="stylesheet" href="../styles/base.css">
    <link rel="stylesheet" href="../styles/components/navbar.css">
    <link rel="stylesheet" href="../styles/components/cards.css">
    <link rel="stylesheet" href="../styles/components/buttons.css">
    <link rel="stylesheet" href="../styles/components/footer.css">
    <link rel="stylesheet" href="../styles/components/lab-details.css">
    <link rel="stylesheet" href="../styles/utilities.css">
    <link rel="stylesheet" href="../styles/responsive.css">
    <link rel="stylesheet" href="../styles/components/hero.css">
</head>
<body>
    <!-- Main Content -->
    <main class="container">
        {content}
    </main>

    <footer>
        <div class="footer-contact">
            <div class="footer-info">
                <a href="https://xrlab.mcbu.edu.tr/" 
                   target="_blank" 
                   aria-label="XRlab sitesini ziyaret et">
                    <img src="../images/xr.png" alt="XRlab" width="100" height="100" />
                </a>
                <p class="footer-title">Copyright © 2025. MCBU Extended Reality Lab. All Rights Reserved.</p>
                <p class="footer-title">Tasarım ve Kodlama</p>
            </div>
            <div class="footer-name-container">  
                <p class="footer-name">Görkem Taha Çanakcı</p>
                <div class="footer-social">
                    <a href="mailto:gorkemtaha1000@gmail.com" 
                       target="_blank" 
                       aria-label="Gmail adresimi ziyaret et">
                        <img src="../images/gm.png" alt="Gmail" width="28" height="28" />
                    </a>
                    <a href="https://www.linkedin.com/in/g%C3%B6rkem-taha-%C3%A7-31521028a/" 
                       target="_blank" 
                       aria-label="LinkedIn profilimi ziyaret et">
                        <img src="../images/li.png" alt="LinkedIn" width="28" height="28" />
                    </a>
                    <a href="https://github.com/Gorkem-Taha" 
                       target="_blank" 
                       aria-label="GitHub profilimi ziyaret et">
                        <img src="../images/github.png" alt="GitHub" width="28" height="28" />
                    </a>
                </div>
            </div>
        </div>
    </footer>
</body>
</html>
'''


lab_data = {
    'lab16': {
        'title': 'BİLGİSAYAR PROGRAMCILIĞI LABORATUVARI',
        'content': '''<div class="lab-details">
             <div class="lab-details">
            <img src="../images/Computer_Programming_LAB/lab1.png" alt="Bilgisayar Programcılığı Laboratuvarı" class="lab-main-image">
            <div class="lab-info">
                <h1>BİLGİSAYAR PROGRAMCILIĞI LABORATUVARI</h1>
                
                <div class="lab-features">
                    <h2>Laboratuvar Hakkında</h2>
                    <p>Bu laboratuvarda Bilgisayar Destekli Tasarım dersi, Bilgisayar Destekli İmalat Dersi,
                    Bilgisayar Destekli Çizim dersi işlenmektedir.</p>
                </div>

            <div class="device-container">
                <table class="dark-blue-table">
                    <div class="device-photo">
                        <img src="../images/Computer_Programming_LAB/pc_lab1.png" alt="Cihaz Fotoğrafı">
                    </div>
                    <div class="device-info">
                        <div class="device-name">
                            <h2>Cihaz Adı/Modeli</h2>
                            <h4>DELL / Intel Core i5-10500T 2.3 GHz, 8 GB RAM, 256 GB SSD</h4>
                        </div>
                        <div class="device-count">
                            <h2>Sayısı</h2>
                            <h4>53</h4>
                        </div>
                    </div>
                    <div class="device-purpose">
                        <h2>Kullanım Amacı</h2>
                        <h4>Bilgisayar derslerinde kullanılması</h4>
                    </div>
                </table>
            </div>
        </div>'''
    },

}

for lab_id, data in lab_data.items():
    filename = f'pages/{lab_id}.html'
    content = template.format(title=data['title'], content=data['content'])
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

print("Lab pages generated successfully!") 
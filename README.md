# MCBU Laboratory Catalog

[![Status](https://img.shields.io/badge/status-completed-2ea043)](#)
[![Laboratories](https://img.shields.io/badge/laboratories-15-006cb8)](#laboratories)
[![License: MIT](https://img.shields.io/badge/license-MIT-3fb950)](LICENSE)

Static HTML and CSS laboratory catalog for Manisa Celal Bayar University, Manisa Technical Sciences Vocational School (*Manisa Teknik Bilimler Meslek Yüksekokulu*). It documents 15 laboratories and 97 equipment entries (specifications, counts, photos, and course usage) in Turkish (`lang="tr"`).

> [!NOTE]
> This project is complete and kept as a static archive. No further changes are planned.

![MCBU Laboratory Catalog main page](images/index.png)

## Laboratories

Each card on [`index.html`](index.html) links to a detail page under `pages/` with laboratory descriptions and equipment tables.

| # | Laboratory (TR) | English Name | Courses / Scope | Equipment | Page |
| :---: | :--- | :--- | :--- | :---: | :---: |
| 1 | Bilgisayar Programcılığı Laboratuvarı | Computer Programming Lab | Programming, CAD, CAM, computer-aided drafting | 1 | [`lab1.html`](pages/lab1.html) |
| 2 | Enerjisa Üretim Bilgisayar Laboratuvarı | Enerjisa Production PC Lab | CAD, CAM, computer-aided drafting | 1 | [`lab2.html`](pages/lab2.html) |
| 3 | Bilgisayar Laboratuvarı 2 | Computer Lab 2 | Programming, CAD, CAM, computer-aided drafting | 3 | [`lab3.html`](pages/lab3.html) |
| 4 | 3 Boyutlu Endüstriyel Tasarım Laboratuvarı | 3D Industrial Design Lab | 3D modeling and prototyping | 3 | [`lab4.html`](pages/lab4.html) |
| 5 | Alternatif Enerji Kaynakları Teknolojisi Laboratuvarı | Alternative Energy Sources Technology Lab | Alternative and renewable energy experiments | 6 | [`lab5.html`](pages/lab5.html) |
| 6 | Elektrik Laboratuvarı | Electrical Lab | Basic electricity, electronics, installations, electromechanical control, electrical machines | 8 | [`lab6.html`](pages/lab6.html) |
| 7 | Proje Uygulama Laboratuvarı | Project Application Lab | Electrical circuits, digital transformation, electives, student projects | 6 | [`lab7.html`](pages/lab7.html) |
| 8 | Enerjisa Üretim Elektronik ve Devre Laboratuvarı | Enerjisa Production Electronic & Circuit Lab | Measurement, Electronics I-II, Circuit Analysis I-II (29 stations, 58 students) | 6 | [`lab8.html`](pages/lab8.html) |
| 9 | Genişletilmiş Gerçeklik Laboratuvarı | Extended Reality Lab (XRlab) | AR, VR, XR, AI, business intelligence, machine learning | 8 | [`lab9.html`](pages/lab9.html) |
| 10 | İnşaat Laboratuvarı | Construction Lab | Applied construction technology training | 18 | [`lab10.html`](pages/lab10.html) |
| 11 | Kaynak Laboratuvarı | Welding Lab | Machine and metal technology welding | 7 | [`lab11.html`](pages/lab11.html) |
| 12 | Malzeme ve Ölçme Laboratuvarı | Materials & Metrology Lab | Measurement and control, materials technology, machining methods | 6 | [`lab12.html`](pages/lab12.html) |
| 13 | Talaşlı İmalat Laboratuvarı | Machining Lab | Conventional machining practice | 9 | [`lab13.html`](pages/lab13.html) |
| 14 | CNC Laboratuvarı | CNC Lab | CNC programming and machining | 5 | [`lab14.html`](pages/lab14.html) |
| 15 | Mekatronik Laboratuvarı | Mechatronics Lab | Electromechanical control, PLC automation, pneumatics, hydraulics | 10 | [`lab15.html`](pages/lab15.html) |

## Usage

The site uses only static HTML and CSS, so no build step or package installation is needed.

```bash
git clone https://github.com/Gorkem-Taha/mcbu-lab-catalog.git
cd mcbu-lab-catalog
```

Open [`index.html`](index.html) directly in a browser, or serve the folder locally:

```bash
python3 -m http.server 8000
```

## Repository Layout

```text
mcbu-lab-catalog/
├── index.html                  # Main catalog grid (15 laboratory cards)
├── pages/                      # Individual detail pages (lab1.html .. lab15.html)
├── images/                     # Logos, icons, and 15 lab photo folders (119 files total)
├── styles/
│   ├── variables.css           # Color palette, shadows, gradients, and spacing
│   ├── base.css                # Base reset and typography
│   ├── utilities.css           # Utility classes
│   ├── responsive.css          # Breakpoints at 768px and 480px
│   └── components/             # hero.css, cards.css, buttons.css, lab-details.css, footer.css
├── scripts/
│   └── generate_lab_pages.py   # Python script used during development to scaffold lab pages
└── LICENSE
```

[`scripts/generate_lab_pages.py`](scripts/generate_lab_pages.py) was used while building the catalog to generate repetitive detail pages from a Python template. It is not required to view or host the site.

## License

Licensed under the [MIT License](LICENSE).

Built for Manisa Celal Bayar University Technical Sciences Vocational School in association with [MCBU Extended Reality Lab (XRlab)](https://xrlab.mcbu.edu.tr/) by [Görkem Taha Çanakcı](https://github.com/Gorkem-Taha).

# QGIS Plugin Downloader

ერთი პროგრამა, რომელიც QGIS-ის ოფიციალური რეპოზიტორიიდან (`plugins.qgis.org`)
**ყველა ფლაგინს ერთ საქაღალდეში ჩამოწერს** — პროგრესის ჩვენებით და
**pause / resume / stop** ღილაკებით. ერთი და იგივე კოდი მუშაობს ორნაირად:
ცალკე პროგრამად და QGIS ფლაგინად.

თითო ფლაგინზე იწერება მისი **უახლესი სტაბილური** ვერსია (ZIP).

## ფაილები

| ფაილი | დანიშნულება |
|-------|-------------|
| `core.py` | ჩამოტვირთვის ლოგიკა (სია + QThread pause/resume/stop). GUI-ს გარეშე. |
| `qt.py` | Qt binding-ის shim: ჯერ **PyQt6**, თუ არ არის — PyQt5 (fallback). |
| `gui.py` | გასაზიარებელი Qt ვიჯეტი (ორივე რეჟიმი იყენებს). |
| `standalone.py` | ცალკე გაშვებადი პროგრამა. |
| `plugin.py` + `__init__.py` + `metadata.txt` | QGIS ფლაგინი. |

---

## 1. ცალკე პროგრამად

საჭიროა Python 3 და PyQt6:

```powershell
pip install PyQt6
python standalone.py
```

> PyQt5-იც მუშაობს — თუ PyQt6 არ არის, კოდი ავტომატურად PyQt5-ზე გადადის.

ან უბრალოდ ორმაგი დაწკაპუნებით `run.bat`-ზე.

პროგრამაში: აირჩიე საქაღალდე → „დაწყება". ნებისმიერ დროს — „პაუზა" /
„გაგრძელება" / „გაჩერება".

> **Resume თავიდან გაშვებისასაც:** უკვე ჩამოწერილი ფაილები გამოტოვდება,
> ამიტომ პროგრამის დახურვა-ხელახლა გაშვების შემდეგ ის იქიდან აგრძელებს,
> სადაც გაჩერდა.

---

## 2. QGIS ფლაგინად

QGIS-ის ფლაგინის საქაღალდის სახელი უნდა იყოს **დეფისების გარეშე**
(Python-ის პაკეტის წესი). ამიტომ დააკოპირე ეს ფაილები საქაღალდეში
`plugin_downloader` სახელით:

**Windows:**
```
%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins\plugin_downloader\
```

PowerShell-ით:
```powershell
$dst = "$env:APPDATA\QGIS\QGIS3\profiles\default\python\plugins\plugin_downloader"
New-Item -ItemType Directory -Force $dst
Copy-Item "C:\Users\K\qgis-plugin-downloader\*" $dst -Recurse -Force
```

შემდეg:
1. გაუშვი QGIS.
2. მენიუ **Plugins → Manage and Install Plugins → Installed**, ჩართე
   **Plugin Downloader**.
3. ტულბარზე / მენიუში „Plugins" გამოჩნდება ღილაკი
   „ყველა ფლაგინის ჩამოტვირთვა…".

QGIS-ში Qt-ის ცალკე დაყენება **არ** სჭირდება — QGIS-ს თან მოაქვს
(QGIS 3.x → PyQt5, QGIS 4 → PyQt6; `qt.py` shim ორივეს იჭერს).

---

## შენიშვნები

- QGIS ვერსია (მაგ. 3.34) ინტერფეისიდან იცვლება — რეპოზიტორია სწორედ ამ
  ვერსიასთან თავსებად ვერსიებს აბრუნებს.
- სულ ~3000+ ფლაგინია, ჯამური მოცულობა რამდენიმე GB-მდე შეიძლება იყოს.

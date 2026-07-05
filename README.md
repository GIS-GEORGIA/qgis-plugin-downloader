# QGIS Plugin Downloader

🌐 **Website / საიტი:** https://gis-georgia.github.io/qgis-plugin-downloader/

**Language:** [English](#english) · [ქართული](#ქართული)

One program that downloads **every QGIS plugin into a single folder** from the
official repository (`plugins.qgis.org`) — with progress display and
**pause / resume / stop**. The same code runs two ways: as a standalone app and
as a QGIS plugin. The UI opens in **English by default** and can be switched to
Georgian.

Each plugin is downloaded as its **latest stable** ZIP for the chosen QGIS
version.

---

## English

### Files

| File | Purpose |
|------|---------|
| `core.py` | Download logic (list + QThread with pause/resume/stop). No GUI. |
| `qt.py` | Qt binding shim: **PyQt6** first, PyQt5 fallback. |
| `i18n.py` | Translations (English default + Georgian). |
| `gui.py` | Shared Qt widget used by both modes. |
| `standalone.py` | Standalone runnable app. |
| `plugin.py` + `__init__.py` + `metadata.txt` | QGIS plugin. |

### 1. As a standalone app

Requires Python 3 and PyQt6:

```powershell
pip install PyQt6
python standalone.py
```

Or just double-click `run.bat`.

In the app: pick a folder → **Start**. Use **Pause / Resume / Stop** at any time.
Switch the interface language from the **Language** dropdown (top).

> **Resume across restarts too:** already-downloaded files are skipped, so
> closing and reopening the app continues where it left off. PyQt5 also works —
> if PyQt6 is missing, the code falls back to PyQt5 automatically.

### 2. As a QGIS plugin

A QGIS plugin folder name must have **no hyphens** (Python package rule). Copy
these files into a folder named `plugin_downloader`:

**Windows:**
```
%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins\plugin_downloader\
```

PowerShell:
```powershell
$dst = "$env:APPDATA\QGIS\QGIS3\profiles\default\python\plugins\plugin_downloader"
git clone https://github.com/GIS-GEORGIA/qgis-plugin-downloader $dst
```

Then:
1. Start QGIS.
2. **Plugins → Manage and Install Plugins → Installed**, enable
   **Plugin Downloader**.
3. A button "Download all plugins…" appears in the toolbar / Plugins menu.

No separate Qt install is needed in QGIS — it ships with it (QGIS 3.x → PyQt5,
QGIS 4 → PyQt6; the `qt.py` shim handles both).

### Notes

- The QGIS version (e.g. 3.34) is set from the UI — the repository returns
  versions compatible with exactly that version.
- There are ~3000+ plugins; the total size can reach several GB.

---

## ქართული

ერთი პროგრამა, რომელიც QGIS-ის ოფიციალური რეპოზიტორიიდან
(`plugins.qgis.org`) **ყველა ფლაგინს ერთ საქაღალდეში ჩამოწერს** — პროგრესის
ჩვენებით და **pause / resume / stop** ღილაკებით. ერთი და იგივე კოდი მუშაობს
ორნაირად: ცალკე პროგრამად და QGIS ფლაგინად. ინტერფეისი **default-ად
ინგლისურად** იხსნება და ქართულზე გადაირთვება.

თითო ფლაგინზე იწერება მისი **უახლესი სტაბილური** ვერსია (ZIP).

### ფაილები

| ფაილი | დანიშნულება |
|-------|-------------|
| `core.py` | ჩამოტვირთვის ლოგიკა (სია + QThread pause/resume/stop). GUI-ს გარეშე. |
| `qt.py` | Qt binding-ის shim: ჯერ **PyQt6**, თუ არ არის — PyQt5. |
| `i18n.py` | თარგმანები (ინგლისური default + ქართული). |
| `gui.py` | გასაზიარებელი Qt ვიჯეტი (ორივე რეჟიმი იყენებს). |
| `standalone.py` | ცალკე გაშვებადი პროგრამა. |
| `plugin.py` + `__init__.py` + `metadata.txt` | QGIS ფლაგინი. |

### 1. ცალკე პროგრამად

საჭიროა Python 3 და PyQt6:

```powershell
pip install PyQt6
python standalone.py
```

ან უბრალოდ ორმაგი დაწკაპუნებით `run.bat`-ზე.

პროგრამაში: აირჩიე საქაღალდე → **დაწყება**. ნებისმიერ დროს — **პაუზა /
გაგრძელება / გაჩერება**. ინტერფეისის ენა იცვლება ზედა **ენა** მენიუდან.

> **Resume თავიდან გაშვებისასაც:** უკვე ჩამოწერილი ფაილები გამოტოვდება,
> ამიტომ დახურვა-ხელახლა გაშვების შემდეგ იქიდან აგრძელებს, სადაც გაჩერდა.
> PyQt5-იც მუშაობს — თუ PyQt6 არ არის, ავტომატურად PyQt5-ზე გადადის.

### 2. QGIS ფლაგინად

QGIS ფლაგინის საქაღალდის სახელი უნდა იყოს **დეფისების გარეშე** (Python-ის
პაკეტის წესი). დააკოპირე ეს ფაილები საქაღალდეში `plugin_downloader`:

**Windows:**
```
%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins\plugin_downloader\
```

PowerShell:
```powershell
$dst = "$env:APPDATA\QGIS\QGIS3\profiles\default\python\plugins\plugin_downloader"
git clone https://github.com/GIS-GEORGIA/qgis-plugin-downloader $dst
```

შემდეგ:
1. გაუშვი QGIS.
2. **Plugins → Manage and Install Plugins → Installed**, ჩართე
   **Plugin Downloader**.
3. ტულბარზე / „Plugins" მენიუში გამოჩნდება ღილაკი
   „ყველა ფლაგინის ჩამოტვირთვა…".

QGIS-ში Qt-ის ცალკე დაყენება **არ** სჭირდება — თან მოაქვს (QGIS 3.x → PyQt5,
QGIS 4 → PyQt6; `qt.py` shim ორივეს იჭერს).

### შენიშვნები

- QGIS ვერსია (მაგ. 3.34) ინტერფეისიდან იცვლება — რეპოზიტორია სწორედ ამ
  ვერსიასთან თავსებად ვერსიებს აბრუნებს.
- სულ ~3000+ ფლაგინია, ჯამური მოცულობა რამდენიმე GB-მდე შეიძლება იყოს.

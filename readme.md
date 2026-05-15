🌃 Oraș Nocturn Low-Poly

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Ursina Engine](https://img.shields.io/badge/Ursina_Engine-Game_Dev-orange.svg)
![Panda3D](https://img.shields.io/badge/Powered_by-Panda3D-lightgrey.svg)

O mini-scenă 3D generată procedural, construită în **Python** cu ajutorul **Ursina Engine**. Proiectul redă atmosfera liniștită a unui oraș nocturn stilizat (low-poly), completat de lumini ambientale, felinare stradale și un sistem de cameră hibrid (auto-rotație cinematică + zbor liber stil RPG/Strategie).

![Vedere de ansamblu](media/oras%20intreg.png)

---

## 🎬 Prezentare Video & Galerie

### 🔄 Modul Cinematic (Auto-Rotație)
*La pornirea aplicației, camera survolează orașul automat, oferind o perspectivă de ansamblu.*

<video src="media/rotatie.mp4" width="100%" controls autoplay loop muted></video>

### 🚁 Zbor Liber (WASD + QE)
*Control total asupra camerei. Poți zbura printre clădiri și poți explora străzile îndeaproape.*

<video src="media/wasd+qe.mp4" width="100%" controls autoplay loop muted></video>

### 📸 Detalii și Iluminare
*Marginile sunt netezite datorită Anti-Aliasing-ului, iar luminile creează o atmosferă vibrantă.*

<p align="center">
  <img src="media/felinare.png" width="48%" alt="Detalii Felinar">
  <img src="media/ferestre.png" width="48%" alt="Ferestre luminate">
</p>

<p align="center">
  <strong>Detalii Felinare</strong> | <strong>Ferestre luminate</strong>
</p>

*O perspectivă aeriană alternativă asupra rețelei procedurale a orașului:*
<br>
<img src="media/oras%20intreg%20perspectiva%202.png" width="100%" alt="Perspectiva 2">

---

## ✨ Funcționalități Principale

* **Generare Procedurală:** La fiecare rulare a codului, clădirile au înălțimi, lățimi și dispuneri diferite ale ferestrelor. Niciun oraș nu arată identic cu celălalt.
* **Grafică Low-Poly & MSAA:** Performanță excelentă cu un aspect vizual curat (Anti-Aliasing activat nativ prin Panda3D).
* **Iluminare Custom:** `AmbientLight` pentru noapte și `PointLight` pentru o strălucire caldă în jurul felinarelor stradale.
* **Controale Hibride:** Rotație automată care se întrerupe instant la input-ul utilizatorului, transformându-se într-o cameră de zbor liber (noclip).

---

## 🎮 Controale (Stil Joc 3D)

Sistemul de cameră este inspirat din jocurile RTS/RPG, permițând mișcarea independentă de mouse, lăsând cursorul liber.

| Acțiune | Tastă / Mouse | Detalii |
| :--- | :--- | :--- |
| **Mișcare pe orizontală** | `W` `A` `S` `D` | Zbori în față, spate, stânga, dreapta în funcție de unde privești. |
| **Mișcare pe verticală** | `Q` / `E` | Cobori (Q) sau urci (E) în altitudine. |
| **Rotire Perspectivă** | **Ține Click Dreapta** + Mișcare Mouse | Te uiți în jur. |
| **Zoom In / Out** | `Rotiță Mouse` | Apropii sau depărtezi camera instant. |
| **Pauză / Reluare Rotație** | `SPACE` | Oprești sau pornești auto-rotația cinematică. |
| **Ieșire** | `ESC` | Închide aplicația imediat. |

---

## ⚙️ Performanță și Detalii Tehnice

Acest proiect nu este doar un simplu exercițiu vizual, ci integrează tehnici reale și decizii de optimizare întâlnite frecvent în dezvoltarea jocurilor video:

### 🖥️ Anti-Aliasing (MSAA)
Fără o procesare adecvată, marginile modelelor 3D (mai ales în stilul low-poly) au tendința să pară „zimțate” sau să arate ca niște scări (efectul de aliasing). Pentru a preveni acest lucru și a oferi orașului un aspect vizual premium, am apelat la funcțiile native din Panda3D:

```python
loadPrcFileData('', 'framebuffer-multisample 1')
loadPrcFileData('', 'multisamples 8') # Nivelul de antialiasing (poate fi 2, 4, 8 sau 16)
```

* **Claritate Mărită:** Această funcție activează **Multisample Anti-Aliasing (MSAA)**, o tehnică standard în gaming care netezește marginile geometriei, oferind acel aspect curat și „smooth”.
* **Echilibrul Performanței:** Orice îmbunătățire grafică vine cu un cost de procesare pentru placa video (GPU). În timp ce o valoare de `8` oferă o imagine perfectă, am lăsat posibilitatea configurării la `2` pentru a menține un număr ridicat de cadre pe secundă (FPS), făcând scena să ruleze impecabil chiar și pe laptopuri sau PC-uri mai vechi.

<p align="center">
  <img src="media/oras%200%20msaa.png" width="48%" alt="Vedere de ansamblu - MSAA Dezactivat">
  <img src="media/oras%2016%20msaa.png" width="48%" alt="Vedere de ansamblu - MSAA 16x">
  <br>
  <i>Stânga: Anti-Aliasing Dezactivat (0x) &nbsp;&nbsp;|&nbsp;&nbsp; Dreapta: Anti-Aliasing Activat (16x)</i>
</p>

Aceste comparații vizuale subliniază modul în care Anti-Aliasing-ul (MSAA) elimină marginile „zimțate” ale geometriei, contribuind la un aspect vizual final mult mai rafinat și curat, detaliu crucial pentru calitatea grafică a jocurilor video moderne.

<p align="center">
  <img src="media/oras%20upclose%200%20msaa.png" width="48%" alt="Apropiere detaliată - MSAA Dezactivat">
  <img src="media/oras%20upclose%2016%20msaa.png" width="48%" alt="Apropiere detaliată - MSAA 16x">
  <br>
  <i>Stânga: Detaliu fațadă Fără MSAA &nbsp;&nbsp;|&nbsp;&nbsp; Dreapta: Detaliu fațadă cu MSAA 16x</i>
</p>

---

## 🛠️ Instalare și Rulare

1. Asigură-te că ai **Python 3.8+** instalat.
2. Instalează Ursina Engine deschizând terminalul (CMD/PowerShell/Bash) și tastând:
   ```bash
   pip install ursina
   ```
3. Rulează scriptul:
   ```bash
   python main.py
   ```

---
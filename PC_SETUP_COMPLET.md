# 🖥️ SETUP COMPLET PENTRU PC - CALCULATOR ARME & DROGURI

## 📋 CE VEȚI AVEA DUPĂ INSTALARE
- ✅ Aplicația rulează 24/7 pe PC-ul vostru (GRATIS)
- ✅ Accesibilă din rețeaua locală și internet
- ✅ Calculatoare identice cu originalul
- ✅ Admin panel complet funcțional
- ✅ Bază de date MySQL permanentă

## 🚀 PAȘII DE INSTALARE

### PASUL 1: Descărcarea proiectului
1. În Replit: Meniu → "Download as ZIP"
2. Extrageți pe PC în: `C:\weapon_calculator`

### PASUL 2: Instalarea XAMPP
1. Descărcați de pe: https://www.apachefriends.org
2. Instalați (acceptați setările default)
3. Porniți XAMPP Control Panel
4. **START** pentru: Apache + MySQL

### PASUL 3: Crearea bazei de date
1. Accesați: http://localhost/phpmyadmin
2. Creați baza: `weapon_calculator`
3. **NU** creați tabele - aplicația le face automat

### PASUL 4: Instalarea Python
```cmd
# Verificați dacă aveți Python:
python --version

# Dacă nu aveți, descărcați de pe python.org (versiunea 3.8+)
```

### PASUL 5: Instalarea pachetelor
```cmd
# În Command Prompt în folder-ul aplicației:
cd C:\weapon_calculator
pip install Flask Flask-SQLAlchemy Werkzeug PyMySQL cryptography
```

### PASUL 6: Rularea aplicației
```cmd
# În folder-ul aplicației:
python main_local.py
```

**Veți vedea:**
```
=== APLICAȚIA CALCULATOR ARME ===
INFO:root:Database tables created
INFO:root:Default data initialized
* Running on http://127.0.0.1:5000
* Running on http://192.168.1.100:5000
```

### PASUL 7: Testarea aplicației
- **Local:** http://localhost:5000
- **Login admin:** `Linu` / `Linu`
- **Testați calculatoarele și admin panel-ul**

## 🌐 ACCESUL DIN INTERNET (24/7)

### A. Găsirea IP-ului PC
```cmd
ipconfig
# Notați "IPv4 Address" (ex: 192.168.1.100)
```

### B. Deschiderea portului în Windows
1. **Windows Firewall** → Advanced Settings
2. **Inbound Rules** → New Rule
3. **Port** → TCP → 5000 → Allow
4. Nume: "Weapon Calculator"

### C. Port Forwarding în router
1. Accesați routerul: http://192.168.1.1 (sau 192.168.0.1)
2. Căutați "Port Forwarding" sau "Virtual Server"
3. Adăugați regulă:
   - **External Port:** 5000
   - **Internal Port:** 5000
   - **Internal IP:** 192.168.1.100 (IP-ul PC-ului)
   - **Protocol:** TCP

### D. IP Public pentru acces extern
1. Accesați: whatismyip.com
2. Notați IP-ul public (ex: 85.120.30.45)
3. **Aplicația va fi accesibilă la:** http://85.120.30.45:5000

## 🔧 CONFIGURĂRI AVANSATE

### Pentru mai multă securitate:
```python
# În app_local.py, puteți schimba:
MYSQL_PASSWORD = "parolamea123"  # În loc de ""
```

### Pentru performanță mai bună:
- Folosiți SSD pentru PC
- Minim 4GB RAM
- Conexiune internet stabilă

## 🛠️ DEPANARE PROBLEME COMUNE

### "MySQL nu pornește"
- Verificați că portul 3306 nu e folosit
- Restart XAMPP ca Administrator

### "Aplicația nu pornește"
```cmd
# Verificați pachetele:
pip list | findstr Flask
```

### "Nu pot accesa din exterior"
- Verificați firewall-ul Windows
- Verificați setările routerului
- Testați cu: telnet IP_PUBLIC 5000

### "Baza de date se resetează"
- Normal la prima rulare
- Datele se păstrează după aceea

## 📱 ACCESUL DE PE TELEFON/TABLETĂ

Odată configurat port forwarding-ul:
- **Acasă:** http://192.168.1.100:5000
- **De oriunde:** http://IP_PUBLIC:5000

## 🔄 PORNIREA AUTOMATĂ CU WINDOWS

Creați fișier `start_calculator.bat`:
```batch
@echo off
cd C:\weapon_calculator
python main_local.py
pause
```

Puneți în Startup folder: `Win+R` → `shell:startup`

## 📊 MONITORIZARE

Pentru a vedea cine accesează aplicația:
- Verificați logurile în Command Prompt
- Urmăriți conexiunile în admin panel

---

**🎯 REZULTAT FINAL:**
Aplicația voastră va rula permanent pe PC, accesibilă 24/7 din întreaga lume, cu toate funcționalitățile complete, GRATIS!
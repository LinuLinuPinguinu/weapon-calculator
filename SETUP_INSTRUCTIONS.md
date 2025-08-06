# Instrucțiuni de configurare pentru PC cu XAMPP

## Pasul 1: Descărcarea fișierelor
1. Din Replit, accesați meniul și selectați "Download as ZIP"
2. Extrageți fișierele pe PC în folder-ul dorit (ex: `C:\weapon_calculator`)

## Pasul 2: Instalarea XAMPP
1. Descărcați XAMPP de pe: https://www.apachefriends.org
2. Instalați XAMPP (acceptați setările default)
3. Porniți XAMPP Control Panel
4. Start Apache și MySQL

## Pasul 3: Configurarea bazei de date
1. Accesați phpMyAdmin: http://localhost/phpmyadmin
2. Creați o bază de date nouă: `weapon_calculator`
3. Nu trebuie să creați tabele - aplicația le va crea automat

## Pasul 4: Instalarea Python și dependințelor
1. Instalați Python 3.11+ de pe python.org
2. Deschideți Command Prompt în folder-ul aplicației
3. Rulați: `pip install Flask Flask-SQLAlchemy Werkzeug PyMySQL cryptography`

## Pasul 5: Configurarea aplicației
1. Deschideți `app_local.py`
2. Modificați setările MySQL dacă e necesar:
   ```python
   MYSQL_USER = "root"        # Username MySQL din XAMPP
   MYSQL_PASSWORD = ""        # Parola MySQL (default goală)
   MYSQL_DATABASE = "weapon_calculator"
   ```

## Pasul 6: Rularea aplicației
1. În Command Prompt în folder-ul aplicației: `python main_local.py`
2. Veți vedea mesajele:
   ```
   === APLICAȚIA CALCULATOR ARME ===
   INFO:root:Database tables created
   INFO:root:Default data initialized
   * Running on http://127.0.0.1:5000
   ```
3. Accesați: http://localhost:5000
4. Login admin: Username: `Linu`, Parola: `Linu`

## Pasul 7: Accesul din rețea (optional)
1. Găsiți IP-ul PC-ului: `ipconfig` în cmd
2. Configurați router-ul pentru Port Forwarding pe portul 5000
3. Accesul va fi: http://YOUR_IP:5000

## Fișiere importante pentru PC:
- `main_local.py` - Fișierul principal de rulare
- `app_local.py` - Configurarea aplicației pentru MySQL
- `dependencies.txt` - Lista pachetelor necesare

## Depanare:
- Dacă MySQL nu pornește: Verificați că portul 3306 nu e folosit
- Dacă aplicația nu pornește: Verificați că toate pachetele sunt instalate
- Pentru acces extern: Verificați firewall-ul și router-ul
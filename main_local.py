# Fișier principal pentru rularea locală cu XAMPP
from app_local import app

if __name__ == "__main__":
    print("=== APLICAȚIA CALCULATOR ARME ===")
    print("Pornind serverul local...")
    print("Accesați: http://localhost:5000")
    print("Pentru acces extern: http://YOUR_IP:5000")
    print("Admin: Linu / Linu")
    print("================================")
    
    # Rularea cu host 0.0.0.0 pentru a permite accesul din rețea
    app.run(host="0.0.0.0", port=5000, debug=False)
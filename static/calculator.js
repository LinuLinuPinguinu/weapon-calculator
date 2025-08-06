// Calculator functionality
function showCalculator(type) {
    // Hide all calculators
    document.getElementById('calculator-arme').style.display = 'none';
    document.getElementById('calculator-droguri').style.display = 'none';
    
    // Remove active class from all buttons
    document.getElementById('btn-arme').classList.remove('active');
    document.getElementById('btn-droguri').classList.remove('active');
    
    // Show selected calculator and activate button
    if (type === 'arme') {
        document.getElementById('calculator-arme').style.display = 'flex';
        document.getElementById('btn-arme').classList.add('active');
    } else {
        document.getElementById('calculator-droguri').style.display = 'flex';
        document.getElementById('btn-droguri').classList.add('active');
    }
}

// Initialize calculator display
document.addEventListener('DOMContentLoaded', function() {
    showCalculator('arme'); // Show weapons calculator by default
});

// Weapons data - EXACT copy from original HTML  
let arme = {
    // Pistoale
    "Pistol": { 
        murdari: 13000, fixare: 1, cadre: 1, tevi: 1, mecanisme: 1,
        extended: { fixare: 1, otel: 1, arc: 5 },
        flashlight: { fixare: 1, otel: 1, bec: 1, lupa: 2 },
        suppressor: { fixare: 1, otel: 1, cauciuc: 3 }
    },
    "Pistol50": { 
        murdari: 52500, fixare: 3, cadre: 1, tevi: 1, mecanisme: 1,
        extended: { fixare: 2, otel: 1, arc: 5 },
        flashlight: { fixare: 1, otel: 1, bec: 1, lupa: 2 },
        suppressor: { fixare: 2, otel: 1, cauciuc: 3 }
    },
    "Pistol MK2": { 
        murdari: 32500, fixare: 3, cadre: 1, tevi: 1, mecanisme: 1,
        extended: { fixare: 3, otel: 1, arc: 5 },
        flashlight: { fixare: 1, otel: 1, bec: 1, lupa: 2 },
        suppressor: { fixare: 3, otel: 1, cauciuc: 3 },
        scope: { fixare: 1, otel: 1, lupa: 2 },
        compensator: { fixare: 1, otel: 1 }
    },
    "Machine Pistol (Tec)": { 
        murdari: 97500, fixare: 5, cadre: 1, tevi: 1, mecanisme: 1,
        extended: { fixare: 3, otel: 1, arc: 5 },
        suppressor: { fixare: 3, otel: 1, cauciuc: 3 }
    },
    "Double Action": { murdari: 130000, fixare: 9, cadre: 1, tevi: 1, mecanisme: 1 },
    "Vintage Pistol": { 
        murdari: 117000, fixare: 9, cadre: 1, tevi: 1, mecanisme: 1,
        extended: { fixare: 1, otel: 1, arc: 5 },
        suppressor: { fixare: 3, otel: 1, cauciuc: 3 }
    },
    "Ceramic Pistol": { 
        murdari: 45500, fixare: 4, cadre: 1, tevi: 1, mecanisme: 1,
        extended: { fixare: 1, otel: 1, arc: 5 },
        suppressor: { fixare: 3, otel: 1, cauciuc: 3 }
    },
    "Navy": { murdari: 195000, fixare: 15, cadre: 1, tevi: 1, mecanisme: 1 },
    "Revolver": { murdari: 182000, fixare: 15, cadre: 1, tevi: 1, mecanisme: 1 },
    
    // Assault
    "Micro SMG": { 
        murdari: 39000, fixare: 3, cadre: 1, tevi: 1, mecanisme: 1,
        extended: { fixare: 2, otel: 1, arc: 5 },
        flashlight: { fixare: 1, otel: 1, bec: 1 },
        suppressor: { fixare: 2, otel: 1, cauciuc: 3 },
        scope: { fixare: 1, otel: 1 }
    },
    "Sawnoff Shotgun": { murdari: 145000, fixare: 12, cadre: 1, tevi: 1, mecanisme: 1 },
    "Assault Rifle": { 
        murdari: 58500, fixare: 7, cadre: 1, tevi: 1, mecanisme: 1,
        extended: { fixare: 8, otel: 1, arc: 8 },
        flashlight: { fixare: 1, otel: 1, bec: 1, lupa: 2 },
        scope: { fixare: 2, otel: 1, bec: 1, lupa: 2 },
        grip: { cauciuc: 2 }
    },
    "Assault Rifle MK2": { 
        murdari: 65000, fixare: 10, cadre: 1, tevi: 1, mecanisme: 1,
        extended: { fixare: 8, otel: 1, arc: 8 },
        flashlight: { fixare: 1, otel: 1, bec: 1, lupa: 2 },
        scope: { fixare: 2, otel: 1, bec: 1, lupa: 2 },
        suppressor: { fixare: 2, otel: 1, cauciuc: 3 },
        grip: { cauciuc: 2 },
        holographic: { fixare: 2, otel: 1, bec: 1, lupa: 2 },
        largescope: { fixare: 2, otel: 1, bec: 1, lupa: 2 },
        muzzleflat: { fixare: 2, otel: 2 },
        muzzletactical: { fixare: 2, otel: 2 },
        muzzleend: { fixare: 2, otel: 2 },
        heavymuzzle: { fixare: 2, otel: 2 },
        slantedmuzzle: { fixare: 2, otel: 2 },
        splitendmuzzle: { fixare: 2, otel: 2 },
        heavybarrel: { fixare: 2, otel: 2 }
    },
    "Compact Rifle": { 
        murdari: 117000, fixare: 12, cadre: 1, tevi: 1, mecanisme: 1,
        extended: { fixare: 8, otel: 1, arc: 8 }
    },
    "Gusenberg": { murdari: 162500, fixare: 13, cadre: 1, tevi: 1, mecanisme: 1 },
    "MG": { 
        murdari: 390000, fixare: 15,
        extended: { fixare: 5, otel: 1, arc: 10 },
        scope: { fixare: 1, otel: 1, lupa: 2 }
    }
};

function calculeazaArme() {
    const a = arme[document.getElementById("arma").value];
    const n = parseInt(document.getElementById("numarArme").value) || 1;
    const po = parseFloat(document.getElementById("pretOtel").value) || 0;
    const pc = parseFloat(document.getElementById("procentMurdari").value) || 0;
    const full = document.getElementById("fullWeapon").checked;

    let fix = (a.fixare || 0) * n;
    let cadre = (a.cadre || 0) * n;
    let tevi = (a.tevi || 0) * n;
    let mecan = (a.mecanisme || 0) * n;
    let arc = 0, cau = 0, ot = 0;

    if (full) {
        if (a.extended) {
            arc += (a.extended.arc || 0) * n;
            fix += (a.extended.fixare || 0) * n;
            ot += (a.extended.otel || 0) * n;
        }
        if (a.suppressor) {
            cau += (a.suppressor.cauciuc || 0) * n;
            fix += (a.suppressor.fixare || 0) * n;
            ot += (a.suppressor.otel || 0) * n;
        }
    }

    const otelTotal = fix * 2 + cadre + tevi + mecan + ot;
    const costMurd = a.murdari * n;
    const costCurat = costMurd * (1 - pc / 100);
    const costTot = otelTotal * po + arc * 1500 + cau * 3090 + costCurat;

    document.getElementById("totalFixare").textContent = fix;
    document.getElementById("totalCadre").textContent = cadre;
    document.getElementById("totalTevi").textContent = tevi;
    document.getElementById("totalMecanisme").textContent = mecan;
    document.getElementById("totalArc").textContent = arc;
    document.getElementById("totalCauciuc").textContent = cau;
    document.getElementById("totalOtel").textContent = otelTotal;
    document.getElementById("costMurdari").textContent = costMurd.toLocaleString();
    document.getElementById("afisPretOtel").textContent = (otelTotal * po).toLocaleString();
    document.getElementById("costCurati").textContent = Math.round(costCurat).toLocaleString();
    document.getElementById("costTotal").textContent = Math.round(costTot).toLocaleString();
}

function calculeazaDroguri() {
    const coca = parseInt(document.getElementById("cocaCount").value);
    const batchSize = 100;

    const amoniacPret = 4500;
    const sodiuPret = 4500;
    const plicPret = 150;
    const cocaPretLivrare = 4900;
    const crackPretLivrare = 3170;
    const apaPret = 20;
    const brichetaPret = 150;

    const nrBatchuri = coca / batchSize;

    const totalAmoniac = nrBatchuri * 25;
    const totalSodiu = nrBatchuri * 25;
    const totalFrunze = nrBatchuri * 300;
    const totalPlicuri = coca;

    const costMateriiCoca = (totalAmoniac * amoniacPret) + (totalSodiu * sodiuPret) + (totalPlicuri * plicPret);
    const castigMurdarCoca = coca * cocaPretLivrare;

    const crack = coca * 2;
    const totalApa = crack;
    const totalBrichete = crack / 2;
    const costMateriiCrack = (totalApa * apaPret) + (totalBrichete * brichetaPret);
    const castigMurdarCrack = crack * crackPretLivrare;

    document.getElementById("output").innerHTML = `
        <h2>Rezultate:</h2>
        <b>🔹 Coca:</b><br>
        - Amoniac: ${totalAmoniac} bucăți<br>
        - Sodiu: ${totalSodiu} bucăți<br>
        - Frunze: ${totalFrunze} bucăți<br>
        - Plicuri: ${totalPlicuri} bucăți<br>
        - Cost total coca: <b>${costMateriiCoca.toLocaleString()} $</b><br>
        - Câștig murdar coca: <b>${castigMurdarCoca.toLocaleString()} $</b><br><br>

        <b>🔹 Crack:</b><br>
        - Crack produs: ${crack} bucăți<br>
        - Apă: ${totalApa} bucăți<br>
        - Brichete: ${totalBrichete} bucăți<br>
        - Cost total crack: <b>${costMateriiCrack.toLocaleString()} $</b><br>
        - Câștig murdar crack: <b>${castigMurdarCrack.toLocaleString()} $</b>
    `;
}

// Admin functions for quick actions in calculator
async function generateQuickKey() {
    try {
        const response = await fetch('/admin/generate_key', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
            }
        });
        
        if (response.ok) {
            // Get the newly generated key
            const keyResponse = await fetch('/get_key');
            const keyData = await keyResponse.json();
            
            if (keyData.key) {
                document.getElementById('generatedKey').textContent = keyData.key;
                document.getElementById('quickKeyResult').style.display = 'block';
                hideOtherResults('quickKeyResult');
            }
        }
    } catch (error) {
        console.error('Error generating key:', error);
        alert('Eroare la generarea cheii.');
    }
}

async function showUsersList() {
    try {
        const response = await fetch('/admin/quick_users');
        const data = await response.json();
        
        let usersHtml = '<ul>';
        for (const [username, info] of Object.entries(data.users)) {
            const adminBadge = data.admin_users.includes(username) ? ' (Admin)' : '';
            usersHtml += `<li><strong>${username}</strong>${adminBadge} - ${info.created_at}</li>`;
        }
        usersHtml += '</ul>';
        
        document.getElementById('usersContent').innerHTML = usersHtml;
        document.getElementById('quickUsersList').style.display = 'block';
        hideOtherResults('quickUsersList');
        
    } catch (error) {
        console.error('Error fetching users:', error);
        alert('Eroare la încărcarea utilizatorilor.');
    }
}

async function showKeysList() {
    try {
        const response = await fetch('/admin/quick_keys');
        const data = await response.json();
        
        let keysHtml = '<ul>';
        for (const [key, info] of Object.entries(data.keys)) {
            const status = info.used ? `Folosită de ${info.used_by}` : 'Disponibilă';
            const statusClass = info.used ? 'style="color: #ff6666;"' : 'style="color: #66ff66;"';
            keysHtml += `<li><code>${key}</code> - <span ${statusClass}>${status}</span></li>`;
        }
        keysHtml += '</ul>';
        
        document.getElementById('keysContent').innerHTML = keysHtml;
        document.getElementById('quickKeysList').style.display = 'block';
        hideOtherResults('quickKeysList');
        
    } catch (error) {
        console.error('Error fetching keys:', error);
        alert('Eroare la încărcarea cheilor.');
    }
}

function hideOtherResults(currentResult) {
    const results = ['quickKeyResult', 'quickUsersList', 'quickKeysList'];
    results.forEach(result => {
        if (result !== currentResult) {
            document.getElementById(result).style.display = 'none';
        }
    });
}

function copyToClipboard() {
    const key = document.getElementById('generatedKey').textContent;
    navigator.clipboard.writeText(key).then(() => {
        const copyBtn = document.querySelector('.btn-copy');
        const originalText = copyBtn.textContent;
        copyBtn.textContent = 'Copiat!';
        copyBtn.style.background = '#28a745';
        
        setTimeout(() => {
            copyBtn.textContent = originalText;
            copyBtn.style.background = '';
        }, 2000);
    });
}

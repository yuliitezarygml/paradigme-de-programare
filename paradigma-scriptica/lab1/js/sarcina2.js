// Lucrarea de laborator 1 - Paradigma scriptica (JavaScript)
// Sarcina 2


// ============================================================
// 1. Ghiceste numarul aleator intre 1 si 100
// ============================================================
let numarSecret = Math.floor(Math.random() * 100) + 1;
let incercari = 0;

document.getElementById("btn-ghiceste").addEventListener("click", function () {
    const camp = document.getElementById("ghiceste-numar");
    const numar = Number(camp.value);
    const rezultat = document.getElementById("rez-ghiceste");

    if (camp.value === "" || numar < 1 || numar > 100) {
        rezultat.textContent = "Introdu un număr de la 1 la 100.";
        return;
    }

    incercari++;
    if (numar < numarSecret) {
        rezultat.textContent = numar + " → mai mare ⬆";
    } else if (numar > numarSecret) {
        rezultat.textContent = numar + " → mai mic ⬇";
    } else {
        rezultat.textContent = "🎉 Ai ghicit! Numărul era " + numarSecret +
                               ". Încercări: " + incercari;
    }
    camp.value = "";
    camp.focus();
});

document.getElementById("btn-joc-nou").addEventListener("click", function () {
    numarSecret = Math.floor(Math.random() * 100) + 1;
    incercari = 0;
    document.getElementById("rez-ghiceste").textContent = "Am ales un număr nou. Ghicește!";
});


// ============================================================
// 2. Numara click-urile pe un buton (in timp real)
// ============================================================
let clickuri = 0;

document.getElementById("btn-click").addEventListener("click", function () {
    clickuri++;
    document.getElementById("contor").textContent = clickuri;
});


// ============================================================
// 3. Sistem de notite + 4. buton de stergere pentru fiecare nota
// ============================================================
function adaugaNota() {
    const camp = document.getElementById("text-nota");
    const text = camp.value.trim();
    if (text === "") return;

    const nota = document.createElement("li");

    const span = document.createElement("span");
    span.textContent = text;

    const butonSterge = document.createElement("button");
    butonSterge.textContent = "Șterge";
    butonSterge.className = "rosu";
    butonSterge.addEventListener("click", function () {
        nota.remove();                       // stergem doar aceasta nota
    });

    nota.appendChild(span);
    nota.appendChild(butonSterge);
    document.getElementById("lista-notite").appendChild(nota);
    camp.value = "";
}

document.getElementById("btn-adauga-nota").addEventListener("click", adaugaNota);
document.getElementById("text-nota").addEventListener("keydown", function (e) {
    if (e.key === "Enter") adaugaNota();
});


// ============================================================
// 5. Timer cu pornire, pauza si resetare (setInterval / clearInterval)
// ============================================================
let zecimi = 0;            // timpul trecut, in zecimi de secunda
let intervalTimer = null;  // null = timerul este oprit

function afiseazaTimer() {
    const minute = Math.floor(zecimi / 600);
    const sec = Math.floor(zecimi / 10) % 60;
    const z = zecimi % 10;
    document.getElementById("timer").textContent =
        String(minute).padStart(2, "0") + ":" + String(sec).padStart(2, "0") + "." + z;
}

document.getElementById("btn-timer-start").addEventListener("click", function () {
    if (intervalTimer !== null) return;      // merge deja, nu pornim a doua oara
    intervalTimer = setInterval(function () {
        zecimi++;
        afiseazaTimer();
    }, 100);
});

document.getElementById("btn-timer-pauza").addEventListener("click", function () {
    clearInterval(intervalTimer);            // oprim, dar pastram timpul
    intervalTimer = null;
});

document.getElementById("btn-timer-reset").addEventListener("click", function () {
    clearInterval(intervalTimer);
    intervalTimer = null;
    zecimi = 0;
    afiseazaTimer();
});


// ============================================================
// 6. Dark mode + 7. salvarea temei in localStorage
// ============================================================
// localStorage pastreaza date in browser si dupa reincarcarea paginii.
function aplicaTema(tema) {
    const buton = document.getElementById("btn-tema");
    if (tema === "dark") {
        document.body.classList.add("dark");     // CSS-ul schimba fundalul si textul
        buton.textContent = "☀️ Mod luminos";
    } else {
        document.body.classList.remove("dark");
        buton.textContent = "🌙 Mod întunecat";
    }
}

document.getElementById("btn-tema").addEventListener("click", function () {
    let temaNoua = "dark";
    if (document.body.classList.contains("dark")) {
        temaNoua = "light";
    }
    aplicaTema(temaNoua);
    localStorage.setItem("tema", temaNoua);       // salvam alegerea
});

// La incarcarea paginii aplicam tema salvata (daca exista)
aplicaTema(localStorage.getItem("tema"));


// ============================================================
// 8. To-do list: adaugare, bifare, stergere + salvare in localStorage
// ============================================================
// Fiecare sarcina este un obiect: { text: "...", gata: true/false }
// In localStorage se pot pune doar texte, de aceea folosim JSON.stringify / JSON.parse.
let sarcini = JSON.parse(localStorage.getItem("sarcini")) || [];

function salveazaSarcinile() {
    localStorage.setItem("sarcini", JSON.stringify(sarcini));
}

// Deseneaza din nou toata lista dupa fiecare schimbare
function afiseazaSarcinile() {
    const lista = document.getElementById("lista-sarcini");
    lista.innerHTML = "";

    sarcini.forEach(function (sarcina, pozitie) {
        const element = document.createElement("li");

        const bifa = document.createElement("input");
        bifa.type = "checkbox";
        bifa.checked = sarcina.gata;
        bifa.addEventListener("change", function () {
            sarcini[pozitie].gata = bifa.checked;
            salveazaSarcinile();
            afiseazaSarcinile();
        });

        const text = document.createElement("span");
        text.textContent = sarcina.text;
        if (sarcina.gata) text.className = "bifat";

        const butonSterge = document.createElement("button");
        butonSterge.textContent = "Șterge";
        butonSterge.className = "rosu";
        butonSterge.addEventListener("click", function () {
            sarcini.splice(pozitie, 1);           // scoatem sarcina din lista
            salveazaSarcinile();
            afiseazaSarcinile();
        });

        element.appendChild(bifa);
        element.appendChild(text);
        element.appendChild(butonSterge);
        lista.appendChild(element);
    });
}

function adaugaSarcina() {
    const camp = document.getElementById("text-sarcina");
    const text = camp.value.trim();
    if (text === "") return;
    sarcini.push({ text: text, gata: false });
    salveazaSarcinile();
    afiseazaSarcinile();
    camp.value = "";
}

document.getElementById("btn-adauga-sarcina").addEventListener("click", adaugaSarcina);
document.getElementById("text-sarcina").addEventListener("keydown", function (e) {
    if (e.key === "Enter") adaugaSarcina();
});

afiseazaSarcinile();   // la incarcare aratam sarcinile salvate


// ============================================================
// 9. Vremea cu fetch() de la API-ul public Open-Meteo
// ============================================================
const descrieriVreme = {
    0: "senin", 1: "predominant senin", 2: "parțial înnorat", 3: "înnorat",
    45: "ceață", 48: "ceață", 51: "burniță", 53: "burniță", 55: "burniță",
    61: "ploaie slabă", 63: "ploaie", 65: "ploaie puternică",
    71: "ninsoare slabă", 73: "ninsoare", 75: "ninsoare puternică", 77: "grăunțe de zăpadă",
    80: "averse", 81: "averse", 82: "averse puternice", 95: "furtună"
};

// "async" = functia poate astepta (await) raspunsul de la server
async function aflaVremea() {
    const nume = document.getElementById("oras").value.trim();
    const rezultat = document.getElementById("rez-vremea");
    rezultat.textContent = "Se încarcă...";

    try {
        // Pasul 1: gasim coordonatele orasului
        const raspunsOras = await fetch(
            "https://geocoding-api.open-meteo.com/v1/search?count=10&language=en&name=" +
            encodeURIComponent(nume));
        const dateOras = await raspunsOras.json();
        if (!dateOras.results) {
            rezultat.textContent = "Orașul nu a fost găsit.";
            return;
        }
        // API-ul pune primul cel mai mare oras (ex: "Balti" -> Baltimore),
        // de aceea preferam orasul din Moldova, daca exista.
        let oras = dateOras.results[0];
        for (const o of dateOras.results) {
            if (o.country_code === "MD") { oras = o; break; }
        }

        // Pasul 2: cerem vremea pentru aceste coordonate
        const raspunsVreme = await fetch(
            "https://api.open-meteo.com/v1/forecast?latitude=" + oras.latitude +
            "&longitude=" + oras.longitude +
            "&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code&timezone=auto");
        const vremea = (await raspunsVreme.json()).current;

        rezultat.innerHTML =
            oras.name + ", " + oras.country + "<br>" +
            "🌡 Temperatura: " + vremea.temperature_2m + " °C<br>" +
            "☁️ Cerul: " + (descrieriVreme[vremea.weather_code] || "cod " + vremea.weather_code) + "<br>" +
            "💧 Umiditatea: " + vremea.relative_humidity_2m + " %<br>" +
            "💨 Vântul: " + vremea.wind_speed_10m + " km/h";
    } catch (eroare) {
        rezultat.textContent = "Eroare: nu am putut lua datele (verifică internetul).";
    }
}

document.getElementById("btn-vremea").addEventListener("click", aflaVremea);


// ============================================================
// 10. Functie asincrona care citeste un fisier JSON local si face un tabel
// ============================================================
function construiesteTabel(date) {
    if (!Array.isArray(date) || date.length === 0) {
        document.getElementById("mesaj-json").textContent = "Fișierul trebuie să conțină o listă de obiecte.";
        return;
    }
    const coloane = Object.keys(date[0]);      // numele coloanelor = cheile primului obiect

    let html = "<table><tr>";
    for (const coloana of coloane) {
        html += "<th>" + coloana + "</th>";
    }
    html += "</tr>";
    for (const rand of date) {
        html += "<tr>";
        for (const coloana of coloane) {
            html += "<td>" + rand[coloana] + "</td>";
        }
        html += "</tr>";
    }
    html += "</table>";

    document.getElementById("tabel-json").innerHTML = html;
    document.getElementById("mesaj-json").textContent = "Rânduri citite: " + date.length;
}

// Varianta 1: citim fisierul date.json de langa pagina, cu fetch()
async function incarcaJSON() {
    try {
        const raspuns = await fetch("date.json");
        const date = await raspuns.json();
        construiesteTabel(date);
    } catch (eroare) {
        // Cand pagina e deschisa direct ca fisier (file://), browserul blocheaza fetch().
        document.getElementById("mesaj-json").textContent =
            "Browserul nu permite fetch() din file://. Pornește un server " +
            "(python3 -m http.server) sau alege fișierul mai sus.";
    }
}

// Varianta 2: utilizatorul alege fisierul JSON de pe calculator
async function citesteFisierAles(eveniment) {
    const fisier = eveniment.target.files[0];
    if (!fisier) return;
    try {
        const text = await fisier.text();
        construiesteTabel(JSON.parse(text));
    } catch (eroare) {
        document.getElementById("mesaj-json").textContent = "Fișierul nu este un JSON corect.";
    }
}

document.getElementById("btn-json").addEventListener("click", incarcaJSON);
document.getElementById("fisier-json").addEventListener("change", citesteFisierAles);

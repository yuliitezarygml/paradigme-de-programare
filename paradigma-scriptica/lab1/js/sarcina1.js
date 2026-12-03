// Lucrarea de laborator 1 - Paradigma scriptica (JavaScript)
// Sarcina 1
//
// Paradigma scriptica: scriptul "insufleteste" pagina HTML.
//   - gasim elementele paginii:     document.getElementById("id")
//   - ascultam evenimente:          element.addEventListener("click", functie)
//   - schimbam pagina din script:   element.textContent = "...", element.style....
//   - rulam ceva periodic:          setInterval(functie, milisecunde)


// ============================================================
// 1. Citeste doua numere cu prompt() si afiseaza suma
// ============================================================
document.getElementById("btn-suma").addEventListener("click", function () {
    const a = parseFloat(prompt("Primul număr:"));
    const b = parseFloat(prompt("Al doilea număr:"));
    const rezultat = document.getElementById("rez-suma");

    if (isNaN(a) || isNaN(b)) {
        rezultat.textContent = "Trebuie să introduci numere!";
        return;
    }
    rezultat.textContent = a + " + " + b + " = " + (a + b);
});


// ============================================================
// 2. Factorialul unui numar introdus de utilizator
// ============================================================
function factorial(n) {
    let produs = 1;
    for (let i = 2; i <= n; i++) {
        produs = produs * i;
    }
    return produs;
}

document.getElementById("btn-factorial").addEventListener("click", function () {
    const text = prompt("Numărul (întreg, de la 0 la 170):");
    if (text === null) return;           // utilizatorul a apasat "Cancel"
    const n = Number(text);
    const rezultat = document.getElementById("rez-factorial");

    if (text.trim() === "" || !Number.isInteger(n) || n < 0 || n > 170) {
        rezultat.textContent = "Introdu un număr întreg de la 0 la 170.";
        return;
    }
    rezultat.textContent = n + "! = " + factorial(n);
});


// ============================================================
// 3. Numara vocalele dintr-un text
// ============================================================
function numaraVocale(text) {
    const vocale = "aeiouăâî";
    let numar = 0;
    for (const litera of text.toLowerCase()) {
        if (vocale.includes(litera)) {
            numar++;
        }
    }
    return numar;
}

document.getElementById("btn-vocale").addEventListener("click", function () {
    const text = prompt("Scrie un text:");
    if (text === null) return;           // utilizatorul a apasat "Cancel"
    document.getElementById("rez-vocale").textContent =
        "„" + text + "” are " + numaraVocale(text) + " vocale.";
});


// ============================================================
// 4. Buton care schimba fundalul paginii la o culoare aleatoare
// ============================================================
function numarAleator(maxim) {
    return Math.floor(Math.random() * (maxim + 1));   // de la 0 la maxim
}

document.getElementById("btn-culoare").addEventListener("click", function () {
    const culoare = "rgb(" + numarAleator(255) + ", " + numarAleator(255) + ", " + numarAleator(255) + ")";
    document.body.style.background = culoare;
    document.getElementById("rez-culoare").textContent = "Culoarea nouă: " + culoare;
});


// ============================================================
// 5. Cronometru care porneste automat
// ============================================================
let secunde = 0;

setInterval(function () {
    secunde++;
    document.getElementById("cronometru").textContent = secunde;
}, 1000);   // 1000 ms = 1 secunda


// ============================================================
// 6. Lista <ul> + buton care adauga un element nou
// ============================================================
function adaugaElement() {
    const camp = document.getElementById("text-element");
    const text = camp.value.trim();
    if (text === "") {
        alert("Scrie mai întâi un text.");
        return;
    }
    const element = document.createElement("li");   // cream <li>
    element.textContent = text;
    document.getElementById("lista").appendChild(element);   // il punem in <ul>
    camp.value = "";
}

document.getElementById("btn-adauga-element").addEventListener("click", adaugaElement);

// Bonus: adaugam si cand se apasa Enter in camp
document.getElementById("text-element").addEventListener("keydown", function (eveniment) {
    if (eveniment.key === "Enter") adaugaElement();
});


// ============================================================
// 7. Ascunde / afiseaza un paragraf
// ============================================================
document.getElementById("btn-ascunde").addEventListener("click", function () {
    const paragraf = document.getElementById("paragraf");
    if (paragraf.style.display === "none") {
        paragraf.style.display = "block";
        this.textContent = "Ascunde";
    } else {
        paragraf.style.display = "none";
        this.textContent = "Afișează";
    }
});


// ============================================================
// 8. La trecerea mouse-ului schimba culoarea textului
// ============================================================
const hoverText = document.getElementById("hover-text");

hoverText.addEventListener("mouseover", function () {
    hoverText.style.color = "crimson";          // mouse-ul a intrat
});

hoverText.addEventListener("mouseout", function () {
    hoverText.style.color = "";                 // mouse-ul a iesit -> culoarea initiala
});


// ============================================================
// 9. Slider de imagini - schimba poza la fiecare 3 secunde
// ============================================================
const imagini = ["imagini/1.svg", "imagini/2.svg", "imagini/3.svg", "imagini/4.svg"];
let pozaCurenta = 0;

setInterval(function () {
    pozaCurenta++;
    if (pozaCurenta === imagini.length) {
        pozaCurenta = 0;                         // dupa ultima poza revenim la prima
    }
    document.getElementById("slider-imagine").src = imagini[pozaCurenta];
    document.getElementById("slider-numar").textContent = (pozaCurenta + 1) + " / " + imagini.length;
}, 3000);   // 3000 ms = 3 secunde


// ============================================================
// 10. Calculator cu +, -, ×, ÷
// ============================================================
// Tinem minte: primul numar, operatia aleasa si numarul scris acum pe ecran.
const ecran = document.getElementById("ecran");
let primulNumar = null;
let operatie = null;
let numarNou = true;      // true = urmatoarea cifra incepe un numar nou

// Rotunjim, ca 0.1 + 0.2 sa dea 0.3, nu 0.30000000000000004
function rotunjeste(x) {
    return parseFloat(x.toFixed(10));
}

function calculeaza(a, b, op) {
    if (isNaN(a) || isNaN(b)) return "Eroare";
    if (op === "+") return rotunjeste(a + b);
    if (op === "-") return rotunjeste(a - b);
    if (op === "×") return rotunjeste(a * b);
    if (op === "÷") {
        if (b === 0) return "Eroare";            // nu se imparte la 0
        return rotunjeste(a / b);
    }
}

function apasaTasta(tasta) {
    if (tasta >= "0" && tasta <= "9" || tasta === ".") {
        // o cifra sau punctul zecimal
        if (numarNou) {
            ecran.value = (tasta === ".") ? "0." : tasta;
            numarNou = false;
        } else if (!(tasta === "." && ecran.value.includes("."))) {
            ecran.value = ecran.value + tasta;
        }
    } else if (tasta === "+" || tasta === "-" || tasta === "×" || tasta === "÷") {
        // o operatie: daca era deja una, o calculam mai intai
        if (operatie !== null && !numarNou) {
            ecran.value = calculeaza(primulNumar, parseFloat(ecran.value), operatie);
        }
        primulNumar = parseFloat(ecran.value);
        operatie = tasta;
        numarNou = true;
    } else if (tasta === "=") {
        if (operatie !== null) {
            ecran.value = calculeaza(primulNumar, parseFloat(ecran.value), operatie);
            operatie = null;
            numarNou = true;
        }
    } else {
        // C - stergem tot
        ecran.value = "0";
        primulNumar = null;
        operatie = null;
        numarNou = true;
    }
}

// Un singur "ascultator" pentru toate butoanele calculatorului:
// aflam ce buton s-a apasat dupa textul de pe el.
const butoaneCalculator = document.querySelectorAll(".taste button");
for (const buton of butoaneCalculator) {
    buton.addEventListener("click", function () {
        apasaTasta(buton.textContent.charAt(0));
    });
}

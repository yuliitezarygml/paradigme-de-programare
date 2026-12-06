// Lucrarea de laborator 1 - Paradigma scriptica (JavaScript)
// Sarcina 1
//
// Cum este facut tot fisierul:
//   - in pagina HTML fiecare buton spune ce functie porneste:
//         <button onclick="calculeazaSuma()">
//   - functia gaseste un element al paginii dupa id si ii schimba continutul
//
// Tot ce trebuie sa stii din JavaScript pentru acest fisier:
//   let x = 5;                          o variabila
//   function nume() { ... }             o functie
//   if (conditie) { ... } else { ... }  "daca ... altfel ..."
//   for (let i = 0; i < n; i++) { ... } repeta de n ori (i = 0, 1, ..., n - 1)
//   ===   !==                           "este egal cu", "nu este egal cu"
//   ||                                  "sau"
//   "a" + "b"                           lipim doua texte -> "ab"
//   prompt("...")                       fereastra in care utilizatorul scrie un text
//   Number("12")                        transforma textul in numar
//   isNaN(x)                            adevarat daca x NU este numar
//   Math.random()                       numar aleator intre 0 si 1
//   Math.floor(x)                       taie partea zecimala: 3.7 -> 3
//   document.getElementById("id")       gaseste elementul din pagina cu acest id
//   element.textContent = "..."         schimba textul din element
//   element.innerHTML = "..."           schimba continutul HTML din element
//   element.value                       textul scris intr-un camp <input>
//   element.style.color = "red"         schimba stilul (CSS) elementului
//   setInterval(functie, 1000)          porneste functia la fiecare 1000 ms (1 secunda)


// ============================================================
// 1. Citeste doua numere cu prompt() si afiseaza suma lor
// ============================================================
function calculeazaSuma() {
    let a = Number(prompt("Primul număr:"));
    let b = Number(prompt("Al doilea număr:"));
    let rezultat = document.getElementById("rez-suma");

    if (isNaN(a) || isNaN(b)) {
        rezultat.textContent = "Trebuie să introduci numere!";
        return;
    }
    rezultat.textContent = a + " + " + b + " = " + (a + b);
}


// ============================================================
// 2. Calculeaza factorialul unui numar introdus de utilizator
// ============================================================
// n! = 1 * 2 * 3 * ... * n
function calculeazaFactorial() {
    let n = Number(prompt("Numărul:"));
    let rezultat = document.getElementById("rez-factorial");

    if (isNaN(n) || n < 0) {
        rezultat.textContent = "Introdu un număr întreg pozitiv.";
        return;
    }
    let produs = 1;
    for (let i = 2; i <= n; i++) {
        produs = produs * i;
    }
    rezultat.textContent = n + "! = " + produs;
}


// ============================================================
// 3. Numara cate vocale contine un text introdus de la tastatura
// ============================================================
// Luam pe rand fiecare litera si verificam daca se gaseste printre vocale.
function numaraVocale() {
    let text = prompt("Scrie un text:");
    if (text === null) {
        return;                     // utilizatorul a apasat "Cancel"
    }
    let vocale = "aeiouăâîAEIOUĂÂÎ";
    let numar = 0;
    for (let i = 0; i < text.length; i++) {
        if (vocale.includes(text[i])) {
            numar = numar + 1;
        }
    }
    document.getElementById("rez-vocale").textContent =
        "„" + text + "” are " + numar + " vocale.";
}


// ============================================================
// 4. Buton care schimba fundalul paginii la o culoare aleatoare
// ============================================================
// O culoare = cat rosu, cat verde si cat albastru are (fiecare de la 0 la 255).
function schimbaCuloarea() {
    let rosu = Math.floor(Math.random() * 256);
    let verde = Math.floor(Math.random() * 256);
    let albastru = Math.floor(Math.random() * 256);
    let culoare = "rgb(" + rosu + ", " + verde + ", " + albastru + ")";

    document.body.style.background = culoare;
    document.getElementById("rez-culoare").textContent = "Culoarea nouă: " + culoare;
}


// ============================================================
// 5. Cronometru care porneste automat si afiseaza secundele trecute
// ============================================================
let secunde = 0;

function numaraSecunda() {
    secunde = secunde + 1;
    document.getElementById("cronometru").textContent = secunde;
}

setInterval(numaraSecunda, 1000);   // porneste singur: la fiecare 1000 ms = 1 secunda


// ============================================================
// 6. Lista <ul> + buton care adauga un element nou cu textul utilizatorului
// ============================================================
function adaugaElement() {
    let camp = document.getElementById("text-element");
    let lista = document.getElementById("lista");

    if (camp.value === "") {
        return;                     // nu adaugam un element gol
    }
    lista.innerHTML = lista.innerHTML + "<li>" + camp.value + "</li>";
    camp.value = "";                // golim campul pentru textul urmator
}


// ============================================================
// 7. Ascunde / afiseaza un paragraf la apasarea unui buton
// ============================================================
function ascundeSauAfiseaza() {
    let paragraf = document.getElementById("paragraf");

    if (paragraf.style.display === "none") {
        paragraf.style.display = "block";   // era ascuns -> il afisam
    } else {
        paragraf.style.display = "none";    // era vizibil -> il ascundem
    }
}


// ============================================================
// 8. La trecerea mouse-ului schimba culoarea textului, la iesire revine
// ============================================================
// In HTML: onmouseover="mouseIntra()" onmouseout="mouseIese()"
function mouseIntra() {
    document.getElementById("hover-text").style.color = "crimson";
}

function mouseIese() {
    document.getElementById("hover-text").style.color = "";   // "" = culoarea initiala
}


// ============================================================
// 9. Slider de imagini care schimba poza la fiecare 3 secunde
// ============================================================
let imagini = ["imagini/1.svg", "imagini/2.svg", "imagini/3.svg", "imagini/4.svg"];
let pozaCurenta = 0;                // pozitia pozei afisate acum (0 = prima)

function schimbaPoza() {
    pozaCurenta = pozaCurenta + 1;
    if (pozaCurenta === imagini.length) {
        pozaCurenta = 0;            // dupa ultima poza revenim la prima
    }
    document.getElementById("slider-imagine").src = imagini[pozaCurenta];
}

setInterval(schimbaPoza, 3000);     // la fiecare 3000 ms = 3 secunde


// ============================================================
// 10. Calculator cu butoane pentru +, -, ×, ÷ si un ecran pentru rezultat
// ============================================================
// Fiecare buton trimite semnul sau: onclick="calculeaza('+')"
function calculeaza(operatie) {
    let a = Number(document.getElementById("numar1").value);
    let b = Number(document.getElementById("numar2").value);
    let rezultat = 0;

    if (operatie === "+") {
        rezultat = a + b;
    }
    if (operatie === "-") {
        rezultat = a - b;
    }
    if (operatie === "*") {
        rezultat = a * b;
    }
    if (operatie === "/") {
        rezultat = a / b;
        if (b === 0) {
            rezultat = "Nu se împarte la 0";
        }
    }
    document.getElementById("ecran").value = rezultat;
}

// Lucrarea de laborator 1 - Paradigma scriptica (JavaScript)
// Sarcina 2
//
// Este facuta la fel ca Sarcina 1: fiecare buton din pagina HTML porneste
// o functie de aici (onclick="..."), iar functia schimba ceva in pagina.
//
// Ce apare nou fata de Sarcina 1:
//   let lista = [];                     o lista goala
//   lista.push(x)                       adauga x la sfarsitul listei
//   lista.splice(i, 1)                  scoate 1 element de pe pozitia i
//   lista.length                        cate elemente are lista
//   lista[i]                            elementul de pe pozitia i (numaram de la 0)
//   { text: "abc", gata: false }        un obiect: mai multe valori, fiecare cu nume
//   !x                                  "invers": din true face false si invers
//   clearInterval(interval)             opreste ce a pornit setInterval
//   localStorage.setItem("nume", text)  salveaza un text in browser (ramane si dupa reincarcare)
//   localStorage.getItem("nume")        citeste textul salvat (null daca nu exista)
//   JSON.stringify(lista)               face din lista un text (ca sa o putem salva)
//   JSON.parse(text)                    face din text inapoi o lista
//   async function + await              functia asteapta ceva care vine mai tarziu
//   fetch(adresa)                       cere date de la un server
//   try { ... } catch (eroare) { ... }  daca in "try" apare o eroare, se executa "catch"


// ============================================================
// 1. Numar aleator intre 1 si 100, utilizatorul il ghiceste ("mai mic" / "mai mare")
// ============================================================
let numarSecret = Math.floor(Math.random() * 100) + 1;   // de la 1 la 100

function ghiceste() {
    let numar = Number(document.getElementById("ghiceste-numar").value);
    let rezultat = document.getElementById("rez-ghiceste");

    if (numar < numarSecret) {
        rezultat.textContent = "Mai mare! Numărul secret este mai mare decât " + numar;
    } else if (numar > numarSecret) {
        rezultat.textContent = "Mai mic! Numărul secret este mai mic decât " + numar;
    } else {
        rezultat.textContent = "Ai ghicit! Numărul secret era " + numarSecret;
    }
}


// ============================================================
// 2. Numara cate click-uri s-au facut pe un buton (in timp real)
// ============================================================
let clickuri = 0;

function numaraClick() {
    clickuri = clickuri + 1;
    document.getElementById("contor").textContent = clickuri;
}


// ============================================================
// 3. Sistem de notite: scrii text, apesi "Adauga", nota apare in lista
// ============================================================
// Tinem notitele intr-o lista. Dupa fiecare schimbare desenam lista din nou.
let notite = [];

function afiseazaNotitele() {
    let html = "";
    for (let i = 0; i < notite.length; i++) {
        html = html + "<li><span>" + notite[i] + "</span>" +
            "<button class='rosu' onclick='stergeNota(" + i + ")'>Șterge</button></li>";
    }
    document.getElementById("lista-notite").innerHTML = html;
}

function adaugaNota() {
    let camp = document.getElementById("text-nota");

    if (camp.value === "") {
        return;                     // nu adaugam o nota goala
    }
    notite.push(camp.value);
    camp.value = "";
    afiseazaNotitele();
}


// ============================================================
// 4. Buton de stergere pentru fiecare nota
// ============================================================
// Butonul fiecarei note (creat mai sus) trimite pozitia ei: onclick='stergeNota(2)'
function stergeNota(i) {
    notite.splice(i, 1);
    afiseazaNotitele();
}


// ============================================================
// 5. Timer cu pornire, pauza si resetare (setInterval / clearInterval)
// ============================================================
let timp = 0;                // cate secunde au trecut
let interval = null;         // null = timerul este oprit

function ticTimer() {
    timp = timp + 1;
    document.getElementById("timer").textContent = timp;
}

function pornesteTimer() {
    if (interval === null) {                        // il pornim doar daca nu merge deja
        interval = setInterval(ticTimer, 1000);     // ticTimer la fiecare secunda
    }
}

function pauzaTimer() {
    clearInterval(interval);     // oprim, dar pastram timpul
    interval = null;
}

function reseteazaTimer() {
    clearInterval(interval);
    interval = null;
    timp = 0;
    document.getElementById("timer").textContent = timp;
}


// ============================================================
// 6. Mod intunecat (dark mode): un buton schimba fundalul si textul paginii
// ============================================================
// Punem pe <body> clasa "dark" sau "light". Culorile sunt in css/stil.css (body.dark).
function schimbaTema() {
    let tema = "dark";
    if (document.body.className === "dark") {
        tema = "light";
    }
    document.body.className = tema;
    localStorage.setItem("tema", tema);     // 7. salvam tema aleasa
}


// ============================================================
// 7. Tema aleasa se salveaza in localStorage si se aplica la reincarcare
// ============================================================
// Aceste randuri se executa o data, cand se incarca pagina.
if (localStorage.getItem("tema") === "dark") {
    document.body.className = "dark";
}


// ============================================================
// 8. To-do list: adaugi, bifezi si stergi sarcini, cu salvare in localStorage
// ============================================================
// Fiecare sarcina este un obiect: { text: "...", gata: true sau false }
let sarcini = [];

// La incarcarea paginii citim sarcinile salvate (daca exista)
if (localStorage.getItem("sarcini") !== null) {
    sarcini = JSON.parse(localStorage.getItem("sarcini"));
}

// Deseneaza lista din nou si o salveaza (o apelam dupa fiecare schimbare)
function afiseazaSarcinile() {
    let html = "";
    for (let i = 0; i < sarcini.length; i++) {
        let text = sarcini[i].text;
        let bifat = "";
        if (sarcini[i].gata) {
            text = "<s>" + text + "</s>";       // <s> = text taiat cu o linie
            bifat = "checked";
        }
        html = html + "<li>" +
            "<input type='checkbox' " + bifat + " onclick='bifeazaSarcina(" + i + ")'>" +
            "<span>" + text + "</span>" +
            "<button class='rosu' onclick='stergeSarcina(" + i + ")'>Șterge</button></li>";
    }
    document.getElementById("lista-sarcini").innerHTML = html;
    localStorage.setItem("sarcini", JSON.stringify(sarcini));
}

function adaugaSarcina() {
    let camp = document.getElementById("text-sarcina");

    if (camp.value === "") {
        return;                     // nu adaugam o sarcina goala
    }
    sarcini.push({ text: camp.value, gata: false });
    camp.value = "";
    afiseazaSarcinile();
}

function bifeazaSarcina(i) {
    sarcini[i].gata = !sarcini[i].gata;
    afiseazaSarcinile();
}

function stergeSarcina(i) {
    sarcini.splice(i, 1);
    afiseazaSarcinile();
}

afiseazaSarcinile();     // la incarcarea paginii aratam sarcinile salvate


// ============================================================
// 9. Preia date despre vreme cu fetch() de la un API si le afiseaza pe pagina
// ============================================================
// API-ul public Open-Meteo. In adresa scriem coordonatele orasului Balti
// si ce date vrem: temperatura si viteza vantului.
async function aflaVremea() {
    let rezultat = document.getElementById("rez-vremea");
    let adresa = "https://api.open-meteo.com/v1/forecast" +
        "?latitude=47.76&longitude=27.93" +
        "&current=temperature_2m,wind_speed_10m";

    try {
        let raspuns = await fetch(adresa);      // trimitem cererea si asteptam raspunsul
        let date = await raspuns.json();        // din raspuns (text JSON) facem un obiect
        rezultat.innerHTML =
            "Temperatura: " + date.current.temperature_2m + " °C<br>" +
            "Vântul: " + date.current.wind_speed_10m + " km/h";
    } catch (eroare) {
        rezultat.textContent = "Nu am putut lua datele (verifică internetul).";
    }
}


// ============================================================
// 10. Functie asincrona care citeste un fisier JSON local si il afiseaza intr-un tabel
// ============================================================
// Porneste cand utilizatorul alege fisierul date.json: onchange="citesteJSON()"
async function citesteJSON() {
    let fisier = document.getElementById("fisier-json").files[0];   // fisierul ales
    let text = await fisier.text();     // asteptam pana se citeste continutul
    let date = JSON.parse(text);        // din text facem o lista de obiecte

    let html = "<table><tr><th>Nume</th><th>Grupa</th><th>Media</th></tr>";
    for (let i = 0; i < date.length; i++) {
        html = html + "<tr>" +
            "<td>" + date[i].Nume + "</td>" +
            "<td>" + date[i].Grupa + "</td>" +
            "<td>" + date[i].Media + "</td></tr>";
    }
    html = html + "</table>";
    document.getElementById("tabel-json").innerHTML = html;
}

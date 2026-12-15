# PD Arena

**Deschide:** https://danciugaby.github.io/pd-arena/

Programare dinamică interactivă, pe capitolul 18 („Programare Dinamică”) din cursul *Programarea Algoritmilor*, ediția a doua (2026). Fiecare lecție completează tabelul celulă cu celulă: celula calculată, subproblemele folosite și, la final, reconstrucția soluției. Exemplele numerice și codul C++ sunt cele din curs. Studenții pot ghici valorile înainte să apară, joacă două jocuri de antrenament și adună XP. Interfața este în română.

*Interactive dynamic programming lessons built on chapter 18 of the Algorithm Programming course book: DP tables filled cell by cell, two practice games and XP levels. The interface is in Romanian.*

## Activități

| Activitate | Sursa | Tip |
|---|---|---|
| Șirul lui Fibonacci: arborele de apeluri, memoizare, tabulare | curs 18.4.1, Listarea 18.1 | lecție |
| Suma maximă pe subsecvență (Kadane) | curs 18.4.2, Listarea 18.2 | lecție |
| Rucsacul 0–1, cu reconstrucția soluției | curs 18.4.3, Listarea 18.3 | lecție |
| Drum de cost minim într-o matrice | curs 18.4.4, Listarea 18.4 | lecție |
| Cel mai lung subșir comun (LCS) | curs 18.4.5, Listarea 18.5 | lecție |
| Parantezarea optimă a unui produs de matrice | lecție suplimentară | lecție |
| Triangularizarea optimă a unui poligon convex (aplicația parantezării) | lecție suplimentară | lecție |
| Ghicește celula: 10 runde pe instanțe generate aleator | toate problemele | joc |
| Recurența potrivită: probleme ↔ recurențe, noțiuni ↔ definiții | tot capitolul | joc |

Fiecare lecție are și modul **Provocare**: valoarea celulei se scrie înainte de a fi afișată.

**XP:** 20 pentru fiecare lecție terminată, recordul din fiecare joc și 1 XP pentru fiecare celulă ghicită în modul provocare (maximum 60). Progresul se păstrează în `localStorage`, în browserul fiecărui student.

## Cum funcționează

Tot site-ul este un singur fișier, `index.html`, fără dependențe în afară de fonturile Google. Listările C++ sunt incluse în pagină ca blocuri `<script type="text/plain" id="code-…">`.

La fiecare push pe `main`, workflow-ul `.github/workflows/pages.yml` rulează `test/check_cpp.py`, care extrage toate listările, le compilează cu `g++ -std=c++17 -Wall -Wextra` și verifică rezultatele (de exemplu F(50) = 12586269025, rucsac 16, drum 7, LCS „CAR”, parantezare 220). Apoi publică `index.html` pe ramura `gh-pages`.

```sh
python3 test/check_cpp.py index.html
```

Licență: conținutul preluat din curs este CC0, ca și cursul.

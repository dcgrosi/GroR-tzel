# Wo liegt die Grenze? · Dezember 2026

GroTeck · GT-TUC-2026-12 · 01.01.2027 · [Dennis Christian Großer](https://orcid.org/0009-0001-0727-9505) · mit KI-Unterstützung

Aufgabe der [Fakultät für Mathematik der TU Chemnitz](https://www.tu-chemnitz.de/mathematik/raetsel/), Abschnitt Dezember 2026. Eigener Lösungsvorschlag. Die TU nennt negative Ergebnisse als Verlust. Was bei null geschieht, bleibt offen.

## Entscheidung direkt aus dem Startbruch

Für positive ganze Zahlen $p,q$ setze $D=p^2+4pq-q^2$ und $g=\gcd(p,q)$.

- **Wer null erzeugt, verliert.** Anja gewinnt genau bei $D<0$, also $p/q<\sqrt{5}-2=\varphi^{-3}$ mit $\varphi=(1+\sqrt5)/2$.
- **Wer nach null keinen Kehrwert bilden kann, verliert.** Kehre das obige Ergebnis genau dann um, wenn $|D|=g^2$.
- Ohne Zusatzregel bleiben genau diese Ausnahmefälle unentschieden im Sinne einer Regellücke.

Beim TU-Beispiel $4/21$ ist $D=-89$. Anja gewinnt in beiden Varianten. Bei $1/4$ erzeugt Anja sofort null, bei $4/17$ erreicht Frank nach Anjas Zug $1/4$ und erzeugt null.

## Beweis

Anja beginnt. Ein Zug $x\mapsto 1/x-4$ ersetzt $(p,q)$ durch $(q-4p,p)$. Bei positivem Ergebnis ist der neue Nenner $p<q/4$. Deshalb endet das Spiel nach endlich vielen Zügen mit einem nichtpositiven Ergebnis.

Ausmultiplizieren liefert $D(q-4p,p)=-D(p,q)$. Der ggT bleibt gleich, denn die gemeinsamen Teiler von $q-4p$ und $p$ sind genau die von $q$ und $p$.

Unmittelbar vor dem letzten Zug gilt $q\le 4p$. Dann ist

$$D=p^2+q(4p-q)\ge p^2\ge g^2>0.$$

Bei Verlust durch null oder ein negatives Ergebnis verliert also die Person am Zug für diesen positiven D-Wert. Bei jedem vorherigen Schritt wechseln Person und Vorzeichen gemeinsam. Damit gewinnt Anja genau bei negativem Startwert von D. Die positive Nullstelle von $x^2+4x-1$ ergibt die angegebene Grenze.

Gleichheit $D=g^2$ vor dem letzten Zug verlangt $q=4p$ und gilt dann auch, weil $g=p$. Genau dann entsteht null. Da Betrag und ggT erhalten bleiben, erkennt man diesen Fall schon am Start. Verliert stattdessen die nächste Person, wechselt genau hier der Gewinner.

## Gegenprobe mit Python 3

250.000 geordnete Paare einschließlich ungekürzter Brüche, 161 mit Nullzug, keine Abweichungen bei Gewinnregel und Nullerkennung.

```python
from math import gcd

def spiel(p, q):
    anja = True
    while q > 4*p:
        p, q = q-4*p, p
        anja = not anja
    return not anja, q == 4*p

null = 0
for p in range(1, 501):
    for q in range(1, 501):
        sieg, trifft_null = spiel(p, q)
        d = p*p + 4*p*q - q*q
        ausnahme = abs(d) == gcd(p, q)**2
        if (d < 0, ausnahme) != (sieg, trifft_null):
            raise AssertionError((p, q))
        null += trifft_null
print("250000 Paare geprüft, davon", null, "mit Nullzug")
```

[Zurück zu GroRätsel](../../../README.md) · [Prüfprogramm](pruefen.py) · Eigener Lösungstext unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

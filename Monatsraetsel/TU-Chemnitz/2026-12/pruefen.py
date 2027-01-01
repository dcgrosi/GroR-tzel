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

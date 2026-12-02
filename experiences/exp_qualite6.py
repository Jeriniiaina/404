import random
import math
from src.sac import choisir, tentative
from src.qualites import qualites

# ---------- Q5 : probabilités théoriques sur cours_3 ----------
cours_3 = [(4, 7), (3, 5), (3, 5)]
dens = qualites(cours_3, "densite")
T = 0.10
m = max(dens)
a = [math.exp((q - m) / T) for q in dens]
P = [x / sum(a) for x in a]
print("=== Q5 : probabilités (densités brutes, T=0.10) ===")
print("P =", [round(p, 4) for p in P], "somme =", round(sum(P), 6))

class RngFixe:
    """Faux générateur qui renvoie toujours u donné."""
    def __init__(self, u): self.u = u
    def random(self): return self.u

j = choisir([0, 1, 2], RngFixe(0.60), dens, T)
print("u = 0.60 ->", "ABC"[j])

# ---------- Q6a : fréquences observées vs probabilités hehe----------
print("\n=== Q6a : vérification du tirage pondéré ===")
rng = random.Random(101)
N = 100000
compte = [0, 0, 0]
for _ in range(N):
    compte[choisir([0, 1, 2], rng, dens, T)] += 1
for i, nom in enumerate("ABC"):
    print(f"{nom} : théorique {P[i]:.4f} | observé {compte[i]/N:.4f}")

# ---------- Q6b : qualite_6 ----------
# K=10, V=25, un objet (9,19) et cinq objets (2,5)
qualite_6 = [(9, 19)] + [(2, 5)] * 5
K, V = 10, 25
configs = {
    "uniforme": (None, None),
    "glouton valeur": (qualites(qualite_6, "valeur"), 0),
    "glouton densité": (qualites(qualite_6, "densite"), 0),
}
print("\n=== Q6b : qualite_6 (K=10, V=25) ===")
for nom, (scores, T) in configs.items():
    taux = []
    for graine in (101, 202, 303):
        rng = random.Random(graine)
        s = sum(tentative(qualite_6, K, V, rng, scores, T) is not None
                for _ in range(300))
        taux.append(s / 300)
    print(f"{nom:16s}", [round(t, 3) for t in taux])
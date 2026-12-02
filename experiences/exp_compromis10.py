import csv
import os
import random

import matplotlib.pyplot as plt

from src.sac import tentative
from src.qualites import qualites, normaliser

# compromis_10 : les 3 objets de cours_3 + 7 objets (poids 3, valeur 1)
objets = [(4, 7), (3, 5), (3, 5)] + [(3, 1)] * 7
K, V = 6, 10
GRAINES = (101, 202, 303)
N_TENT = 300

# Scores : densités normalisées (min-max, une seule fois pour l'instance)
scores = normaliser(qualites(objets, "densite"))

# (nom, T) ; T = None -> uniforme, T = 0 -> glouton
reglages = [("uniforme", None), ("glouton", 0)]
reglages += [(f"T={t}", t) for t in (0.05, 0.15, 0.30, 0.70, 2)]

os.makedirs("resultats", exist_ok=True)
lignes = []
for nom, T in reglages:
    for graine in GRAINES:
        rng = random.Random(graine)
        sc = None if T is None else scores
        succes = sum(tentative(objets, K, V, rng, sc, T) is not None
                     for _ in range(N_TENT))
        lignes.append({
            "reglage": nom,
            "T": "" if T is None else T,
            "graine": graine,
            "tentatives": N_TENT,
            "succes": succes,
            "taux": round(succes / N_TENT, 4),
        })

# ---------- CSV : une ligne par réglage et par graine ----------
with open("resultats/compromis_10.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["reglage", "T", "graine",
                                      "tentatives", "succes", "taux"])
    w.writeheader()
    w.writerows(lignes)

# ---------- Taux global par réglage ----------
global_ = {}
for nom, T in reglages:
    s = sum(l["succes"] for l in lignes if l["reglage"] == nom)
    t = sum(l["tentatives"] for l in lignes if l["reglage"] == nom)
    global_[nom] = (s, t, s / t)
    print(f"{nom:10s} {s:4d}/{t}  taux = {s / t:.4f}")

meilleur = max(global_, key=lambda n: global_[n][2])
print("\nMeilleur réglage :", meilleur, f"({global_[meilleur][2]:.4f})")

# ---------- Courbe ----------
temps = [T for nom, T in reglages if T not in (None, 0)]
taux_T = [global_[f"T={T}"][2] for T in temps]

plt.figure(figsize=(7, 4.5))
plt.plot(temps, taux_T, "o-", label="softmax (densités normalisées)")
plt.axhline(global_["uniforme"][2], color="gray", linestyle="--",
            label="référence uniforme")
plt.axhline(global_["glouton"][2], color="red", linestyle=":",
            label="glouton (T = 0)")
plt.xscale("log")
plt.xlabel("Température T (échelle log)")
plt.ylabel("Taux de succès")
plt.title("compromis_10 : taux de succès en fonction de T")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("resultats/courbe_temperature.png", dpi=150)
print("Courbe enregistrée : resultats/courbe_temperature.png")
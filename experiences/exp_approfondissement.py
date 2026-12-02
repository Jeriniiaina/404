import csv, json, os, random

from src.sac import tentative
from src.qualites import qualites, normaliser

GRAINES = (101, 202, 303)
N_TENT = 300
POURCENTS = (70, 90, 100)

def charger(chemin):
    with open(chemin, encoding="utf-8") as f:
        d = json.load(f)
    items = d.get("objets") or d.get("items")
    if items is None:
        raise ValueError(f"Clés trouvées dans {chemin} : {list(d.keys())}")
    objets = []
    for it in items:
        if isinstance(it, dict):
            w = it.get("poids", it.get("w"))
            v = it.get("valeur", it.get("v"))
        else:
            w, v = it
        objets.append((w, v))
    K = d.get("K", d.get("capacite"))
    opt = d.get("optimum", d.get("opt"))
    return objets, K, opt

os.makedirs("resultats", exist_ok=True)
lignes = []

for famille in ("independante", "correlee"):
    for n in (12, 24, 48):
        objets, K, opt = charger(f"instances/{famille}_{n}.json")
        print(f"{famille}_{n} : K={K} (moitié du poids total = "
              f"{sum(w for w, _ in objets) // 2}), optimum={opt}")
        scores = normaliser(qualites(objets, "densite"))
        methodes = {"uniforme": (None, None),
                    "glouton": (scores, 0),
                    "softmax_0.15": (scores, 0.15)}
        for pct in POURCENTS:
            V = -(-pct * opt // 100)          # arrondi à l'entier supérieur
            for nom, (sc, T) in methodes.items():
                for graine in GRAINES:
                    rng = random.Random(graine)
                    succes = sum(tentative(objets, K, V, rng, sc, T) is not None
                                 for _ in range(N_TENT))
                    lignes.append({"famille": famille, "n": n, "pourcentage": pct,
                                   "V": V, "methode": nom, "graine": graine,
                                   "tentatives": N_TENT, "succes": succes,
                                   "taux": round(succes / N_TENT, 4)})

with open("resultats/approfondissement.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(lignes[0].keys()))
    w.writeheader()
    w.writerows(lignes)

# ---------- Résumé : taux global sur les 3 graines ----------
print(f"\n{'famille':12s} {'n':>3s} {'%opt':>5s} {'V':>4s} "
      f"{'uniforme':>9s} {'glouton':>9s} {'softmax':>9s}")
for famille in ("independante", "correlee"):
    for n in (12, 24, 48):
        for pct in POURCENTS:
            sel = [l for l in lignes if l["famille"] == famille
                   and l["n"] == n and l["pourcentage"] == pct]
            def taux(m):
                s = [l for l in sel if l["methode"] == m]
                return sum(l["succes"] for l in s) / sum(l["tentatives"] for l in s)
            print(f"{famille:12s} {n:3d} {pct:5d} {sel[0]['V']:4d} "
                  f"{taux('uniforme'):9.3f} {taux('glouton'):9.3f} "
                  f"{taux('softmax_0.15'):9.3f}")
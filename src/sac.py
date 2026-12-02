import random
import math


def valider(objets, K, V, indices):
    if len(set(indices)) != len(indices):
        return False
    if any(i < 0 or i >= len(objets) for i in indices):
        return False
    poids = sum(objets[i][0] for i in indices)
    valeur = sum(objets[i][1] for i in indices)
    return poids <= K and valeur >= V

def choisir(candidats, rng, scores=None, T=None):
    u = rng.random()
    if scores is None:
        return candidats[int(u * len(candidats))]    
    qs = [scores[j] for j in candidats]
    m = max(qs)
    if T == 0:
        best = [j for j, q in zip(candidats, qs) if q == m]
        return best[int(u * len(best))]
    a = [math.exp(( q - m ) / T) for q in qs]
    total = sum(a)
    cumul = 0.0
    for j, aj in zip(candidats, a):
        cumul += aj / total
        if cumul > u:
            return j
    return candidats[-1]

def tentative(objets, K, V, rng, scores=None, T=None):
    sac, poids, valeur = [], 0, 0
    while True:
        if valeur >= V:
            return sac if valider(objets, K, V, sac) else None
        candidats = [j for j in range(len(objets))
                     if j not in sac and poids + objets[j][0] <= K]
        if not candidats:
            return None
        j = choisir(candidats, rng, scores, T)
        sac.append(j)
        poids += objets[j][0]
        valeur += objets[j][1]

def solveur_budget(objets, K, V, budget, graine):
    rng = random.Random(graine)
    for _ in range(budget):
        t = tentative(objets, K, V, rng)
        if t is not None:
            return "OUI", t
    return "INCONNU", None
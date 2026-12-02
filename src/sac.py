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

def choisir(candidats,rng):
    return rng.choice(candidats)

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
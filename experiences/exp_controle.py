from src.sac import tentative, solveur_budget
import random

cours_3 = [(4, 7), (3, 5), (3, 5)]   # (poids, valeur)
K = 6

print("=== Taux de succès sur cours_3 (V=10) ===")
for graine in (101, 202, 303):
    rng = random.Random(graine)
    succes = sum(tentative(cours_3, K, 10, rng) is not None for _ in range(300))
    print(f"graine {graine} : {succes}/300 = {succes/300:.3f}")

print("\n=== Solveur à budget sur impossible_3 (V=11) ===")
print(solveur_budget(cours_3, K, 11, budget=300, graine=101))
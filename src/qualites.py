def qualites(objets, criteres):
    if criteres == "valeur":
        return [v for (w, v) in objets]
    if criteres == "densite":
        return [v / w for (w, v) in objets]
    raise ValueError(f"Critère inconnu : {criteres}")


def normaliser(scores):
    minimum, maximum = min(scores), max(scores)
    if maximum == minimum:
        return [1.0] * len(scores)
    return [(s - minimum) / (maximum - minimum) for s in scores]

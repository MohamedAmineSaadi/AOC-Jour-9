def calcul_surface(x, y):
    longueur = y[1] - x[1]
    largeur = y[0] - x[0]
    return abs(longueur * largeur)


def surface_maximal(coordonnees):
    surface_max = 0
    N = len(coordonnees)
    for i in range(N):
        x1 = coordonnees[i]
        for j in range(i + 1, N):
            x2 = coordonnees[j]
            surface_temp = calcul_surface(x1, x2)
            if surface_temp > surface_max:
                surface_max = surface_temp

    return surface_max


def lecture_fichier(nom_fichier):
    coordonnees = []
    fichier = open(nom_fichier, "r")
    for ligne in fichier:
        x, y = ligne.strip().split(",")
        coordonnees.append((int(x), int(y)))
    return coordonnees

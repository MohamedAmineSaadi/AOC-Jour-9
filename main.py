from functions import calcul_surface, surface_maximal, lecture_fichier


coordonnees = lecture_fichier("input")
surface = surface_maximal(coordonnees)
print("La surface maximale est :", surface)

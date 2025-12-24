import pytest
from functions import calcul_surface, surface_maximal, lecture_fichier


def test_calcul_surface():
    p1 = (0, 0)
    p2 = (2, 3)
    assert calcul_surface(p1, p2) == 6

    p3 = (5, 5)
    p4 = (2, 1)
    assert calcul_surface(p3, p4) == 12

    p5 = (1, 1)
    p6 = (1, 4)
    assert calcul_surface(p5, p6) == 0  # Cas surface 0


def test_surface_maximal():
    points = [(0, 0), (2, 3), (1, 1), (4, 5)]
    assert surface_maximal(points) == 20

    points2 = [(1, 1), (1, 1), (1, 1)]
    assert surface_maximal(points2) == 0  # cas surface maximal 0


def test_lecture_fichier(tmp_path):
    coords = lecture_fichier("input_test.txt")
    assert coords == [(0, 0), (2, 3), (4, 5), (1, 1)]

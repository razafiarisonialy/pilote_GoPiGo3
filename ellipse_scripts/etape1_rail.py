#!/usr/bin/env python3
"""CDFL - TP propagation, etape 1 : le robot sur un rail.

On ne suit que la position x. A chaque pas, le robot avance de
ds = (ds_d + ds_g) / 2, et chaque roue a une erreur de variance bruit * pas.
"""
import math

BRUIT = 1e-4   # variance par metre parcouru (m^2 par m)
PAS = 0.10     # longueur d'un pas (m)


def variance_pas_rail(bruit, pas):
    """Variance (m^2) ajoutee a x par un pas de longueur pas."""
    # >>> A COMPLETER (Q3)
    # Variance d'une roue sur ce pas, puis variance de ds = (ds_d + ds_g) / 2 (regles 1 et 2).
    var_roue = bruit * pas
    return (var_roue + var_roue) / 4
    # <<<


def propager_rail(var_x, bruit, pas):
    """Variance de x apres un pas (sigma_x'^2), connaissant la variance var_x = sigma_x^2 avant le pas."""
    # >>> A COMPLETER (Q4)
    # Ancienne erreur + erreur du pas (regle 2).
    return var_x + variance_pas_rail(bruit, pas)
    # <<<


if __name__ == "__main__":
    var_x = 0.0
    print(" pas   distance   sigma_x^2 (cm2)   sigma_x (cm)")
    for k in range(1, 41):
        var_x = propager_rail(var_x, BRUIT, PAS)
        if k in (1, 2, 3, 4, 5, 10, 20, 40):
            print(f"{k:4d}   {k * PAS:5.2f} m   {var_x * 1e4:13.3f}   {math.sqrt(var_x) * 100:8.3f}")

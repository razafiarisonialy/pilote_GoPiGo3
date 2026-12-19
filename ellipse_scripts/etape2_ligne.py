#!/usr/bin/env python3
"""CDFL - TP propagation, etape 2 : le robot qui roule tout droit.

On suit l'ecart lateral y et le cap theta, et le lien entre les deux.
Unites internes : metres et radians.
"""
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from etape1_rail import propager_rail
from simulation import monte_carlo, points_ellipse

BRUIT = 1e-4   # variance par metre parcouru (m^2 par m)
B = 0.117      # entraxe du GoPiGo3 (m)


def variance_rotation_pas(bruit, pas, b):
    """Variance (rad^2) ajoutee au cap par un pas : dtheta = (ds_d - ds_g) / b."""
    # >>> A COMPLETER (Q8)
    # dtheta = (ds_d - ds_g) / b : regles 1 et 2.
    var_roue = bruit * pas
    return (var_roue + var_roue) / b**2
    # <<<


def pas_trois_formules(var_y, cov_yt, var_t, a, q_theta):
    """Un pas de longueur a : renvoie les nouvelles valeurs (var_y, cov_yt, var_t).

    var_y = sigma_y^2, cov_yt = sigma_yt (covariance y-theta), var_t = sigma_theta^2.

    Attention : les trois formules utilisent les valeurs d'AVANT le pas.
    """
    # >>> A COMPLETER (Q10)
    # Calculez n_var_y, n_cov_yt, n_var_t a partir des valeurs d'AVANT le pas, puis renvoyez-les.
    n_var_y = var_y + a**2 * var_t + 2 * a * cov_yt
    n_cov_yt = cov_yt + a * var_t
    n_var_t = var_t + q_theta
    return n_var_y, n_cov_yt, n_var_t
    # <<<


def pas_matrice(Sigma, a, q_theta):
    """Le meme pas, ecrit avec des matrices : Sigma' = A Sigma A^T + Q."""
    # >>> A COMPLETER (Q13)
    # Construisez A et Q (numpy), puis renvoyez A @ Sigma @ A.T + Q.
    A = np.array([[1.0, a], [0.0, 1.0]])
    Q = np.array([[0.0, 0.0], [0.0, q_theta]])
    return A @ Sigma @ A.T + Q
    # <<<


def ligne_droite(distance, pas, bruit=BRUIT, b=B):
    """Propage sur `distance` metres par pas de `pas` ; renvoie (sigma_x^2, Sigma 2 x 2 de (y, theta))."""
    q = variance_rotation_pas(bruit, pas, b)
    var_x, Sigma = 0.0, np.zeros((2, 2))
    for _ in range(int(round(distance / pas))):
        var_x = propager_rail(var_x, bruit, pas)
        Sigma = pas_matrice(Sigma, pas, q)
    return var_x, Sigma


if __name__ == "__main__":
    pas = 0.10
    q = variance_rotation_pas(BRUIT, pas, B)
    print(f"q_theta = {q:.6f} rad2  (ecart-type {math.degrees(math.sqrt(q)):.2f} deg par pas)\n")

    print(" pas  sig_y2(cm2)  sig_yt(cm.rad)  sig_t2(rad2)  sigma_y(cm)  sigma_t(deg)   rho   | ecart matrice")
    var_y = cov_yt = var_t = 0.0
    Sigma = np.zeros((2, 2))
    matrice_ok = True
    for k in range(1, 11):
        var_y, cov_yt, var_t = pas_trois_formules(var_y, cov_yt, var_t, pas, q)
        try:
            Sigma = pas_matrice(Sigma, pas, q)
            ecart = f"{abs(Sigma[0, 0] - var_y) + abs(Sigma[0, 1] - cov_yt) + abs(Sigma[1, 1] - var_t):.1e}"
        except NotImplementedError:
            matrice_ok, ecart = False, "(pas_matrice a completer)"
        rho = cov_yt / math.sqrt(var_y * var_t) if var_y > 0 else float("nan")
        print(f"{k:4d}  {var_y * 1e4:11.4f}  {cov_yt * 100:14.5f}  {var_t:12.6f}  {math.sqrt(var_y) * 100:10.3f}"
              f"  {math.degrees(math.sqrt(var_t)):11.2f}  {rho:5.2f}   | {ecart}")
    if not matrice_ok:
        raise SystemExit("\nCompletez pas_matrice() (Q13) pour obtenir la suite : influence du pas et figure.")

    print("\nInfluence de la longueur du pas sur sigma_y apres 1 m :")
    for p in (0.10, 0.01, 0.001):
        _, Sp = ligne_droite(1.0, p)
        print(f"  pas = {p * 100:5.1f} cm  ->  sigma_y = {math.sqrt(Sp[0, 0]) * 100:.2f} cm")

    # Comparaison avec 3000 trajets simules (methode de CFDL3)
    fig, ax = plt.subplots(figsize=(9, 4))
    for d in (0.25, 0.5, 0.75, 1.0):
        x, y, th = monte_carlo(d, B, BRUIT)
        ax.plot(x, y, ".", ms=1, color="0.6")
        var_x, Sigma = ligne_droite(d, 0.001)
        ex, ey = points_ellipse((d, 0.0), np.diag([var_x, Sigma[0, 0]]))
        ax.plot(ex, ey, color="tab:orange", lw=2)
        print(f"d = {d:4.2f} m : sigma_y calcule = {math.sqrt(Sigma[0, 0]) * 100:5.2f} cm,"
              f" simule = {np.std(y, ddof=1) * 100:5.2f} cm")
    ax.plot([0, 1], [0, 0], color="tab:blue")
    ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)")
    ax.set_title("Trajets simules (gris) et ellipses a 95 % calculees (orange)")
    fig.savefig("ellipse_ligne.png", dpi=150, bbox_inches="tight")
    print("Figure enregistree : ellipse_ligne.png")

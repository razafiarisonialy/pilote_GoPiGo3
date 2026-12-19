#!/usr/bin/env python3
"""CDFL - TP propagation : outils fournis (ne pas modifier).

monte_carlo() simule de nombreux trajets en ligne droite avec le vrai modele
d'odometrie et des roues bruitees. Les arrivees forment un nuage : c'est la
methode de CFDL3 (refaire l'experience), qui sert ici de reference.
"""
import numpy as np


def monte_carlo(distance, b, bruit, cap0=0.0, n=3000, pas=0.005, graine=0):
    """Renvoie trois tableaux (x, y, theta) de n arrivees apres `distance` metres."""
    rng = np.random.default_rng(graine)
    x = np.zeros(n); y = np.zeros(n); th = np.full(n, cap0)
    for _ in range(int(round(distance / pas))):
        ds_d = pas + rng.normal(0.0, np.sqrt(bruit * pas), n)
        ds_g = pas + rng.normal(0.0, np.sqrt(bruit * pas), n)
        ds = (ds_d + ds_g) / 2
        dth = (ds_d - ds_g) / b
        phi = th + dth / 2
        x += ds * np.cos(phi); y += ds * np.sin(phi); th += dth
    return x, y, th


def points_ellipse(centre, P2, k=2.45, n=200):
    """Points d'une ellipse de confiance (k = 2,45 : 95 % en 2D) pour une covariance 2 x 2."""
    w, V = np.linalg.eigh(P2)
    t = np.linspace(0, 2 * np.pi, n)
    cercle = np.vstack([np.cos(t), np.sin(t)])
    pts = V @ (k * np.sqrt(np.maximum(w, 0))[:, None] * cercle)
    return pts[0] + centre[0], pts[1] + centre[1]

#!/usr/bin/env python3
"""CDFL - TP propagation : ce que votre module predit, avant d'aller sur le robot (fourni).

Usage : python3 predictions.py [bruit] [entraxe]     (par defaut 1e-4 et 0.117)
"""
import math
import sys
import numpy as np
from covariance import modele, propager

bruit = float(sys.argv[1]) if len(sys.argv) > 1 else 1e-4
b = float(sys.argv[2]) if len(sys.argv) > 2 else 0.117
pas = 0.002


def trajet(segments):
    """segments : liste de ('avance', metres) ou ('tourne', degres). Renvoie (pose, Sigma)."""
    pose, S = np.zeros(3), np.zeros((3, 3))
    for kind, val in segments:
        if kind == "avance":
            n = int(round(abs(val) / pas)); dd = dg = math.copysign(pas, val)
        else:
            arc = b / 2 * math.radians(abs(val)); n = max(1, int(round(arc / pas)))
            dd = math.copysign(arc / n, val); dg = -dd
        for _ in range(n):
            S = propager(S, pose[2], dd, dg, b, bruit)
            pose = modele(pose, dd, dg, b)
    return pose, S


cas = [("Tout droit, 25 cm", [("avance", 0.25)]),
       ("Tout droit, 50 cm", [("avance", 0.50)]),
       ("Tout droit, 1 m", [("avance", 1.0)]),
       ("Rotation de 90 deg sur place", [("tourne", 90)]),
       ("Trajet en L (1 m, 90 deg a gauche, 1 m)", [("avance", 1.0), ("tourne", 90), ("avance", 1.0)])]
print(f"bruit = {bruit:g} m, entraxe = {b} m\n")
print(f"{'Situation':42s} {'sigma_x':>9s} {'sigma_y':>9s} {'sigma_t':>9s}   axes de l'ellipse (1 sigma)")
for nom, seg in cas:
    pose, S = trajet(seg)
    w = np.sqrt(np.maximum(np.linalg.eigvalsh(S[:2, :2]), 0)) * 100
    print(f"{nom:42s} {math.sqrt(S[0,0])*100:7.2f}cm {math.sqrt(S[1,1])*100:7.2f}cm"
          f" {math.degrees(math.sqrt(S[2,2])):7.2f}d   {w[0]:.2f} cm x {w[1]:.2f} cm")

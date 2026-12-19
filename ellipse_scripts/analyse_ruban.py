#!/usr/bin/env python3
"""CDFL - TP propagation, bonus : comparer l'ellipse calculee a la realite (fourni).

Le fichier CSV contient, pour chaque essai, l'arrivee estimee par l'odometrie
(x_odom, y_odom, lue sur /odom) et l'arrivee reelle mesuree au metre ruban
(x_reel, y_reel), dans le repere de depart du robot, en metres.

Usage : python3 analyse_ruban.py essais_ruban.csv [bruit] [entraxe]
"""
import csv
import math
import sys
import numpy as np
from covariance import propager

fichier = sys.argv[1] if len(sys.argv) > 1 else "essais_ruban.csv"
bruit = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-4
b = float(sys.argv[3]) if len(sys.argv) > 3 else 0.117

lignes = list(csv.DictReader(open(fichier)))
try:
    for l in lignes:
        for cle in ("x_odom", "y_odom", "x_reel", "y_reel"):
            float(l[cle])
except ValueError:
    sys.exit(f"Le fichier {fichier} n'est pas complet : remplissez x_odom, y_odom, x_reel, y_reel "
             "(en metres) pour chaque essai, puis relancez.")
ex = np.array([float(l["x_reel"]) - float(l["x_odom"]) for l in lignes])
ey = np.array([float(l["y_reel"]) - float(l["y_odom"]) for l in lignes])
d = float(np.mean([float(l["x_odom"]) for l in lignes]))

# Prediction du module pour une ligne droite de longueur d
S = np.zeros((3, 3)); pas = 0.002
for _ in range(int(round(d / pas))):
    S = propager(S, 0.0, pas, pas, b, bruit)
sx_pred, sy_pred = math.sqrt(S[0, 0]), math.sqrt(S[1, 1])

print(f"{len(lignes)} essais, distance moyenne {d:.3f} m, bruit = {bruit:g} m, entraxe = {b} m\n")
print("Erreur = reel - odometrie (cm)")
print("  essai     e_x      e_y")
for l, a, c in zip(lignes, ex, ey):
    print(f"  {l['essai']:>5s}  {a * 100:6.2f}  {c * 100:6.2f}")
print(f"\nMoyenne (biais)       : e_x = {ex.mean() * 100:5.2f} cm, e_y = {ey.mean() * 100:5.2f} cm")
print(f"Ecart-type (N-1)      : s_x = {ex.std(ddof=1) * 100:5.2f} cm, s_y = {ey.std(ddof=1) * 100:5.2f} cm")
print(f"Predit par le module  : sigma_x = {sx_pred * 100:5.2f} cm, sigma_y = {sy_pred * 100:5.2f} cm")
r = ey.std(ddof=1) / sy_pred
print(f"\nRapport s_y / sigma_y = {r:.2f}")
print(f"Valeur de bruit qui expliquerait la dispersion laterale : {bruit * r**2:.2e} m")
print("(sigma_y est proportionnel a la racine de bruit, donc bruit est multiplie par le rapport au carre)")
print("Attention : avec 5 essais, un ecart-type n'est connu qu'a environ 35 % pres.")

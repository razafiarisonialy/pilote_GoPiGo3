#!/usr/bin/env python3
"""CDFL - TP propagation : tests de covariance.py (fourni, ne pas modifier).

Usage : python3 test_covariance.py
"""
import math
import numpy as np
from covariance import modele, jacobiennes, propager, roues_depuis_odom, covariance_ros

B, BRUIT = 0.117, 1e-4
ok_total = True


def verifier(nom, condition, detail=""):
    global ok_total
    ok_total &= bool(condition)
    print(("[OK]    " if condition else "[ECHEC] ") + nom + (f"  ({detail})" if detail else ""))


def ligne_droite(cap, d=1.0, pas=0.001):
    S = np.zeros((3, 3))
    for _ in range(int(round(d / pas))):
        S = propager(S, cap, pas, pas, B, BRUIT)
    return S


# 0. Les fonctions sont-elles ecrites ?
try:
    jacobiennes(0.3, 0.011, 0.009, B)
    propager(np.zeros((3, 3)), 0.0, 0.01, 0.01, B, BRUIT)
    covariance_ros(np.zeros((3, 3)))
except NotImplementedError as e:
    raise SystemExit(f"Une fonction de covariance.py n'est pas encore ecrite ({e}). Completez-la, puis relancez les tests.")

# 1. Formes
Fp, Fu = jacobiennes(0.3, 0.011, 0.009, B)
verifier("Fp est 3 x 3 et Fu est 3 x 2", Fp.shape == (3, 3) and Fu.shape == (3, 2))

# 2. Comparaison avec des derivees numeriques (on fait bouger chaque entree un peu)
pose, dd, dg, h = np.array([0.5, 0.2, math.radians(30)]), 0.011, 0.009, 1e-7
Fp, Fu = jacobiennes(pose[2], dd, dg, B)
Fp_num = np.column_stack([(modele(pose + h * e, dd, dg, B) - modele(pose - h * e, dd, dg, B)) / (2 * h) for e in np.eye(3)])
# Fu est teste sur un pas de 1 mm, comme dans le noeud
dd, dg = 0.0011, 0.0009
Fp_u, Fu = jacobiennes(pose[2], dd, dg, B)
Fu_num = np.column_stack([(modele(pose, dd + h * e[0], dg + h * e[1], B) - modele(pose, dd - h * e[0], dg - h * e[1], B)) / (2 * h)
                          for e in np.eye(2)])
verifier("Fp correspond aux derivees numeriques", np.allclose(Fp, Fp_num, atol=1e-6), f"ecart max {abs(Fp - Fp_num).max():.1e}")
ecart_u = abs(Fu - Fu_num).max()
if ecart_u < 1e-6:
    verifier("Fu correspond aux derivees numeriques (version exacte)", True, f"ecart max {ecart_u:.1e}")
else:
    verifier("Fu proche des derivees numeriques (version simplifiee acceptee)", ecart_u < 5e-3, f"ecart max {ecart_u:.1e}")

# 3. Cas particuliers
S0 = np.diag([1e-4, 4e-4, 1e-3]); S0[0, 2] = S0[2, 0] = 2e-4
verifier("A l'arret, Sigma ne change pas", np.allclose(propager(S0, 0.7, 0.0, 0.0, B, BRUIT), S0))
Fp, _ = jacobiennes(0.7, 0.01, -0.01, B)
verifier("Rotation sur place : Fp = identite", np.allclose(Fp, np.eye(3)))
S1 = propager(S0, 0.7, -0.01, -0.01, B, BRUIT)
verifier("En marche arriere, Sigma reste symetrique et sa diagonale augmente",
         np.allclose(S1, S1.T) and np.all(np.diag(S1) >= np.diag(S0)), "pensez a la valeur absolue")

# 4. Ligne droite de 1 m (valeurs du cours : 0,71 cm ; 6,98 cm ; 6,93 deg)
S = ligne_droite(0.0)
sx, sy, st = math.sqrt(S[0, 0]) * 100, math.sqrt(S[1, 1]) * 100, math.degrees(math.sqrt(S[2, 2]))
verifier("1 m au cap 0 : sigma_x = 0,71 cm", abs(sx - 0.707) < 0.01, f"{sx:.3f} cm")
verifier("1 m au cap 0 : sigma_y = 6,98 cm (a 1 % pres)", abs(sy - 6.979) / 6.979 < 0.01, f"{sy:.3f} cm")
verifier("1 m au cap 0 : sigma_theta = 6,93 deg", abs(st - 6.926) < 0.02, f"{st:.3f} deg")
S90 = ligne_droite(math.pi / 2)
verifier("1 m au cap 90 : sigma_x et sigma_y echanges",
         abs(math.sqrt(S90[0, 0]) - math.sqrt(S[1, 1])) < 1e-3 and abs(math.sqrt(S90[1, 1]) - math.sqrt(S[0, 0])) < 1e-3)
S30 = ligne_droite(math.radians(30))
w = np.sqrt(np.linalg.eigvalsh(S30[:2, :2])) * 100
verifier("1 m au cap 30 : memes axes d'ellipse qu'au cap 0", abs(w[0] - 0.707) < 0.01 and abs(w[1] - sy) < 0.05,
         f"axes {w[0]:.2f} et {w[1]:.2f} cm")

# 5. Outils du noeud
dd2, dg2 = roues_depuis_odom((0, 0, 0), modele(np.zeros(3), 0.012, 0.008, B), B)
verifier("roues_depuis_odom retrouve les deplacements des roues", abs(dd2 - 0.012) < 1e-9 and abs(dg2 - 0.008) < 1e-9)
c = covariance_ros(S30)
verifier("covariance_ros : 36 nombres", len(c) == 36)
proche = lambda u, v: abs(u - v) < 1e-12
verifier("covariance_ros : cases 0, 7, 35, 1 et 6", proche(c[0], S30[0, 0]) and proche(c[7], S30[1, 1])
         and proche(c[35], S30[2, 2]) and proche(c[1], S30[0, 1]) and proche(c[6], S30[0, 1]))
verifier("covariance_ros : cases 5, 30, 11, 31", proche(c[5], S30[0, 2]) and proche(c[30], S30[0, 2])
         and proche(c[11], S30[1, 2]) and proche(c[31], S30[1, 2]))
verifier("covariance_ros : z, roulis, tangage non nuls", min(c[14], c[21], c[28]) > 0)

print("\nTOUS LES TESTS PASSENT" if ok_total else "\nCERTAINS TESTS ECHOUENT")

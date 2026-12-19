#!/usr/bin/env python3
"""CDFL - TP propagation, etape 3 : le cas general (x, y, theta).

Module independant de ROS, utilise par le noeud odom_cov.py.
Unites : metres et radians.
"""
import math
import numpy as np


def modele(pose, ds_d, ds_g, b):
    """Modele d'odometrie (fourni) : nouvelle pose apres un pas."""
    x, y, th = pose
    ds = (ds_d + ds_g) / 2
    dth = (ds_d - ds_g) / b
    phi = th + dth / 2
    return np.array([x + ds * math.cos(phi), y + ds * math.sin(phi), th + dth])


def jacobiennes(theta, ds_d, ds_g, b):
    """Renvoie (Fp, Fu) evaluees avec le cap theta d'AVANT le pas.

    Fp : 3 lignes (x', y', theta'), 3 colonnes (x, y, theta)
    Fu : 3 lignes (x', y', theta'), 2 colonnes (ds_d, ds_g)
    """
    ds = (ds_d + ds_g) / 2
    dth = (ds_d - ds_g) / b
    phi = theta + dth / 2
    c, s = math.cos(phi), math.sin(phi)
    # >>> A COMPLETER (Q20, Q21 ; Q22 facultative : version exacte de Fu)
    # Ecrivez Fp (3 x 3) et Fu (3 x 2) a partir des tableaux du cours,
    # en utilisant c = cos(phi) et s = sin(phi).
    # Facultatif (Q22) : ajoutez dans Fu les termes en ds / (2 b).
    Fp = np.array([[1.0, 0.0, -ds * s],
                   [0.0, 1.0, ds * c],
                   [0.0, 0.0, 1.0]])
    k = ds / (2 * b)
    Fu = np.array([[c / 2 - k * s, c / 2 + k * s],
                   [s / 2 + k * c, s / 2 - k * c],
                   [1 / b, -1 / b]])
    # <<<
    return Fp, Fu


def propager(Sigma, theta, ds_d, ds_g, b, bruit):
    """Covariance de la pose apres un pas : Sigma' = Fp Sigma Fp^T + Fu Sigma_u Fu^T."""
    # >>> A COMPLETER (Q23)
    # 1) jacobiennes ; 2) Sigma_u (2 x 2, pensez a la valeur absolue) ;
    # 3) Fp @ Sigma @ Fp.T + Fu @ Sigma_u @ Fu.T
    Fp, Fu = jacobiennes(theta, ds_d, ds_g, b)
    Sigma_u = np.diag([bruit * abs(ds_d), bruit * abs(ds_g)])
    return Fp @ Sigma @ Fp.T + Fu @ Sigma_u @ Fu.T
    # <<<


def roues_depuis_odom(pose_avant, pose_apres, b):
    """Retrouve (ds_d, ds_g) a partir de deux poses successives publiees sur /odom (fourni).

    On calcule la rotation dth et l'avance ds le long du cap moyen, puis on
    inverse ds = (ds_d + ds_g) / 2 et dth = (ds_d - ds_g) / b.
    """
    x0, y0, t0 = pose_avant
    x1, y1, t1 = pose_apres
    dth = math.atan2(math.sin(t1 - t0), math.cos(t1 - t0))  # angle ramene dans ]-pi, pi]
    phi = t0 + dth / 2
    ds = (x1 - x0) * math.cos(phi) + (y1 - y0) * math.sin(phi)  # negatif si le robot recule
    return ds + b * dth / 2, ds - b * dth / 2


def covariance_ros(Sigma, petite=1e-6):
    """Range Sigma (3 x 3 : x, y, theta) dans les 36 cases de pose.covariance."""
    # >>> A COMPLETER (Q24)
    # Matrice 6 x 6 (ordre x, y, z, roulis, tangage, lacet), Sigma dans les lignes/colonnes 0, 1, 5,
    # petite valeur sur la diagonale pour z, roulis, tangage, puis C.flatten() en liste.
    C = np.diag([0.0, 0.0, petite, petite, petite, 0.0])
    i = [0, 1, 5]
    C[np.ix_(i, i)] = Sigma
    return C.flatten().tolist()
    # <<<

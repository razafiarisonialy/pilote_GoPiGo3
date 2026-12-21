"""Propagation de la covariance de l'odométrie — fonctions pures (sans ROS ni gopigo3)."""

import math

import numpy as np

VARIANCE_MIN = 1e-6


def jacobiennes(theta, ds_d, ds_g, e):
    """Jacobiennes (Fp, Fu) du pas ; theta est le cap d'avant le pas."""
    ds = (ds_d + ds_g) / 2
    phi = theta + (ds_d - ds_g) / (2 * e)
    c, s = math.cos(phi), math.sin(phi)
    k = ds / (2 * e)
    Fp = np.array([[1.0, 0.0, -ds * s],
                   [0.0, 1.0, ds * c],
                   [0.0, 0.0, 1.0]])
    Fu = np.array([[c / 2 - k * s, c / 2 + k * s],
                   [s / 2 + k * c, s / 2 - k * c],
                   [1 / e, -1 / e]])
    return Fp, Fu


def covariance_roues(ds_d, ds_g, bruit):
    """Covariance (2 x 2) des distances de roue : variance = bruit * distance."""
    return np.diag([bruit * abs(ds_d), bruit * abs(ds_g)])


def propager(Sigma, theta, ds_d, ds_g, e, bruit):
    """Covariance (3 x 3 : x, y, theta) de la pose après un pas."""
    Fp, Fu = jacobiennes(theta, ds_d, ds_g, e)
    return Fp @ Sigma @ Fp.T + Fu @ covariance_roues(ds_d, ds_g, bruit) @ Fu.T


def covariance_ros(Sigma):
    """Range Sigma (x, y, theta) dans les 36 cases de pose.covariance."""
    C = np.diag([0.0, 0.0, VARIANCE_MIN, VARIANCE_MIN, VARIANCE_MIN, 0.0])
    i = [0, 1, 5]
    C[np.ix_(i, i)] = Sigma
    return C.flatten().tolist()


def covariance_vitesse(ds_d, ds_g, e, dt, bruit):
    """Covariance de (v, w) rangée dans les 36 cases de twist.covariance."""
    J = np.array([[0.5, 0.5], [1 / e, -1 / e]]) / dt
    C = np.zeros((6, 6))
    i = [0, 5]
    C[np.ix_(i, i)] = J @ covariance_roues(ds_d, ds_g, bruit) @ J.T
    np.fill_diagonal(C, np.maximum(np.diag(C), VARIANCE_MIN))
    return C.flatten().tolist()

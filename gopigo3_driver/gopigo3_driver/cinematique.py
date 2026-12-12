"""Cinématique différentielle — fonctions pures (sans ROS ni gopigo3)."""

import math


def twist_vers_roues(v, w, r, e):
    """(v, w) du robot -> (wd, wg) vitesses de roue en rad/s."""
    wd = (v + w * e / 2) / r
    wg = (v - w * e / 2) / r
    return wd, wg


def roues_vers_twist(wd, wg, r, e):
    """(wd, wg) en rad/s -> (v, w) du robot."""
    v = r * (wd + wg) / 2
    w = r * (wd - wg) / e
    return v, w


def saturer(wd, wg, w_max):
    """Borne la plus grande roue à w_max en gardant le rapport entre les deux."""
    m = max(abs(wd), abs(wg))
    if m > w_max:
        k = w_max / m
        return wd * k, wg * k
    return wd, wg


def lacet_vers_quaternion(theta):
    """Rotation theta autour de z -> quaternion (qx, qy, qz, qw)."""
    return 0.0, 0.0, math.sin(theta / 2), math.cos(theta / 2)


def integrer_odometrie(x, y, theta, ds_d, ds_g, e):
    """Intègre la pose ; renvoie (x, y, theta, ds, dtheta), theta dans ]-pi, pi]."""
    ds = (ds_d + ds_g) / 2
    dtheta = (ds_d - ds_g) / e
    x += ds * math.cos(theta + dtheta / 2)
    y += ds * math.sin(theta + dtheta / 2)
    theta = math.atan2(math.sin(theta + dtheta), math.cos(theta + dtheta))
    return x, y, theta, ds, dtheta

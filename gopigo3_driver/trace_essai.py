"""Tracé des courbes d'un essai (annexe D du sujet TP5) : python3 trace_essai.py essai.csv."""

import sys

import numpy as np
import matplotlib.pyplot as plt

d = np.genfromtxt(sys.argv[1], delimiter=',', names=True)
t = d['t'] - d['t'][0]
fig, ax = plt.subplots(2, 3, figsize=(13, 6), sharex=True)
for j, (g, nom) in enumerate([('x', 'x (m)'), ('y', 'y (m)'), ('th', 'cap (rad)')]):
    ax[0, j].plot(t, d[g + '_odom'], label='odometrie')
    ax[0, j].plot(t, d[g + '_ekf'], label='EKF')
    ax[0, j].set_ylabel(nom)
    ax[1, j].plot(t, np.sqrt(d['var_' + g]))
    ax[1, j].set_ylabel('sigma ' + nom)
    ax[1, j].set_xlabel('temps (s)')
ax[0, 0].legend()
plt.tight_layout()
plt.show()

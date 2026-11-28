# API utile de la bibliothèque `gopigo3`

Bibliothèque Python de Dexter Industries (SPI vers la carte du robot).
Source : https://github.com/DexterInd/GoPiGo3 — exemples d'usage dans `examples/`
(ex. `Motor_Speed.py`, `Motor_Encoder.py`, `Read_Info.py`).

> N'est importable que sur le robot (Raspberry Pi). Le constructeur charge
> `~/.gpg3_config.json`, qui peut redéfinir diamètre de roue et entraxe — à consulter.

## Ouverture

```python
import gopigo3
gpg = gopigo3.GoPiGo3()          # ouvre la liaison SPI
```

## Moteurs

| Appel | Rôle |
|-------|------|
| `gpg.MOTOR_LEFT`, `gpg.MOTOR_RIGHT` | identifiants des moteurs (leur somme = les deux) |
| `gpg.set_motor_dps(port, dps)` | consigne de vitesse de roue en **degrés/s** (positif sur les deux = avance) |
| `gpg.get_motor_encoder(port)` | position cumulée de la roue, en **degrés entiers** |
| `gpg.reset_motor_encoder(port)` | remet un encodeur à zéro |
| `gpg.reset_all()` | arrête tout |

## Constantes (classe `GoPiGo3`, fichier `gopigo3.py`)

| Constante | Valeur | → mètres |
|-----------|--------|----------|
| `WHEEL_DIAMETER` | 66.5 mm | rayon ≈ **0.03325 m** |
| `WHEEL_BASE_WIDTH` | 117 mm | entraxe ≈ **0.117 m** |

Ces valeurs sont les **valeurs de départ** avant étalonnage (T7).

## Points d'attention (sécurité)

- Premiers essais : robot **sur cale**, roues dans le vide ; terminal prêt pour Ctrl-C.
- Ne **jamais** lancer deux drivers sur le même robot.
- Arrêt moteurs dans un bloc `finally` + `reset_all()` à la sortie du nœud.
- La carte **maintient la dernière consigne** reçue → d'où le watchdog du driver.

## Conversions utiles

- deg/s ↔ rad/s : `rad = deg · π/180`.
- Distance parcourue par une roue pour Δ° d'encodeur : `Δs = r · (Δ° · π/180)`.

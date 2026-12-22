"""Enregistreur d'essai : /odom et /odometry/filtered -> CSV (annexe C du sujet TP5)."""

import csv
import math
import sys

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from nav_msgs.msg import Odometry


def lacet(q):
    return math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y ** 2 + q.z ** 2))


class Enregistreur(Node):
    def __init__(self, fichier):
        super().__init__('enregistre_essai')
        self.f = open(fichier, 'w', newline='')
        self.w = csv.writer(self.f)
        self.w.writerow(['t', 'x_odom', 'y_odom', 'th_odom',
                         'x_ekf', 'y_ekf', 'th_ekf', 'var_x', 'var_y', 'var_th'])
        self.odom = None
        qos = qos_profile_sensor_data
        self.create_subscription(Odometry, '/odom', self.cb_odom, qos)
        self.create_subscription(Odometry, '/odometry/filtered', self.cb_ekf, qos)

    def cb_odom(self, m):
        self.odom = m

    def cb_ekf(self, m):
        if self.odom is None:
            return
        o, p, c = self.odom.pose.pose, m.pose.pose, m.pose.covariance
        t = m.header.stamp.sec + 1e-9 * m.header.stamp.nanosec
        self.w.writerow([t, o.position.x, o.position.y, lacet(o.orientation),
                         p.position.x, p.position.y, lacet(p.orientation),
                         c[0], c[7], c[35]])


def main():
    rclpy.init()
    n = Enregistreur(sys.argv[1] if len(sys.argv) > 1 else 'essai.csv')
    try:
        rclpy.spin(n)
    except KeyboardInterrupt:
        n.f.close()


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""CDFL - TP propagation : noeud odom_cov.

Ecoute /odom (publie par votre noeud pilote ou par la simulation), propage la
covariance de la pose a chaque message, et republie la meme odometrie AVEC sa
covariance sur /odom_cov. RViz2 affiche alors l'ellipse.

Lancement :
  python3 odom_cov.py --ros-args -p entraxe:=0.117 -p bruit:=1e-4
  (simulation TurtleBot3 Waffle Pi : -p entraxe:=0.287 -p use_sim_time:=true)
"""
import math
import numpy as np
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry

from covariance import propager, roues_depuis_odom, covariance_ros


def cap_depuis_quaternion(q):
    """Lacet (rad) d'un quaternion geometry_msgs/Quaternion."""
    return math.atan2(2.0 * (q.w * q.z + q.x * q.y), 1.0 - 2.0 * (q.y * q.y + q.z * q.z))


class OdomCov(Node):
    def __init__(self):
        super().__init__("odom_cov")
        self.b = self.declare_parameter("entraxe", 0.117).value
        self.bruit = self.declare_parameter("bruit", 1e-4).value
        self.saut_max = self.declare_parameter("saut_max", 0.3).value   # m : au-dela, on considere un redemarrage
        self.pose_prec = None
        self.Sigma = np.zeros((3, 3))
        self.pub = self.create_publisher(Odometry, "/odom_cov", 10)
        self.create_subscription(Odometry, "/odom", self.recevoir, 10)
        self.get_logger().info(f"odom_cov : entraxe = {self.b} m, bruit = {self.bruit} m")

    def recevoir(self, msg):
        p = msg.pose.pose
        pose = (p.position.x, p.position.y, cap_depuis_quaternion(p.orientation))

        if self.pose_prec is not None:
            saut = math.hypot(pose[0] - self.pose_prec[0], pose[1] - self.pose_prec[1])
            if saut > self.saut_max:
                self.get_logger().warn("Saut de l'odometrie (redemarrage ?) : covariance remise a zero")
                self.Sigma = np.zeros((3, 3))
            else:
                # >>> A COMPLETER (Q27)
                # 1) ds_d, ds_g avec roues_depuis_odom(...)
                # 2) self.Sigma = propager(...) avec le cap d'AVANT le pas
                ds_d, ds_g = roues_depuis_odom(self.pose_prec, pose, self.b)
                self.Sigma = propager(self.Sigma, self.pose_prec[2], ds_d, ds_g, self.b, self.bruit)
                # <<<
        self.pose_prec = pose

        sortie = Odometry()
        sortie.header = msg.header
        sortie.child_frame_id = msg.child_frame_id
        sortie.pose.pose = msg.pose.pose
        sortie.twist = msg.twist
        # >>> A COMPLETER (Q28)
        # Remplissez sortie.pose.covariance avec covariance_ros(...)
        sortie.pose.covariance = covariance_ros(self.Sigma)
        # <<<
        self.pub.publish(sortie)


def main():
    rclpy.init()
    noeud = OdomCov()
    try:
        rclpy.spin(noeud)
    except KeyboardInterrupt:
        pass
    noeud.destroy_node()
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()

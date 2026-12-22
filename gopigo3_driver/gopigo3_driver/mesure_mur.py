"""Nœud mesure_mur : ajuste une droite sur le mur (/scan) -> x et cap θ sur /position_mur."""

import math

import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.time import Time
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import PoseWithCovarianceStamped


class MesureMur(Node):
    def __init__(self):
        super().__init__('mesure_mur')
        self.declare_parameter('distance_mur', 2.50)  # D (m), au metre ruban
        self.declare_parameter('x_laser', 0.045)      # laser dans base_link (m)
        self.declare_parameter('demi_fenetre', 20.0)  # degres
        self.declare_parameter('var_x', 0.0)          # m^2 (exercice 5)
        self.declare_parameter('var_theta', 0.0)      # rad^2 (exercice 5)
        self.declare_parameter('periode', 2.0)        # s entre deux mesures
        self.declare_parameter('residu_max', 0.03)    # m, au-dela : rejet
        self.declare_parameter('actif', True)

        self.pub = self.create_publisher(
            PoseWithCovarianceStamped, '/position_mur', 10)
        self.create_subscription(LaserScan, '/scan', self.cb_scan,
                                 qos_profile_sensor_data)
        self.t_derniere = None

    def p(self, nom):
        return self.get_parameter(nom).value

    def cb_scan(self, scan):
        if not self.p('actif'):
            return
        t = Time.from_msg(scan.header.stamp)
        if (self.t_derniere is not None and
                (t - self.t_derniere).nanoseconds * 1e-9 < self.p('periode')):
            return

        # 1. Points de la fenetre, en coordonnees cartesiennes (repere laser)
        r = np.array(scan.ranges)
        ang = scan.angle_min + scan.angle_increment * np.arange(len(r))
        h = math.radians(self.p('demi_fenetre'))
        ok = ((np.abs(ang) <= h) & np.isfinite(r)
              & (r > scan.range_min) & (r < scan.range_max))
        if ok.sum() < 20:
            return
        px = r[ok] * np.cos(ang[ok])
        py = r[ok] * np.sin(ang[ok])

        # 2. Ajuster la droite px = a + b * py (polyfit renvoie [pente, ordonnee])
        b, a = np.polyfit(py, px, 1)

        # 3. Rejet par le residu (ecart a la droite ajustee)
        residu = float(np.std(px - (a + b * py)))
        if residu > self.p('residu_max'):
            return

        # 4. rho (distance perpendiculaire laser->mur), theta (cap), x
        rho = a / math.sqrt(1.0 + b * b)
        theta = -math.atan(b)
        x = self.p('distance_mur') - rho - self.p('x_laser') * math.cos(theta)

        msg = PoseWithCovarianceStamped()
        msg.header.stamp = scan.header.stamp
        msg.header.frame_id = 'odom'
        # 5. Pose (x, lacet theta) et covariances
        msg.pose.pose.position.x = x
        msg.pose.pose.orientation.z = math.sin(theta / 2.0)
        msg.pose.pose.orientation.w = math.cos(theta / 2.0)
        msg.pose.covariance[0] = self.p('var_x')       # case (x, x)
        msg.pose.covariance[35] = self.p('var_theta')  # case (lacet, lacet)
        self.pub.publish(msg)
        self.t_derniere = t


def main(args=None):
    rclpy.init(args=args)
    node = MesureMur()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()

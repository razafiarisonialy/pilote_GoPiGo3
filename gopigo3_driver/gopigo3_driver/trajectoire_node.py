"""Nœud trajectoire : parcours en boucle ouverte, bilan odométrique."""

import math

import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist


class Trajectoire(Node):
    def __init__(self):
        super().__init__('trajectoire')
        self.declare_parameter('forme', 'ligne')
        self.declare_parameter('longueur', 0.5)
        self.declare_parameter('vitesse', 0.10)
        self.declare_parameter('vitesse_ang', 0.5)
        self.declare_parameter('sens', 1)
        self.declare_parameter('tours', 2.0)
        self.declare_parameter('rate', 20.0)
        self.forme = self.get_parameter('forme').value
        self.longueur = self.get_parameter('longueur').value
        self.vitesse = self.get_parameter('vitesse').value
        self.vitesse_ang = self.get_parameter('vitesse_ang').value
        self.sens = self.get_parameter('sens').value
        self.tours = self.get_parameter('tours').value
        rate = self.get_parameter('rate').value

        self.pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.create_subscription(Odometry, 'odom', self.cb_odom, 10)

        self.demarre = False
        self.fini = False
        self.x = self.y = 0.0
        self.create_timer(1.0 / rate, self.cb_timer)

    def _segments(self):
        pause = (0.0, 0.0, 0.5)
        w = self.sens * self.vitesse_ang
        if self.forme == 'rotation':
            return [(0.0, w, self.tours * 2 * math.pi / self.vitesse_ang), pause]
        if self.forme == 'carre':
            avancer = (self.vitesse, 0.0, self.longueur / self.vitesse)
            tourner = (0.0, w, (math.pi / 2) / self.vitesse_ang)
            return [avancer, pause, tourner, pause] * 4
        return [(self.vitesse, 0.0, self.longueur / self.vitesse), pause]

    def cb_odom(self, msg):
        qz = msg.pose.pose.orientation.z
        qw = msg.pose.pose.orientation.w
        yaw = 2 * math.atan2(qz, qw)
        x = msg.pose.pose.position.x
        y = msg.pose.pose.position.y
        if not self.demarre:
            self.x0, self.y0, self.theta0 = x, y, yaw
            self.prev_yaw = yaw
            self.angle_cumule = 0.0
            self.segments = self._segments()
            self.seg = 0
            self.seg_debut = self.get_clock().now()
            self.demarre = True
        else:
            self.angle_cumule += math.atan2(math.sin(yaw - self.prev_yaw),
                                            math.cos(yaw - self.prev_yaw))
            self.prev_yaw = yaw
        self.x, self.y = x, y

    def cb_timer(self):
        if self.fini or not self.demarre:
            return
        ecoule = (self.get_clock().now() - self.seg_debut).nanoseconds * 1e-9
        v, w, duree = self.segments[self.seg]
        if ecoule >= duree:
            self.seg += 1
            self.seg_debut = self.get_clock().now()
            if self.seg >= len(self.segments):
                self._terminer()
                return
            v, w, duree = self.segments[self.seg]
        cmd = Twist()
        cmd.linear.x = v
        cmd.angular.z = w
        self.pub.publish(cmd)

    def _terminer(self):
        self.pub.publish(Twist())
        dx = math.cos(self.theta0) * (self.x - self.x0) + math.sin(self.theta0) * (self.y - self.y0)
        dy = -math.sin(self.theta0) * (self.x - self.x0) + math.cos(self.theta0) * (self.y - self.y0)
        self.get_logger().info(
            f'Bilan : dx={dx:.3f} m, dy={dy:.3f} m, '
            f'angle cumulé={math.degrees(self.angle_cumule):.1f} deg')
        self.fini = True
        rclpy.shutdown()


def main(args=None):
    rclpy.init(args=args)
    node = Trajectoire()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

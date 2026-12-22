"""Nœud driver : /cmd_vel -> moteurs du GoPiGo3 (SPI)."""

import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

import gopigo3

from gopigo3_driver.cinematique import twist_vers_roues, saturer


class Driver(Node):
    def __init__(self):
        super().__init__('gopigo3_driver')
        self.declare_parameter('wheel_radius', 0.03325)
        self.declare_parameter('wheel_separation', 0.117)
        self.declare_parameter('max_wheel_speed', 600.0)
        self.declare_parameter('cmd_timeout', 0.5)
        self.declare_parameter('watchdog_rate', 20.0)
        self.r = self.get_parameter('wheel_radius').value
        self.e = self.get_parameter('wheel_separation').value
        self.max_dps = self.get_parameter('max_wheel_speed').value
        self.cmd_timeout = self.get_parameter('cmd_timeout').value
        rate = self.get_parameter('watchdog_rate').value

        self.gpg = gopigo3.GoPiGo3()
        self._stop()

        self.en_mouvement = False
        self.last_cmd = self.get_clock().now()

        self.create_subscription(Twist, 'cmd_vel', self.cb_cmd, 10)
        self.create_timer(1.0 / rate, self.cb_watchdog)

    def _stop(self):
        self.gpg.set_motor_dps(self.gpg.MOTOR_LEFT, 0)
        self.gpg.set_motor_dps(self.gpg.MOTOR_RIGHT, 0)

    def cb_cmd(self, msg):
        wd, wg = twist_vers_roues(msg.linear.x, msg.angular.z, self.r, self.e)
        dps_d, dps_g = saturer(math.degrees(wd), math.degrees(wg), self.max_dps)
        self.gpg.set_motor_dps(self.gpg.MOTOR_RIGHT, dps_d)
        self.gpg.set_motor_dps(self.gpg.MOTOR_LEFT, dps_g)
        self.last_cmd = self.get_clock().now()
        self.en_mouvement = dps_d != 0 or dps_g != 0

    def cb_watchdog(self):
        if not self.en_mouvement:
            return
        age = (self.get_clock().now() - self.last_cmd).nanoseconds * 1e-9
        if age > self.cmd_timeout:
            self.get_logger().warn('cmd_vel expiré : arrêt des moteurs')
            self._stop()
            self.en_mouvement = False

    def arreter(self):
        self._stop()
        self.gpg.reset_all()


def main(args=None):
    rclpy.init(args=args)
    node = Driver()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.arreter()
        node.destroy_node()
        rclpy.try_shutdown()

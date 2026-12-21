"""Nœud odométrie : encodeurs -> /odom, TF odom->base_footprint, /joint_states."""

import math

import numpy as np
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from sensor_msgs.msg import JointState
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster

import gopigo3

from gopigo3_driver.cinematique import integrer_odometrie, lacet_vers_quaternion
from gopigo3_driver.covariance import covariance_ros, covariance_vitesse, propager


class Odometrie(Node):
    def __init__(self):
        super().__init__('gopigo3_odometry')
        self.declare_parameter('wheel_radius', 0.03325)
        self.declare_parameter('wheel_separation', 0.117)
        self.declare_parameter('bruit', 1e-4)
        self.declare_parameter('rate', 20.0)
        self.declare_parameter('odom_frame', 'odom')
        self.declare_parameter('base_frame', 'base_footprint')
        self.declare_parameter('publish_tf', True)
        self.r = self.get_parameter('wheel_radius').value
        self.e = self.get_parameter('wheel_separation').value
        self.bruit = self.get_parameter('bruit').value
        rate = self.get_parameter('rate').value
        self.odom_frame = self.get_parameter('odom_frame').value
        self.base_frame = self.get_parameter('base_frame').value
        self.publish_tf = self.get_parameter('publish_tf').value

        self.gpg = gopigo3.GoPiGo3()
        self.gpg.reset_motor_encoder(self.gpg.MOTOR_LEFT)
        self.gpg.reset_motor_encoder(self.gpg.MOTOR_RIGHT)
        self.enc_d = self.gpg.get_motor_encoder(self.gpg.MOTOR_RIGHT)
        self.enc_g = self.gpg.get_motor_encoder(self.gpg.MOTOR_LEFT)

        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0
        self.Sigma = np.zeros((3, 3))
        self.last_time = self.get_clock().now()

        self.pub_odom = self.create_publisher(Odometry, 'odom', 10)
        self.pub_joints = self.create_publisher(JointState, 'joint_states', 10)
        self.tf = TransformBroadcaster(self)
        self.create_timer(1.0 / rate, self.cb)

    def cb(self):
        now = self.get_clock().now()
        enc_d = self.gpg.get_motor_encoder(self.gpg.MOTOR_RIGHT)
        enc_g = self.gpg.get_motor_encoder(self.gpg.MOTOR_LEFT)
        ds_d = self.r * math.radians(enc_d - self.enc_d)
        ds_g = self.r * math.radians(enc_g - self.enc_g)
        self.enc_d, self.enc_g = enc_d, enc_g

        dt = (now - self.last_time).nanoseconds * 1e-9
        self.last_time = now

        self.Sigma = propager(self.Sigma, self.theta, ds_d, ds_g, self.e, self.bruit)
        self.x, self.y, self.theta, ds, dtheta = integrer_odometrie(
            self.x, self.y, self.theta, ds_d, ds_g, self.e)

        stamp = now.to_msg()
        qx, qy, qz, qw = lacet_vers_quaternion(self.theta)

        odom = Odometry()
        odom.header.stamp = stamp
        odom.header.frame_id = self.odom_frame
        odom.child_frame_id = self.base_frame
        odom.pose.pose.position.x = self.x
        odom.pose.pose.position.y = self.y
        odom.pose.pose.orientation.x = qx
        odom.pose.pose.orientation.y = qy
        odom.pose.pose.orientation.z = qz
        odom.pose.pose.orientation.w = qw
        odom.pose.covariance = covariance_ros(self.Sigma)
        if dt > 0:
            odom.twist.twist.linear.x = ds / dt
            odom.twist.twist.angular.z = dtheta / dt
            odom.twist.covariance = covariance_vitesse(ds_d, ds_g, self.e, dt, self.bruit)
        self.pub_odom.publish(odom)

        if self.publish_tf:
            t = TransformStamped()
            t.header.stamp = stamp
            t.header.frame_id = self.odom_frame
            t.child_frame_id = self.base_frame
            t.transform.translation.x = self.x
            t.transform.translation.y = self.y
            t.transform.rotation.x = qx
            t.transform.rotation.y = qy
            t.transform.rotation.z = qz
            t.transform.rotation.w = qw
            self.tf.sendTransform(t)

        js = JointState()
        js.header.stamp = stamp
        js.name = ['wheel_left_joint', 'wheel_right_joint']
        js.position = [math.radians(enc_g), math.radians(enc_d)]
        self.pub_joints.publish(js)


def main(args=None):
    rclpy.init(args=args)
    node = Odometrie()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()

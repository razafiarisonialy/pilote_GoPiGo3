# Référence ROS 2 (Jazzy) — patterns du projet

Source de vérité pour écrire nœuds, launch et packages. Patterns repris du sujet et
de la doc officielle. **Les agents `ros2-builder` / `ros2-verificateur` s'y réfèrent.**

Doc officielle :
- Tutoriels Jazzy : https://docs.ros.org/en/jazzy/Tutorials.html
  (« Writing a simple publisher and subscriber (Python) », « URDF », « Launch »)
- REP-103 (unités, repères) : https://ros.org/reps/rep-0103.html
- REP-105 (frames `odom`, `base_link`) : https://ros.org/reps/rep-0105.html

### URDF / xacro (T1)
- Visual : https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Visual-Robot-Model-with-URDF-from-Scratch.html
- Joints (movable) : https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Movable-Robot-Model-with-URDF.html
- Physical / collision : https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Adding-Physical-and-Collision-Properties-to-a-URDF-Model.html
- Xacro : https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Using-Xacro-to-Clean-Up-a-URDF-File.html
- GoPiGo3 (STL dans `Hardware/`) : https://github.com/DexterInd/GoPiGo3

---

## Nœud rclpy minimal

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class Ecouteur(Node):
    def __init__(self):
        super().__init__('ecouteur')                  # nom du nœud
        self.declare_parameter('gain', 1.0)           # paramètre + défaut
        self.gain = self.get_parameter('gain').value
        self.create_subscription(Twist, 'cmd_vel', self.cb, 10)
        self.pub = self.create_publisher(Twist, 'cmd_out', 10)
        self.create_timer(0.1, self.cb_timer)         # 10 Hz

    def cb(self, msg):
        self.get_logger().info(f'v = {msg.linear.x:.2f}')

    def cb_timer(self):
        t = self.get_clock().now()                    # instant courant
        self.pub.publish(Twist())


def main(args=None):
    rclpy.init(args=args)
    node = Ecouteur()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()                          # sans erreur après Ctrl-C
```

- Différence de deux instants → durée : `(t1 - t0).nanoseconds * 1e-9` (secondes).
- Arrêt matériel propre : mettre l'arrêt dans un bloc `try/finally` autour de `spin`.

## Paramètres

- Déclarer : `self.declare_parameter('nom', defaut)` ; lire : `self.get_parameter('nom').value`.
- Au lancement : `--ros-args -p gain:=2.0` ou `--params-file f.yaml`.
- À chaud : `ros2 param set /noeud gain 2.0` ; lire : `ros2 param get /noeud gain`.

## Fichier de paramètres YAML

```yaml
nom_du_noeud:
  ros__parameters:
    wheel_radius: 0.03325
    wheel_separation: 0.117
```

Le `name` du nœud dans le launch **doit** correspondre à la clé du YAML.

## setup.py (ament_python)

```python
from glob import glob

entry_points={
    'console_scripts': [
        'driver = gopigo3_driver.driver_node:main',
        'odometry = gopigo3_driver.odometry_node:main',
        'trajectoire = gopigo3_driver.trajectoire_node:main',
    ],
},
data_files=[
    ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
    ('share/' + package_name, ['package.xml']),
    ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ('share/' + package_name + '/config', glob('config/*.yaml')),
],
```

Ajouter un exécutable ou un fichier installé → nouveau `colcon build`.

## Fichier launch Python

```python
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    share = get_package_share_directory('mon_package')
    fichier = os.path.join(share, 'urdf', 'robot.urdf.xacro')
    desc = ParameterValue(Command(['xacro ', fichier]), value_type=str)
    return LaunchDescription([
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': desc}]),
        Node(package='rviz2', executable='rviz2', arguments=['-d', 'config.rviz']),
    ])
```

- `value_type=str` est **indispensable** : sinon l'URDF est interprété comme du YAML.
- Autres nœuds : `parameters=[fichier_yaml]`, `name='...'` (= clé YAML), `output='screen'`.

## URDF / xacro

```xml
<robot name="exemple" xmlns:xacro="http://www.ros.org/wiki/xacro">
  <xacro:property name="l" value="0.10"/>
  <link name="base_link"/>
  <xacro:macro name="roue" params="nom y">
    <link name="${nom}_link">
      <visual>
        <origin xyz="0 0 0" rpy="${pi/2} 0 0"/>
        <geometry><cylinder radius="0.02" length="${l}"/></geometry>
      </visual>
    </link>
    <joint name="${nom}_joint" type="continuous">
      <parent link="base_link"/><child link="${nom}_link"/>
      <origin xyz="0 ${y} 0" rpy="0 0 0"/><axis xyz="0 1 0"/>
    </joint>
  </xacro:macro>
  <xacro:roue nom="gauche" y="0.05"/>
</robot>
```

- `joint fixed` : transformation constante (→ /tf_static).
- `joint continuous` : rotation illimitée autour de `<axis>`, angle fourni par /joint_states (→ /tf).
- `robot_state_publisher` lit l'URDF (param `robot_description`), publie /tf_static (fixes)
  et /tf (mobiles, à partir de /joint_states).
- Vérif hors-ligne : `xacro f.urdf.xacro > /tmp/g.urdf && check_urdf /tmp/g.urdf`.

## TF — diffusion (odométrie)

```python
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped

self.tf = TransformBroadcaster(self)
t = TransformStamped()
t.header.stamp = now           # MÊME horodatage que /odom
t.header.frame_id = 'odom'
t.child_frame_id = 'base_footprint'
# t.transform.translation / rotation ...
self.tf.sendTransform(t)
```

- Quaternion d'un lacet θ (autour de z) : `(0, 0, sin(θ/2), cos(θ/2))`.
- Odom, TF et joint_states d'un même cycle portent **un seul** horodatage.

## Messages utilisés

| Type | Topic | Champs clés |
|------|-------|-------------|
| `geometry_msgs/Twist` | `/cmd_vel` | `linear.x` (v, m/s), `angular.z` (ω, rad/s) |
| `nav_msgs/Odometry` | `/odom` | `header.frame_id`, `child_frame_id`, `pose.pose`, `twist.twist` |
| `sensor_msgs/JointState` | `/joint_states` | `name[]`, `position[]` (rad) |

## Inspection

```
ros2 pkg list | grep gopigo3
ros2 run tf2_tools view_frames          # arbre TF -> frames_*.pdf
ros2 run tf2_ros tf2_echo base_footprint laser
ros2 topic hz /odom
ros2 topic echo /odom --once
ros2 run rqt_graph rqt_graph
```

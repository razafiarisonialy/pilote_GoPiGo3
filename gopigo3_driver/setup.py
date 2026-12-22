from glob import glob

from setuptools import find_packages, setup

package_name = 'gopigo3_driver'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/config', glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='pi',
    maintainer_email='pi@todo.todo',
    description='Pilotage, odométrie avec covariance et trajectoires du GoPiGo3.',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'driver = gopigo3_driver.driver_node:main',
            'odometry = gopigo3_driver.odometry_node:main',
            'trajectoire = gopigo3_driver.trajectoire_node:main',
            'mesure_mur = gopigo3_driver.mesure_mur:main',
            'enregistre_essai = gopigo3_driver.enregistre_essai:main',
        ],
    },
)

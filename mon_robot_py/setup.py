from glob import glob
import os

from setuptools import find_packages, setup

package_name = 'mon_robot_py'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*.urdf')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='root',
    maintainer_email='root@todo.todo',
    description='Pantographe 5 barres : MGD/MGI, noeuds ROS 2 et simulation',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'doubler = mon_robot_py.doubler:main',
            'five_bar_node = mon_robot_py.five_bar_node:main',
            'five_bar_ik = mon_robot_py.five_bar_ik:main',
            'five_bar_passive = mon_robot_py.five_bar_passive:main',
        ],
    },
)

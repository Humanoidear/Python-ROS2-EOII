from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'my_turtle_pkg_action'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/action', glob(os.path.join('action', '*.action'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='alex',
    maintainer_email='alex@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'turtle_spawn = my_turtle_pkg_action.turtle_spawn:main',
            'turtle_follower = my_turtle_pkg_action.turtle_follower:main',
            'turtle_info_action_server = my_turtle_pkg_action.turtle_info_action_server:main',
            'turtle_info_client = my_turtle_pkg_action.turtle_info_client:main',
        ],
    },
)

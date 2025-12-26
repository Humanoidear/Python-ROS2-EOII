from setuptools import find_packages, setup

package_name = 'my_turtle_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['my_turtle_pkg/launch/turtle_system_launch.py']),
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
            'turtle_spawn = my_turtle_pkg.turtle_spawn:main',
            'turtle_follower = my_turtle_pkg.turtle_follower:main',
            'turtle_info_server = my_turtle_pkg.turtle_info_server:main',
            'turtle_info_client = my_turtle_pkg.turtle_info_client:main',
        ],
    },
)

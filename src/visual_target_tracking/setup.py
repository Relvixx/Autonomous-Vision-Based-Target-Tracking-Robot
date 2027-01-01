from setuptools import find_packages, setup

package_name = 'visual_target_tracking'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),

        ('share/' + package_name,
            ['package.xml']),

        ('share/' + package_name + '/config',
            ['config/tracking.yaml',
            'config/bridge.yaml']),

        ('share/' + package_name + '/worlds',
            ['worlds/first_world.sdf']),

        ('share/' + package_name + '/launch',
            ['launch/tracking.launch.py']),
        
        ('share/' + package_name + '/launch',
            ['launch/tracking.launch.py',
            'launch/simulation.launch.py']),
    ],
    
    
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Rahul Chaudhari',
    maintainer_email='Relvixx89@gmail.com',
    description='Configurable synthetic target publisher and direction-classification nodes for ROS 2.',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'target_publisher = visual_target_tracking.target_publisher:main',
            'direction_subscriber = visual_target_tracking.direction_subscriber:main',
            'camera_subscriber = visual_target_tracking.camera_subscriber:main',
        ],
    },
)

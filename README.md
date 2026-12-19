# Autonomous Vision-Based Target Tracking Robot

A simulation-first robotics software engineering project focused on autonomous visual target tracking using ROS 2, Python, OpenCV, and Gazebo.

## Current Development Status

**M1 — Configurable ROS 2 Communication Prototype**

The project currently implements a modular ROS 2 communication system using structured synthetic target observations, configurable parameters, detection-loss handling, and coordinated node launch.

## Implemented Features

- Custom ROS 2 `TargetInfo` message.
- Timestamped synthetic target observations.
- Direction classification with input validation.
- Explicit target-loss and recovery handling.
- Configurable publishing frequency and deadband.
- Image-width-aware direction classification.
- YAML-based configuration.
- Single-command ROS 2 launch.
- Graceful node shutdown.

## System Architecture

```text
                 tracking.launch.py
                         |
                  tracking.yaml
                         |
           +-------------+-------------+
           |                           |
           v                           v
    Target Publisher          Direction Subscriber
           |                           ^
           +------ /target_info -------+
                    TargetInfo
```

The publisher currently generates synthetic observations. The subscriber classifies each observation as LEFT, CENTER, RIGHT, INVALID, or NO_TARGET.

## Technology Stack

| Technology | Status |
|---|---|
| Ubuntu 24.04 LTS | In use |
| ROS 2 Jazzy | In use |
| Python 3.12 | In use |
| rclpy | In use |
| Colcon | In use |
| OpenCV | Planned |
| Gazebo Harmonic | Planned |

## Repository Structure

```text
.
├── .gitignore
├── README.md
└── src/
    ├── visual_target_tracking/
    │   ├── config/
    │   │   └── tracking.yaml
    │   ├── launch/
    │   │   └── tracking.launch.py
    │   ├── visual_target_tracking/
    │   │   ├── __init__.py
    │   │   ├── target_publisher.py
    │   │   └── direction_subscriber.py
    │   ├── package.xml
    │   ├── setup.py
    │   └── setup.cfg
    └── visual_target_tracking_interfaces/
        ├── msg/
        │   └── TargetInfo.msg
        ├── CMakeLists.txt
        └── package.xml
```

## Custom Message Interface

Topic: `/target_info`

Message type: `visual_target_tracking_interfaces/msg/TargetInfo`

```text
std_msgs/Header header
bool detected
float32 center_x
float32 center_y
float32 bbox_area
uint32 image_width
uint32 image_height
```

When `detected` is false, the subscriber disregards the target coordinates and reports `NO_TARGET`.

## Configurable Parameters

| Node | Parameter | Code default | Current YAML value |
|---|---|---:|---:|
| target_publisher | publish_period_sec | 1.0 s | 0.5 s |
| direction_subscriber | deadband_px | 30.0 px | 40.0 px |

Configuration file: `config/tracking.yaml`

## Direction Classification

The direction boundaries are calculated using the received image width and the configured deadband.

```text
center = image_width / 2
left_boundary = center - deadband
right_boundary = center + deadband
```

This allows classification to adapt to different image resolutions.

## Build and Run

Source ROS 2 Jazzy and build from the repository root.

```bash
source /opt/ros/jazzy/setup.zsh

colcon build --packages-up-to visual_target_tracking

source install/local_setup.zsh
```

For Bash, use the corresponding `.bash` setup scripts.

### Launch the System

```bash
ros2 launch visual_target_tracking tracking.launch.py
```

This starts both nodes and loads their installed YAML configuration.

### Verify the System

```bash
ros2 node list
ros2 topic info /target_info
ros2 topic echo /target_info
ros2 topic hz /target_info
```

### Inspect Parameters

```bash
ros2 param get /target_publisher publish_period_sec
ros2 param get /direction_subscriber deadband_px
```

## Testing and Validation

| Test | Observed result |
|---|---|
| M0 baseline classification tests | 14/14 passed |
| Custom message generation and import | Passed |
| Custom message communication | Passed |
| Default publishing period | 1.0 s |
| Measured default reception frequency | 1.000 Hz |
| Modified publishing period | 0.5 s |
| Measured modified reception frequency | 2.000 Hz |
| Configurable deadband | Passed |
| Image widths of 640 and 800 pixels | Passed for tested observations |
| Simulated target loss | NO_TARGET reported |
| Target recovery | Classification resumed |
| YAML configuration loading | Passed |
| Coordinated launch | Passed |
| Graceful shutdown | Both processes exited cleanly |

These results are based on manually executed tests and observed terminal outputs. They do not establish hard real-time performance, physical robot reliability, or general robustness.

## Current Limitations

- Observations are synthetic rather than camera-derived.
- The system produces direction classifications, not velocity commands.
- Bounding box area does not currently represent a measured target.
- Parameter validation and malformed-input handling require further testing and improvement.
- Stale-data watchdog and motion supervision are not yet implemented.
- Gazebo integration and physical robot evaluation remain pending.

## Development Roadmap

| Milestone | Description | Status |
|---|---|---|
| M0 | Synthetic target tracking | Completed |
| M1 | Configurable ROS 2 communication | Completed |
| M2 | OpenCV target detection | Planned |
| M3 | Gazebo simulation and sensor integration | Planned |
| M4 | Closed-loop visual tracking | Planned |
| M5 | Robustness and experimental evaluation | Planned |
| M6 | Optional advanced extensions | Future exploration |

## Author

**Rahul Chaudhari**  
B.Tech — Automation and Robotics

## License

Apache License 2.0.
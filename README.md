# Autonomous Vision-Based Target Tracking Robot

An incremental robotics software engineering project focused on developing an autonomous visual target tracking system using ROS 2, Python, OpenCV, and Gazebo.

## Project Overview

The objective of this project is to develop a simulated mobile robot capable of detecting a visual target, aligning itself with the target, and maintaining an appropriate following distance.

The system is being developed incrementally, beginning with synthetic target coordinates and ROS 2 communication before introducing computer vision, feedback control, and simulation-based evaluation.

## Current Development Status

**Milestone M0 — Synthetic Target Tracking Prototype**

The initial prototype implements a two-node ROS 2 architecture for publishing synthetic target coordinates and classifying their horizontal positions.

### Implemented Features

- Synthetic target coordinate publisher.
- ROS 2 subscriber with direction classification.
- Deterministic test coordinate generation.
- Input validation and boundary handling.
- Periodic message publishing at approximately 1 Hz.
- Independent subscriber testing using ROS 2 CLI tools.

## System Architecture

```text
+--------------------------+
|     Target Publisher     |
|                          |
|  Synthetic Coordinates   |
+------------+-------------+
             |
             v
        /target_x
    std_msgs/msg/Int32
             |
             v
+--------------------------+
|   Direction Subscriber   |
|                          |
|     Input Validation     |
|  Direction Classification|
+------------+-------------+
             |
             v
 LEFT / CENTER / RIGHT / INVALID
```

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
    └── visual_target_tracking/
        ├── LICENSE
        ├── package.xml
        ├── setup.py
        ├── setup.cfg
        ├── resource/
        ├── test/
        └── visual_target_tracking/
            ├── __init__.py
            ├── target_publisher.py
            └── direction_subscriber.py
```

Generated build, installation, and log directories are excluded from Git tracking.

## ROS 2 Interfaces

| Component | Description |
|---|---|
| Publisher node | `target_publisher` |
| Subscriber node | `direction_subscriber` |
| Topic | `/target_x` |
| Message type | `std_msgs/msg/Int32` |
| Publishing interval | 1 second |

The generic `Int32` message is used for the initial communication prototype. A semantically meaningful custom observation message is planned for a later milestone.

## Direction Classification

The current prototype assumes a fixed image width of 640 pixels.

| Horizontal Coordinate | Classification |
|---|---|
| 0–289 | LEFT |
| 290–350 | CENTER |
| 351–639 | RIGHT |
| Outside 0–639 | INVALID |

The center region provides an initial deadband for future alignment control.

## Build and Run

### 1. Source ROS 2

For Zsh:

```bash
source /opt/ros/jazzy/setup.zsh
```

For Bash, use `setup.bash` instead.

### 2. Build the Package

Run the following command from the repository root:

```bash
colcon build --packages-select visual_target_tracking
```

### 3. Source the Workspace

```bash
source install/local_setup.zsh
```

For Bash, use `install/local_setup.bash` instead.

### 4. Run the Publisher

In the first sourced terminal:

```bash
ros2 run visual_target_tracking target_publisher
```

### 5. Run the Subscriber

In a second terminal, source ROS 2 and the workspace again, then run:

```bash
ros2 run visual_target_tracking direction_subscriber
```

### Example Output

```text
Target x: 0 | Direction: LEFT
Target x: 289 | Direction: LEFT
Target x: 290 | Direction: CENTER
Target x: 320 | Direction: CENTER
Target x: 350 | Direction: CENTER
Target x: 351 | Direction: RIGHT
Target x: 639 | Direction: RIGHT
Target x: -1 | Direction: INVALID
Target x: 640 | Direction: INVALID
```

## Testing and Validation

The prototype was manually evaluated using ROS 2 CLI tools and deterministic boundary test cases.

| Test Input | Expected Output | Result |
|---:|---|---|
| 0 | LEFT | PASS |
| 289 | LEFT | PASS |
| 290 | CENTER | PASS |
| 320 | CENTER | PASS |
| 350 | CENTER | PASS |
| 351 | RIGHT | PASS |
| 639 | RIGHT | PASS |
| -1 | INVALID | PASS |
| 640 | INVALID | PASS |
| 150 | LEFT | PASS |
| 300 | CENTER | PASS |
| 500 | RIGHT | PASS |
| -50 | INVALID | PASS |
| 999 | INVALID | PASS |

### Validation Summary

| Metric | Observed Result |
|---|---|
| Classification tests | 14/14 passed |
| Message reception rate | Approximately 1.000 Hz |
| Publisher-subscriber communication | Verified |
| Independent subscriber testing | Passed |
| Post-cleanup runtime regression test | 9/9 passed |

These results represent manually verified test cases under the current development environment. They do not establish real-time performance or physical robot reliability.

### ROS 2 Diagnostic Commands

```bash
ros2 node list
ros2 topic list
ros2 topic info /target_x
ros2 topic echo /target_x
ros2 topic hz /target_x
```

### Independent Subscriber Testing

Stop the synthetic publisher while keeping the subscriber running.

Publish a test coordinate manually:

```bash
ros2 topic pub --once /target_x std_msgs/msg/Int32 "{data: 150}"
```

Expected classification:

```text
Target x: 150 | Direction: LEFT
```

## Development Roadmap

| Milestone | Description | Status |
|---|---|---|
| M0 | Synthetic target tracking prototype | Verified |
| M1 | Custom messages, parameters, and launch files | Planned |
| M2 | OpenCV-based target detection | Planned |
| M3 | Gazebo simulation and camera integration | Planned |
| M4 | Closed-loop visual target tracking and motion control | Planned |
| M5 | Robustness testing and experimental evaluation | Planned |
| M6 | Optional perception and sensing extensions | Future exploration |

## Current Limitations

- The system operates using synthetic target coordinates.
- The image width and classification thresholds are fixed.
- Computer vision and camera integration are not yet implemented.
- The subscriber generates direction labels rather than robot motion commands.
- Graceful shutdown handling requires improvement.
- Physical robot performance has not been evaluated.

## Learning Objectives

This project serves as a practical platform for developing skills in:

- ROS 2 software architecture.
- Publisher-subscriber communication.
- Modular robotics software development.
- Computer vision and robotic perception.
- Feedback control systems.
- Simulation-based testing.
- Engineering debugging and reproducible experimentation.

## Author

**Rahul Chaudhari**  
B.Tech — Automation and Robotics

## License

The ROS 2 package is licensed under Apache License 2.0.
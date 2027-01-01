# Autonomous Vision-Based Target Tracking Robot

**ROS 2 Jazzy · Gazebo Harmonic · Python · OpenCV · Simulation-first robotics software**

A staged robotics software project that develops a visual target-tracking mobile robot, progressing from testable ROS 2 communication and standalone image perception to integrated Gazebo simulation, autonomous feedback control and experimental evaluation.

**Current milestone:** M3 — Gazebo simulation, live camera perception, ROS 2 communication and integrated simulation launch completed. Autonomous closed-loop motion control is planned for M4.

## What is implemented

| Subsystem | Current implementation |
|---|---|
| ROS 2 communication (M0–M1) | Custom messages, configurable publishing and direction classification |
| Perception (M2) | HSV segmentation, morphology, contour selection, centroid and bounding-box estimation |
| Robot simulation (M3) | Custom SDF world and differential-drive mobile robot |
| Sensor integration (M3) | Simulated RGB camera and ROS–Gazebo image bridge |
| Live perception (M3) | Real-time OpenCV processing and TargetInfo publishing |
| System integration (M3) | Package-based deployment and single-command simulation launch |
| Control (M4) | Planned: autonomous closed-loop tracking and motion supervision |
| Research evaluation (M5) | Planned: quantitative experiments and performance evaluation |

## Architecture

```mermaid
flowchart TD
    G["Gazebo World and Robot"] --> C["RGB Camera Sensor"]
    C -->|"gz.msgs.Image"| BI["ROS-Gazebo Bridge: Image"]
    BI -->|"/camera/image_raw"| S["Camera Subscriber"]
    S --> V["CvBridge + OpenCV Detector"]
    V --> P["TargetInfo Publisher"]
    P -->|"/target_info"| D["Direction Subscriber"]
    Y["tracking.yaml"] --> D
    V --> W["Live Debug Visualization"]
    D --> R["Direction Classification"]
    M["Manual ROS Velocity Command"] -->|"/cmd_vel: Twist"| BV["ROS-Gazebo Bridge: Velocity"]
    BV -->|"gz.msgs.Twist"| A["Differential Drive System"]
    A --> G
```

The standalone M2 detector is integrated into the ROS 2 package as a reusable perception module. Camera frames are converted into BGR OpenCV images, processed and published as structured TargetInfo messages. The two bridge directions shown above are handled by one ROS–Gazebo bridge process configured through [bridge.yaml](src/visual_target_tracking/config/bridge.yaml).

The synthetic target publisher and its original launch file are retained for independent communication testing. Do not run the synthetic and live perception launch files together, because both publish to `/target_info`.

Autonomous velocity generation is not implemented yet. Robot movement is currently verified through manual velocity commands.

### ROS 2 interface

Topic: `/target_info` · Type: `visual_target_tracking_interfaces/msg/TargetInfo`

```text
std_msgs/Header header
bool detected
float32 center_x
float32 center_y
float32 bbox_area
uint32 image_width
uint32 image_height
```

The subscriber uses the center of the reported image width and configured pixel deadband to classify direction. Invalid horizontal coordinates are rejected; when `detected` is false, it reports `NO_TARGET` rather than using the coordinates.

| Node parameter | Code default | YAML value |
|---|---:|---:|
| `target_publisher.publish_period_sec` | 1.0 s | 0.5 s |
| `direction_subscriber.deadband_px` | 30 px | 40 px |

Configuration: [tracking.yaml](src/visual_target_tracking/config/tracking.yaml). The publishing-period parameter applies to the synthetic prototype; the live pipeline processes incoming camera frames.

## M2 perception pipeline

BGR image → HSV color segmentation → morphological opening and closing → largest external contour → minimum-area filter → image moments → centroid and bounding box.

| Detector parameter | Value |
|---|---:|
| Lower HSV bound | [45, 80, 40] |
| Upper HSV bound | [85, 255, 255] |
| Morphological kernel | 3 × 3 |
| Minimum contour area | 500 px² |

| Binary mask | Annotated target detection |
|---|---|
| ![Binary mask](experiments/m2/results/Green%20target%20on%20gray%20background_mask.png) | ![Contours, bounding box and centroid](experiments/m2/results/Green%20target%20on%20gray%20background_debug.png) |

Red = contour; yellow = bounding box; blue = centroid.

### Recorded M2 experimental evidence

The positive image is AI-generated; negative fixtures are programmatically generated. These are controlled image tests, not live-camera or field validation.

| Measurement on positive fixture | Recorded value |
|---|---:|
| Image resolution | 1448 × 1086 px |
| Detected contours | 1 |
| Contour area | 212,896.5 px² |
| Target centroid | (899.32, 570.09) px |
| Bounding-box dimensions | 519 × 528 px |
| Bounding-box area | 274,032 px² |

## M3 — Gazebo simulation

The simulation contains a custom differential-drive
mobile robot and a stationary green cylindrical target.

| Component | Specification |
|---|---|
| Simulator | Gazebo Harmonic (8.11.0 tested) |
| Robot description | SDFormat 1.8 |
| Chassis dimensions | 0.40 × 0.28 × 0.10 m |
| Chassis mass | 2.0 kg |
| Drive mechanism | Two driven wheels and rear spherical support |
| Wheel radius | 0.10 m |
| Wheel separation | 0.33 m |
| Camera resolution | 640 × 480 px |
| Camera update rate | 15 Hz |
| Horizontal field of view | Approximately 60 degrees |
| Target geometry | Green cylinder |
| Target radius | 0.20 m |
| Target height | 0.60 m |

### Communication interfaces

| Topic | Message type | Purpose |
|---|---|---|
| `/camera/image_raw` | `sensor_msgs/msg/Image` | Live camera observations |
| `/target_info` | `visual_target_tracking_interfaces/msg/TargetInfo` | Processed target observations |
| `/cmd_vel` | `geometry_msgs/msg/Twist` | Manual velocity commands |

The simulation includes physics, collision geometries,
inertial properties, wheel joints, a differential-drive
system and an RGB camera sensor.

## Reproduce the project

Prerequisites: Ubuntu 24.04 LTS, ROS 2 Jazzy, Python 3.12, colcon and rosdep. Install and initialize rosdep if required by your ROS installation. A desktop display is needed for the Gazebo and OpenCV visualization windows.

### Integrated simulation (M3)

Tested environment:

- Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Gazebo Harmonic
- Python 3.12
- OpenCV 4.6.0 (system Python)
- NumPy 1.26.4 (system Python)

From the repository root in Bash:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --packages-up-to visual_target_tracking
source install/local_setup.bash

ros2 launch visual_target_tracking simulation.launch.py
```

For Zsh, replace the setup file extensions with `.zsh`.

Do not activate the standalone OpenCV virtual environment
when running the ROS 2 simulation.

The launch file starts:

1. Gazebo simulation
2. ROS–Gazebo bridge
3. Camera subscriber and target detector
4. Direction subscriber

From the repository root in a separate terminal (Bash):

```bash
source /opt/ros/jazzy/setup.bash
source install/local_setup.bash
ros2 node list
ros2 topic info /target_info
ros2 topic echo /target_info --once
ros2 topic hz /target_info
```

For an optional manual motion test in the simulator only, send a small forward velocity and then explicitly stop the robot:

```bash
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.1}}"
sleep 1
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0}, angular: {z: 0.0}}"
```

Press Ctrl+C in the launch terminal to stop the system. Do not run manual motion commands alongside a future autonomous controller.

### ROS 2 communication prototype

Stop the integrated simulation before running this independent synthetic prototype. From the repository root in Bash:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --packages-up-to visual_target_tracking
source install/local_setup.bash
ros2 launch visual_target_tracking tracking.launch.py
```

For Zsh, replace the two setup file extensions with `.zsh`. Use a separate terminal with the ROS underlay and workspace sourced to inspect the running system:

```bash
ros2 node list
ros2 topic info /target_info
ros2 topic echo /target_info
ros2 topic hz /target_info
ros2 param get /target_publisher publish_period_sec
ros2 param get /direction_subscriber deadband_px
```

The launch configuration requests a 0.5-second publish period (nominally 2 Hz).

### Standalone OpenCV experiment (M2)

Use a separate local Python 3.12 virtual environment; do not activate it when building the ROS 2 workspace.

```bash
python3 -m venv .venv
touch .venv/COLCON_IGNORE
.venv/bin/python -m pip install -r requirements-vision.txt
.venv/bin/python experiments/m2/verify_detector.py
.venv/bin/python experiments/m2/target_detector.py
```

The requirements file records the versions from the previously checked-in environment. The detector opens OpenCV display windows, so a desktop display is required for the final command. The verification script does not open a window. Running the demo may regenerate the tracked example masks and debug images.

## Verification status

These are previously recorded results from the project; they are not a claim of new CI, hardware testing or field validation.

| Test group | Recorded outcome |
|---|---|
| M0 baseline classification | 14/14 manual tests passed |
| M1 message generation, communication and launch | Passed in manual ROS 2 session |
| M1 default/reconfigured publishing | Observed 1.000 Hz / 2.000 Hz |
| M1 variable image widths and deadband | Passed for tested 640/800 px observations |
| M1 simulated loss/recovery and shutdown | Passed |
| M2 valid target, absent target, small contour and recovery | 4/4 controlled-image checks reported passed |
| M3 Gazebo world and robot modelling | Simulation verified |
| M3 differential-drive movement | Manual forward and rotation tests passed |
| M3 ROS camera communication | 640 × 480 RGB frames received |
| M3 live target detection | Detection, target loss and recovery verified |
| M3 TargetInfo publishing | Approximately 15 Hz observed in manual testing |
| M3 direction classification | Passed in manual simulation tests |
| M3 integrated launch and shutdown | Passed in manual simulation tests |

### Recorded M3 observation

Example TargetInfo message measurements from the
integrated simulation:

| Measurement | Recorded value |
|---|---:|
| Image width | 640 px |
| Image height | 480 px |
| Camera frame ID | `tracking_robot/chassis/front_camera` |
| Target detected | True |
| Target centroid X | 164.89 px |
| Target centroid Y | 226.13 px |
| Bounding-box area | 26,035 px² |

These measurements demonstrate live perception in a controlled simulated environment. They do not establish physical distance accuracy or real-world tracking performance. During an earlier M3 live test, `/target_info` reported an average rate of 14.772 Hz over a 157-message observation window. The final integrated frequency, movement and shutdown checks were reported successful by the project author. These are manual results, not an automated benchmark.

To run the package's existing ROS lint/test targets after building:

```bash
colcon test --packages-select visual_target_tracking visual_target_tracking_interfaces
colcon test-result --verbose
```

The existing ROS test files are lint/copyright/docstring scaffolding; additional automated behavior tests and malformed-input cases are still needed.

## Repository layout

```text
.
├── experiments/m2/
│   ├── target_detector.py       # Standalone perception pipeline
│   ├── verify_detector.py       # Controlled-image checks
│   ├── image_basics.py
│   ├── contour_basics.py
│   ├── test_images/             # Test fixtures
│   └── results/                 # Recorded visual evidence
├── experiments/m3/             # Simulation development experiments
│   ├── first_world.sdf
│   ├── bridge.yaml
│   └── camera_subscriber.py
├── src/
│   ├── visual_target_tracking/
│   │   ├── config/             # tracking.yaml, bridge.yaml
│   │   ├── launch/             # tracking.launch.py, simulation.launch.py
│   │   ├── worlds/             # first_world.sdf
│   │   ├── visual_target_tracking/
│   │   │   ├── target_publisher.py
│   │   │   ├── direction_subscriber.py
│   │   │   ├── camera_subscriber.py
│   │   │   └── target_detector.py
│   │   ├── package.xml
│   │   └── setup.py
│   └── visual_target_tracking_interfaces/ # TargetInfo.msg
├── python.py                    # Small fixture-generation experiment
├── requirements-vision.txt
└── LICENSE
```

Local virtual environments and generated ROS 2 build/install/log directories are excluded from Git. The files under `experiments/` preserve standalone development experiments; the installed ROS 2 package is the primary integrated simulation runtime.

## Roadmap and limitations

| Milestone | Status |
|---|---|
| M0 — Synthetic target tracking | Completed |
| M1 — Configurable ROS 2 communication | Completed |
| M2 — Standalone OpenCV detection | Completed on controlled images |
| M3 — Gazebo simulation and sensor integration | Completed in simulation |
| M4 — Closed-loop visual tracking | Planned |
| M5 — Robustness and experimental evaluation | Planned |
| M6 — Advanced extensions | Future exploration |

Current limitations: the perception system is based on color segmentation and may select unrelated green objects. HSV thresholds may require lighting-dependent tuning. Bounding-box area is an image-space measurement, not a calibrated distance estimate. Autonomous feedback control, stale-data monitoring, motion supervision, broader automated testing and real-world hardware validation remain pending. Camera message timestamps originate from simulation time; a consistent time basis must be established before implementing stale-data checks.

## Author

**Rahul Chaudhari** · B.Tech, Automation and Robotics

Licensed under [Apache License 2.0](LICENSE).
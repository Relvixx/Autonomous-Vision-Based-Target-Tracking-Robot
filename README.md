# Autonomous Vision-Based Target Tracking Robot

**ROS 2 Jazzy · Python · OpenCV · Simulation-first robotics software**

A staged engineering project for building a visual target-tracking robot: first a testable ROS 2 communication layer, then standalone image perception, and ultimately a camera-driven closed-loop simulation.

**Current milestone:** M2 — standalone green-target detection completed on controlled images. Live camera integration, Gazebo simulation and autonomous motion are not implemented in this repository yet.

## What is implemented

| Subsystem | Current implementation |
|---|---|
| ROS 2 communication (M0–M1) | Synthetic timestamped observations, custom message, configurable publishing and direction classification |
| Perception (M2) | HSV segmentation, morphology, contour selection, centroid and bounding-box estimation |
| Integration (M3) | Planned: replace synthetic observations with a Gazebo camera pipeline |
| Control (M4) | Planned: closed-loop tracking and velocity commands |

## Architecture

```mermaid
flowchart LR
    Y["tracking.yaml"] --> P["Target publisher<br/>Synthetic observations"]
    Y --> S["Direction subscriber"]
    P -->|" /target_info · TargetInfo "| S
    S --> D["LEFT / CENTER / RIGHT<br/>INVALID / NO_TARGET"]
    I["Controlled test image"] --> V["Standalone M2 detector"]
    V --> E["Centroid, box area, mask"]
    E -. future integration .-> P
```

The ROS 2 publisher and standalone image detector are **separate** at this milestone. The published bounding-box area is synthetic; M2 computes observed image-plane area, not calibrated distance.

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

Configuration: [tracking.yaml](src/visual_target_tracking/config/tracking.yaml).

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

### Recorded experimental evidence

The positive image is AI-generated; negative fixtures are programmatically generated. These are controlled image tests, not live-camera or field validation.

| Measurement on positive fixture | Recorded value |
|---|---:|
| Image resolution | 1448 × 1086 px |
| Detected contours | 1 |
| Contour area | 212,896.5 px² |
| Target centroid | (899.32, 570.09) px |
| Bounding-box dimensions | 519 × 528 px |
| Bounding-box area | 274,032 px² |

## Reproduce the project

### ROS 2 communication prototype

Prerequisites: Ubuntu 24.04 LTS, ROS 2 Jazzy, Python 3.12, colcon and rosdep. Install and initialize rosdep if required by your ROS installation.

From the repository root in Bash:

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
├── src/
│   ├── visual_target_tracking/  # ROS 2 nodes, config, launch and tests
│   └── visual_target_tracking_interfaces/ # TargetInfo.msg
├── python.py                    # Small fixture-generation experiment
├── requirements-vision.txt
└── LICENSE
```

Local virtual environments and generated ROS 2 build/install/log directories are excluded from Git.

## Roadmap and limitations

| Milestone | Status |
|---|---|
| M0 — Synthetic target tracking | Completed |
| M1 — Configurable ROS 2 communication | Completed |
| M2 — Standalone OpenCV detection | Completed on controlled images |
| M3 — Gazebo simulation and sensor integration | Planned |
| M4 — Closed-loop visual tracking | Planned |
| M5 — Robustness and experimental evaluation | Planned |
| M6 — Advanced extensions | Future exploration |

Current limitations: the ROS 2 observations are synthetic; the detector has no calibrated distance estimate and can select an unrelated green object; HSV thresholds may require lighting-dependent tuning; validation of non-finite inputs and parameter ranges, stale-data watchdog, motion supervision, live camera and robot deployment are pending.

## Author

**Rahul Chaudhari** · B.Tech, Automation and Robotics

Licensed under [Apache License 2.0](LICENSE).

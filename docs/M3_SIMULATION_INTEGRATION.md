# M3 — Gazebo Simulation and ROS 2 Integration

## 1. Objective

Integrate the standalone visual target detector developed
in M2 with a simulated differential-drive mobile robot
using Gazebo Harmonic and ROS 2 Jazzy.

The milestone focuses on perception and communication
integration rather than autonomous motion control.

## 2. Development environment

- Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Gazebo Harmonic 8.11.0
- Python 3.12
- OpenCV 4.6.0
- NumPy 1.26.4
- SDFormat 1.8

## 3. Development stages

| Stage | Implementation |
|---|---|
| 1 | Gazebo fundamentals and physics experiments |
| 2 | Custom SDF world and green cylindrical target |
| 3 | Robot chassis, wheels, joints and inertial properties |
| 4 | Differential-drive movement and manual velocity control |
| 5 | RGB camera sensor integration |
| 6 | ROS–Gazebo communication bridge |
| 7 | Live OpenCV target detection and TargetInfo publishing |
| 8 | ROS 2 package integration and centralized launch |

## 4. Engineering decisions

### Custom robot model

A robot was constructed using SDF instead of relying
entirely on a prebuilt robot model.

This enabled practical understanding of links, joints,
visual geometry, collision geometry, mass, inertia
and coordinate frames.

### Differential-drive mechanism

Two independently driven wheels and a rear spherical
support provide the mobile robot's movement mechanism.

The Gazebo differential-drive system converts velocity
commands into wheel motion.

### Camera-based perception

A simulated RGB camera provides 640 × 480 images
at a configured update rate of 15 Hz.

The existing OpenCV detector is reused to calculate
target visibility, centroid and bounding-box area.

### Modular software architecture

Image processing and direction classification are
implemented separately.

The TargetInfo custom message provides a structured
interface between perception and downstream nodes.

### Package-based execution

Reusable Python modules, world descriptions,
configuration files and launch files are installed
through the ROS 2 package.

The integrated simulation can be started using:

```bash
ros2 launch visual_target_tracking simulation.launch.py
```

## 5. Problems encountered and resolutions

| Problem | Resolution |
|---|---|
| Robot components initially modelled as static | Enabled dynamic physics for the mobile robot |
| Incorrect rear-support collision radius | Matched collision geometry to the intended sphere radius |
| Wheel joint effort-limit warning | Added explicit joint effort limits for simulation |
| Camera defined directly inside the model | Moved the sensor into the chassis link |
| Camera topic unavailable | Corrected sensor placement and rendering-system configuration |
| Incorrect velocity bridge topic | Matched the bridge and differential-drive topic to `/cmd_vel` |
| OpenCV image window closing during callbacks | Moved window destruction to node shutdown |
| Incorrect published image height | Assigned the actual image height from the detection result |
| Duplicate package description | Corrected the package manifest |
| Reusable modules-dependent experiment imports | Integrated the detector and camera node into the installed package |

The large joint effort limits are simulation settings,
not calibrated physical motor specifications.

## 6. Verification results

| Test | Recorded result |
|---|---|
| Robot simulation | Passed |
| Manual forward motion | Passed |
| Manual rotation | Passed |
| Camera image reception | Passed |
| Live target detection | Passed |
| Target loss handling | Passed |
| Target recovery | Passed |
| TargetInfo publication | Passed |
| Direction classification | Passed |
| Integrated launch | Passed |
| Centralized shutdown | Passed |

These results are based on manual simulation tests
and previously recorded terminal observations.

### Example detection measurement

| Measurement | Recorded value |
|---|---:|
| Image width | 640 px |
| Image height | 480 px |
| Target detected | True |
| Target centroid X | 164.8937 px |
| Target centroid Y | 226.1254 px |
| Bounding-box area | 26,035 px² |

An earlier live TargetInfo publishing test reported
approximately 14.772 Hz over a 157-message window.

The final integrated publishing frequency, movement
and shutdown tests were reported successful.

## 7. Current limitations

- Detection is dependent on the configured HSV thresholds.
- Unrelated green objects may be selected.
- Bounding-box area is not a calibrated distance measurement.
- Autonomous velocity generation is not implemented.
- Stale observations and motion commands require supervision.
- Simulation timestamps require a consistent time basis
  for future timeout checks.
- Physical robot deployment has not been validated.
- Broader automated behavior tests are required.

## 8. Milestone outcome

M3 establishes a working simulation-based perception
pipeline, connecting the Gazebo camera to OpenCV
processing and structured ROS 2 target observations.

The software is prepared for the next milestone:
autonomous closed-loop visual tracking with bounded
velocity control and motion supervision.

## 9. Next milestone — M4

- Target alignment error calculation
- Proportional feedback control
- Angular and linear velocity generation
- Velocity saturation
- Target loss handling
- Stale-data monitoring
- Motion safety supervision
- Closed-loop simulation testing


## 10. Visual evidence

![Integrated Gazebo simulation and live target detection](media/m3_live_detection.png)

The screenshot demonstrates the integrated simulation
and live visual perception pipeline.

## Author

Rahul Chaudhari

B.Tech — Automation and Robotics
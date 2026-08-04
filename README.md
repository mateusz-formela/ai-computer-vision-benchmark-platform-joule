# AI Computer Vision Benchmark Platform - Intel Joule

Edge AI inference platform running on Intel Joule.

Intel Joule works as a distributed AI worker node responsible for Computer Vision
inference, benchmarking and hardware performance measurements.

---

## Overview

The project focuses on running Computer Vision models directly on embedded
hardware.

Main goals:

- execute YOLO inference on edge hardware
- measure AI performance
- evaluate embedded devices
- provide distributed inference architecture


---

## System Architecture


Camera
  |
  |
  v

+----------------------+
|    Intel Joule       |
|                      |
| YOLO Inference       |
| Benchmark Worker     |
| Metrics Collector    |
+----------------------+

  |
  |
  v

Intel NUC Benchmark Platform


---

## Features


### AI Inference

Supported models:

- YOLOv8
- YOLO11
- YOLO26


Capabilities:

- object detection
- real-time inference
- video processing
- FPS measurement
- latency analysis


---

## Benchmarking

Collected parameters:

- FPS
- inference time
- processed frames
- CPU utilization
- RAM usage
- detection results


---

## Remote Execution

The platform supports:

- remote benchmark execution
- distributed AI testing
- edge device evaluation


---

## Technology Stack


Software:

- Python
- OpenCV
- Ultralytics YOLO
- NumPy
- Ubuntu Linux


Hardware:

- Intel Joule
- Intel NUC
- Edge cameras


---

## Project Structure


.
├── benchmark.py
├── benchmark_models.py
├── remote_runner.py
├── camera_reader.py
├── config.py
├── influx_writer.py
│
├── web/
│   ├── app.py
│   ├── status.py
│   └── templates/
│
├── requirements.txt
└── README.md


---

## Installation


Clone repository:

git clone git@github.com:mateusz-formela/ai-computer-vision-benchmark-platform-joule.git


Create environment:

python3 -m venv venv

source venv/bin/activate


Install dependencies:

pip install -r requirements.txt


---

## Running


Execute benchmark:

python benchmark.py


---

## Hardware Setup


Camera

 |

Intel Joule

 |

YOLO Model

 |

Inference Engine

 |

Performance Metrics

 |

Intel NUC


---

## Research Applications

Applications:

- Edge AI systems
- autonomous devices
- robotics
- industrial Computer Vision
- smart cameras


---

## Purpose

This project demonstrates:

- AI inference on embedded hardware
- distributed edge computing
- Computer Vision optimization
- performance benchmarking methodology


---

## Author

Mateusz Formela

Electronics and Telecommunications Engineer

GitHub:
https://github.com/mateusz-formela

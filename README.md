# System Monitoring Dashboard
Live metrics from your Windows host and Linux (Docker/WSL), built with FastAPI, Docker and a minimal frontend.

This project delivers a real-time dashboard that aggregates system metrics from both the Windows host and a Linux environment running inside a Docker container.  
It is cleanly structured, modular, and built to be easy to understand, extend, and present.

## Key Features

Windows Host Monitoring
- CPU usage (including logical core count)
- Memory usage
- Disk usage
- Network traffic (sent/received)
- System uptime
- Top processes by CPU usage

Linux (Docker/WSL) Monitoring
- Runs as a separate FastAPI service inside Docker
- Collects CPU, memory, disk, network, uptime, processes
- Automatically detected by the dashboard (ONLINE or OFFLINE)

Unified Dashboard
- The browser communicates only with the Windows API
- Windows collects its own metrics plus Linux metrics via HTTP
- Responsive UI updating every 2 seconds

Docker-Based Linux API
- Minimal Python base image
- Reproducible builds
- Very lightweight and fast

## Architecture Overview

                     Web Browser (Dashboard Frontend)
                               |   fetch("/api/metrics")
                               v
                        Windows FastAPI API
                           main_host.py
                               |  requests.get(...)
                               v
                     Linux FastAPI API (Docker)
                           main_container.py

- The browser calls only the Windows API
- Windows adds its own metrics and the Linux metrics
- Linux API runs independently inside Docker
- Dashboard displays both systems side-by-side

## Getting Started

1. Clone the repository:
   git clone https://github.com/Jakob212/System_Monitoring_Dashboard.git
   cd System_Monitoring_Dashboard

2. Install dependencies:
   pip install -r requirements.txt

3. Start the Windows API:
   uvicorn app.main_host:app --reload --port 8000

   Dashboard available at:
   http://localhost:8000

4. Start the Linux API in Docker:
   docker build -t system_monitor_dashboard .
   docker run --rm -p 8001:8000 system_monitor_dashboard

The Windows API will automatically detect whether the Linux container is running.

## Technologies Used

Backend
- FastAPI
- Uvicorn
- psutil
- Requests

Frontend
- HTML
- CSS
- JavaScript

Containerization
- Docker with WSL2 backend
- Python 3.11 slim image

## Project Structure

System_Monitoring_Dashboard/
│
├── app/
│   ├── main_host.py          (Windows + combined API)
│   ├── main_container.py     (Linux API inside Docker)
│   ├── metrics.py            (Shared metric logic)
│   ├── static/
│   │   ├── index.html
│   │   ├── style.css
│   │   └── app.js
│   └── __init__.py
│
├── Dockerfile
├── requirements.txt
└── README.md

## What This Project Demonstrates

- Clear REST API design
- Practical use of system metrics and psutil
- Independent backend services communicating over HTTP
- Modern FastAPI architecture
- Docker containerization and reproducible builds
- Full-stack integration (backend + frontend + Docker)
- Clean, modular, and extensible project structure

## Possible Extensions

- GPU monitoring
- Monitoring multiple remote Linux servers
- Storing historical metrics
- Adding live charts with Chart.js
- Docker Compose multi-container setup
- Authentication for protected dashboards
- Auto-discovery of running Docker containers

## Final Notes

This project showcases practical system diagnostics, backend development, container orchestration, and interactive UI design.  

If you find this project useful, consider starring the repository on GitHub.

---
title: Locally Hosted Database Platforms
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Locally Hosted Database Platforms

## Contents

- [Part 1: General Requirements for Any Locally Hosted Platform](#note-section-1)
- [Part 2: Platform-by-Platform Breakdown](#note-section-2)
- [Part 3: Comparison Summary](#note-section-3)
- [Part 4: How to Choose the Right Platform](#note-section-4)
- [Part 5: Final Checklist for Deployment](#note-section-5)


Setting up a locally hosted (self-hosted or on-premise) database collection platform gives you full control over your data, infrastructure, and privacy. Whether you're building an internal tool, managing scientific research data, or creating an analytics pipeline, this guide covers everything you need to know—from hardware requirements to platform-specific details.

---

<a id="note-section-1"></a>

## Part 1: General Requirements for Any Locally Hosted Platform

Before diving into specific platforms, here are the foundational requirements that apply to most self-hosted setups.

### Hardware Requirements

Hardware needs vary dramatically based on the platform and your expected workload:

| Tier | CPU | RAM | Disk Space | Typical Use Case |
|------|-----|-----|------------|------------------|
| **Lightweight** | 1 vCPU | 512 MB – 1 GB | 10 GB SSD | PocketBase, small prototypes |
| **Mid-Range** | 2 vCPUs | 2 – 4 GB | 10 – 20 GB | NocoDB, small production deployments |
| **Heavyweight** | 4+ vCPUs | 8+ GB | 50+ GB | Jitsu (Kubernetes), enterprise deployments |

**Disk Type**: For production environments, **SSD storage** is highly recommended over traditional hard drives for better I/O performance.

### Operating System Support

Most self-hosted platforms support:

- **Linux** (Ubuntu, Debian, CentOS, RHEL) — the most common and recommended
- **macOS** — suitable for development and testing
- **Windows** — often supported via WSL (Windows Subsystem for Linux)

### Software Prerequisites

The most common software requirements across platforms include:

- **Docker** and **Docker Compose** — the most frequent deployment method
- **Git** — for cloning repositories
- **Programming language runtimes** — Python 3.9+, Node.js, or Go depending on the platform
- **External databases** — many platforms require PostgreSQL, MySQL, or MongoDB

### Networking & Access

- **Ports**: Common ports like 80 (HTTP) and 443 (HTTPS) often need to be open
- **Domain Name**: For production, a domain with DNS A record pointing to your server
- **SSL/TLS Certificate**: Essential for HTTPS (Let's Encrypt provides free certificates)
- **Public IPv4 Address**: Required for external access in most production scenarios

### Storage & Performance Planning

- Plan for data growth — requirements range from **10 GB** for small setups to **10+ TB** for large-scale scientific data platforms
- Regular backups are essential for production environments
- Consider **persistent storage** (volume mounts in Docker) to prevent data loss

### Security Considerations

- Use **non-root users** with `sudo` privileges for deployment
- Implement **firewall rules** to restrict access to necessary ports
- Use **environment variables** for sensitive configuration (database passwords, API keys)
- Regular **security updates** for the host OS and all dependencies

---

<a id="note-section-2"></a>

## Part 2: Platform-by-Platform Breakdown

### 1. NocoDB — Open-Source Airtable Alternative

NocoDB turns any database into a smart spreadsheet with a rich graphical interface, supporting Grid, Kanban, and Gallery views. It's ideal for teams wanting no-code database applications.

**Hardware Requirements**:

| | Minimum | Recommended (Production) |
|---|---|---|
| CPU | 2 vCPU | 4 vCPU |
| RAM | 2 GB | 8 GB |
| Disk | 10 GB | 50 GB+ SSD |

**Software Requirements**:

- Docker Engine 20.10.0+ and Docker Compose 2.0.0+
- Alternatively: Kubernetes 1.21+
- Node.js 16.x or 18.x (for source builds)
- External database: PostgreSQL or MySQL (optional, can use built-in SQLite for testing)

**Deployment Options**:

- **Docker Compose**: Recommended for production, handles dependencies automatically, supports persistent volume mounts
- **Binary (Single-server)**: Runs on Linux, macOS, or Windows with minimal setup
- **Source Compilation**: For development and customization, requires 4+ GB RAM

**Network**: Requires port 80/443 for web access; domain A record needed for production

---

### 2. PocketBase — Open-Source Backend in One File

PocketBase is a remarkably lightweight platform that embeds an SQLite database, real-time API, authentication, and file storage in a single Go binary. It's perfect for small to medium applications and side projects.

**Hardware Requirements**:

| | Minimum | Recommended |
|---|---|---|
| CPU | 1 vCPU | 2 vCPUs |
| RAM | 512 MB | 1 GB+ |
| Disk | 10 GB SSD | 20 GB+ SSD |
| Network | Public IPv4 address | Public IPv4 address |
| Domain | Optional | Optional |

**Software Requirements**:

- No external dependencies — runs as a single executable
- Supports **Linux/amd64**, **Linux/arm64** (Apple Silicon, Raspberry Pi 4/5), and **Linux/arm/v7** (older Raspberry Pi)
- Node.js >= 18 (recommended 20+) optional for development
- `unzip` utility for first-time binary extraction

**Deployment**:

- Download the single binary for your architecture and run it
- Docker deployment also supported
- No external database required (SQLite embedded)

**Limitations**: Best for small apps and prototypes; may have scaling limitations for large production workloads

---

### 3. Datalab — Scientific Research Data Platform

Datalab is an open-source platform designed to capture experimental data and metadata in research labs, particularly for materials chemistry. It connects to instruments and visualizes techniques like XRD and NMR in the browser.

**Hardware Requirements**:

- **Standard deployment**: Moderate CPU and RAM (specifics depend on workload)
- **GPU Requirements** (for OCR/document conversion):
  - Marker container: CUDA GPU with **24 GB VRAM** minimum
  - Chandra container: CUDA GPU with **80 GB VRAM**
- **Disk Space**: ~5 GB for a full Docker image setup

**Software Requirements**:

- **MongoDB** server as the database backend
- **Python 3.10 or higher**
- **Docker** for containerized deployment
- Works on GNU/Linux, Windows, or macOS
- Python versions 3.9 to 3.14 supported for offline installation

**Deployment Options**:

- Self-install from open-source repositories
- Custom deployment topologies with Datalab-assisted rollout (paid on-prem options)
- Google Cloud service account key required for pulling container images

**Note**: GPU support requires manual installation of NVIDIA drivers; the Datalab Docker image does not include CUDA/GPU support by default due to licensing

---

### 4. Datum — Scientific Metadata Catalog

Developed by Idaho National Laboratory, Datum is a minimal-infrastructure scientific data catalog designed to make research data searchable and actionable across on-premise, cloud, and classified networks.

**Key Features**:

- Ships as a **single executable file**
- Runs on **any operating system** and **most CPU architectures**
- Built in **Erlang/Elixir**
- No external database required — uses embedded DuckDB

**File Format Support**:

- Plain text
- HDF5, NetCDF, TIFF, and other scientific formats (via processing pipelines)

**Use Case**: Scientific organizations needing to catalog and search vast amounts of sensor data or simulation outputs, especially in classified or isolated networks.

**License**: Open source and available at no cost

---

### 5. Jitsu — Open-Source Data Integration Platform

Jitsu is a self-hosted alternative to Segment for collecting event data from websites and apps and streaming it to your data warehouse in real-time.

**Hardware Requirements**:

- **Kubernetes deployment** (Jitsu 2.14+): Minikube VM with at least **8 GB RAM**
- **EC2 deployment**: Instance with at least **8 GB RAM**
- **Docker Compose deployment**: Lower requirements (specifics depend on workload)

**Software Requirements**:

- Git
- Minikube and Helm v3+ (for Kubernetes deployment)
- Docker and Docker Compose (for local deployment)
- **PostgreSQL** for configuration storage
- **Redis** for event queuing (optional but recommended)

**Architecture**:

- Jitsu Server: TCP port 8001 (Events API)
- Configurator UI: TCP port 7000

**Benefits**: GDPR-compliant, self-hosted, no per-event pricing, full data ownership

---

### 6. Self-Hosted Metrics (SHM) — Privacy-First Telemetry

SHM is a privacy-first telemetry tool for self-hosted software that collects usage stats and verifies active instances without spying on users.

**Key Features**:

- Automatically distinguishes between business metrics (KPIs) and system metrics (CPU, RAM, OS)
- Instances sign payloads with Ed25519 cryptographic signatures
- PostgreSQL stores JSON data

**Software Requirements**:

- **Node.js >= 22.0.0 (LTS)** for the SDK
- **PostgreSQL** for the dashboard backend

**Dashboard**: Accessible by default on port 8080

**Use Case**: Developers of self-hosted software who want to understand adoption and feature usage while respecting user privacy.

---

### 7. AucoDB — Lightweight NoSQL for Agent-Based Systems

AucoDB is a modern, lightweight NoSQL database designed for flexibility, fault tolerance, and seamless integration with agent-based systems.

**Key Features**:

- Thread-safe I/O
- Fault-tolerant design
- JSON document storage with MongoDB-like experience
- Built-in HTTP server for operations

**Deployment Options**:

- **Embedded**: Runs within your Python application
- **Local Server**: Runs on `localhost` with a simple Python script

**Software Requirements**:

- Python (FastAPI server for HTTP API)
- Zero external dependencies

**Use Case**: Ideal for Python applications, agent memory, prototyping, or when you need a simple document store without managing a full database server.

---

<a id="note-section-3"></a>

## Part 3: Comparison Summary

| Platform | Primary Use Case | Deployment Complexity | RAM (Min) | External DB Required? |
|---|---|---|---|---|
| **NocoDB** | No-code database apps | Medium (Docker) | 2 GB | Optional |
| **PocketBase** | Lightweight backend | Very Low (Single binary) | 512 MB | No (SQLite) |
| **Datalab** | Scientific research | High (Docker + GPU) | Variable | Yes (MongoDB) |
| **Datum** | Scientific metadata | Very Low (Single binary) | Low | No (DuckDB) |
| **Jitsu** | Analytics pipelines | High (Kubernetes) | 8 GB | Yes (PostgreSQL) |
| **SHM** | Privacy telemetry | Low | Low | Yes (PostgreSQL) |
| **AucoDB** | Agent/App embedded | Very Low (Python) | Very Low | No |

---

<a id="note-section-4"></a>

## Part 4: How to Choose the Right Platform

**Choose NocoDB if...** you need a spreadsheet-like database with a GUI, no-code app building, and team collaboration.

**Choose PocketBase if...** you want a simple, portable backend for small to medium applications with built-in authentication and real-time APIs.

**Choose Datalab if...** you're in a research lab needing to capture, store, and visualize experimental data from scientific instruments.

**Choose Datum if...** you need to catalog and search scientific files (HDF5, NetCDF, etc.) in isolated or classified networks.

**Choose Jitsu if...** you're building a real-time analytics pipeline and want a self-hosted alternative to Segment.

**Choose SHM if...** you develop self-hosted software and need privacy-respecting telemetry to understand adoption.

**Choose AucoDB if...** you're building Python applications or agent-based systems that need a lightweight, embedded document store.

---

<a id="note-section-5"></a>

## Part 5: Final Checklist for Deployment

Before you start, ensure you have:

- [ ] Server with adequate CPU, RAM, and SSD storage
- [ ] Linux OS (Ubuntu recommended) with sudo access
- [ ] Docker and Docker Compose installed (if using containerized deployment)
- [ ] Git installed (for cloning repositories)
- [ ] Domain name and DNS A record configured (for production)
- [ ] SSL/TLS certificate (Let's Encrypt recommended)
- [ ] Firewall rules allowing necessary ports
- [ ] Backup strategy in place
- [ ] Monitoring and logging solution considered

---

*This guide consolidates information from official documentation and community resources. Always refer to the official documentation of your chosen platform for the most current and detailed requirements.*

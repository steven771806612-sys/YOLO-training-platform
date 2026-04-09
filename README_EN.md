# YOLO Training & Validation Platform

[中文版](README.md) | **English**

## Project Overview

A YOLO object detection training and validation platform developed based on DJI AI on-boarding standardized engineering approach.

- **Name**: YOLO Training Platform
- **Version**: v1.0.0 MVP
- **Author**: hanson
- **Organization**: DJI
- **Goal**: Support complete closed-loop workflow with Windows client control + Linux physical machine remote training

## Core Architecture

### Design Philosophy
- **Windows Client**: Complete control plane, data management plane, and validation plane
- **Linux Physical Machine**: Pure computational execution node (environment pre-deployed, immutable)

### Technology Stack
- **UI Framework**: PySide6
- **Database**: SQLite
- **SSH/SFTP**: Paramiko
- **YOLO**: Ultralytics (8.1.0)
- **Image Processing**: OpenCV, Pillow
- **Visualization**: Matplotlib

## Current Features (MVP Stage)

### ✅ Completed
1. **Project Management**
   - Create projects
   - Project list display
   - Project archiving
   - Automatic project directory structure creation

2. **Database Architecture**
   - SQLite database initialization
   - Complete table structure design
   - Data access layer (Repository)

3. **Basic UI**
   - Main window framework
   - Project list page
   - Menu bar and status bar

### 🚧 In Development
1. **Category Management** - Next implementation
2. **Data Import & Annotation** - Planning
3. **Training Node Management** - Planning
4. **Training Task Orchestration** - Planning

### 📋 To Be Implemented
- [ ] Data import (batch image import, deduplication)
- [ ] Bbox annotation tool
- [ ] Dataset splitting (train/val/test)
- [ ] YOLO format export
- [ ] Training node management
- [ ] 5-layer connection validation
- [ ] Remote training task dispatch
- [ ] Real-time log monitoring
- [ ] Training artifact synchronization
- [ ] Video validation
- [ ] Accuracy calculation
- [ ] Badcase management

## Directory Structure

```
YOLOTrainingPlatform/
├── src/                      # Source code directory
│   ├── ui/                   # UI layer
│   │   ├── pages/            # Page components
│   │   ├── widgets/          # Common components
│   │   └── dialogs/          # Dialog boxes
│   ├── services/             # Business logic layer
│   ├── core/                 # Core functionality layer
│   ├── models/               # Data model layer
│   ├── repositories/         # Data access layer
│   ├── workers/              # Background thread workers
│   ├── utils/                # Utility function layer
│   ├── config/               # Configuration files
│   ├── main.py               # Application entry point
│   └── app.py                # Main window
├── workspace/                # Workspace
│   ├── projects/             # Project directory
│   ├── models/               # Model repository
│   ├── logs/                 # Log directory
│   ├── temp/                 # Temporary files
│   └── db/                   # Database files
├── reports/                  # Report output
├── resources/                # Resource files
├── config.yaml               # Global configuration
├── requirements.txt          # Python dependencies
├── run.sh                    # Startup script
└── README.md                 # This document
```

## Quick Start

### Method 1: Using Windows Installer (Recommended)

**Suitable for**: Windows 10/11 users, no Python installation required

1. **Download Installer**
   - `YOLOPlatform_Setup_1.0.0.exe`

2. **Run Installation**
   - Double-click the installer
   - Follow the wizard to complete installation
   - Default installation path: `C:\Program Files\YOLO Training Platform\`

3. **Launch Application**
   - Launch from Start Menu
   - Or double-click desktop shortcut

4. **First Use**
   - Click "New Project" to create your first project
   - Enter project name and description
   - System will automatically create project directory structure

### Method 2: Run from Source (Developers)

**Suitable for**: Need to modify code or run on Linux/Mac

#### Environment Requirements
- Python 3.8+
- Linux system (or WSL) / macOS
- Display server (for GUI)

#### Install Dependencies

```bash
cd /home/user/YOLOTrainingPlatform

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
# or venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

#### Run Application

```bash
# Method 1: Using startup script (Linux/Mac)
./run.sh

# Method 2: Direct execution
source venv/bin/activate
python3 src/main.py
```

### Method 3: Build Windows Executable

**Suitable for**: Distribution to other users

For detailed instructions, see [BUILD_GUIDE.md](BUILD_GUIDE.md)

#### Quick Build

```bash
# One-click build (includes executable and installer)
python build_all.py

# Or step-by-step build
python build_exe.py          # Build executable
python build_installer.py    # Build installer (requires Inno Setup)
```

#### Build Artifacts

- **Executable**: `dist/YOLOPlatform/YOLOPlatform.exe`
- **Installer**: `installer_output/YOLOPlatform_Setup_1.0.0.exe`

## Data Models

### Core Tables
- **projects**: Project management
- **categories**: Category management (max 10 classes)
- **images**: Image management
- **annotations**: Annotation data
- **datasets**: Dataset versions
- **dataset_splits**: Dataset split details
- **training_nodes**: Training nodes
- **training_jobs**: Training tasks
- **model_versions**: Model versions
- **validations**: Validation records
- **badcases**: Badcase management

## Configuration

### config.yaml

Main configuration items:
- **app**: Application basic information
- **workspace**: Workspace path
- **database**: Database configuration
- **yolo**: YOLO-related configuration (supported models, max categories, etc.)
- **training**: Training default parameters
- **validation**: Validation default parameters
- **ssh**: SSH connection configuration
- **ui**: UI interface configuration

## Development Progress

### Phase 1: MVP (Current Stage)
- [x] Project foundation framework
- [x] Database design and initialization
- [x] Basic project management features
- [ ] Category management
- [ ] Data import and deduplication
- [ ] Bbox annotation tool
- [ ] Dataset splitting and export
- [ ] Training node management
- [ ] Simplified connection validation
- [ ] Basic training tasks

### Phase 2: Complete Validation Capability (Planned)
- [ ] 5-layer connection validation
- [ ] Video validation
- [ ] Accuracy calculation
- [ ] Badcase management
- [ ] Report generation

### Phase 3: Advanced Features (Planned)
- [ ] Advanced annotation features
- [ ] Data augmentation preview
- [ ] Multi-node support
- [ ] Version traceability
- [ ] Data statistics dashboard

## Technical Features

### 1. 5-Layer Connection Validation (Design Complete)
- **Layer 1**: Network layer (TCP connection, latency)
- **Layer 2**: Authentication layer (SSH login, permissions)
- **Layer 3**: Environment layer (Python, PyTorch, YOLO)
- **Layer 4**: Resource layer (GPU, disk, memory)
- **Layer 5**: Task layer (directory creation, script execution)

### 2. Dataset Leak Prevention
- Video-level splitting (avoid frame scattering from same video)
- MD5 deduplication
- Split metadata recording

### 3. Complete Training Loop
- Data → Annotation → Training → Validation → Badcase Feedback

## Logs

Log file locations:
- **Application logs**: `workspace/logs/app.log`
- **Training logs**: `workspace/logs/training/{job_id}/train.log`
- **SSH logs**: `workspace/logs/ssh.log`

## Troubleshooting

### 1. Database Initialization Failed
- Check `workspace/db/` directory permissions
- Delete `platform.db` and restart

### 2. UI Not Displaying
- Ensure display server is installed
- Check if PySide6 is correctly installed: `pip list | grep PySide6`

### 3. Virtual Environment Issues
```bash
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Contributing

This project is an internal DJI tool, currently independently developed and maintained by hanson.

## License

Internal project, not open source.

---

**Last Updated**: 2026-04-08  
**Version**: v1.0.0 MVP

## GitHub Repository

**Repository**: https://github.com/steven771806612-sys/YOLO-training-platform  
**Version Tag**: v1.0.0  
**Clone Command**:
```bash
git clone https://github.com/steven771806612-sys/YOLO-training-platform.git
```

## Contact

**Developer**: hanson  
**Organization**: DJI  
**Email**: hanson@dji.com  
**Project Status**: 🟢 Active Development

## Statistics

```
Branch:          main
Commits:         11
Tags:            v1.0.0
Python Files:    35
Lines of Code:   2,206
Documentation:   12 files
Test Coverage:   74%
```

## Documentation

- [Quick Start Guide](QUICKSTART.md)
- [Build Guide](BUILD_GUIDE.md)
- [Development Status](DEVELOPMENT_STATUS.md)
- [Project Summary](PROJECT_SUMMARY.md)
- [Progress Dashboard](PROGRESS_DASHBOARD.md)
- [Environment Compatibility](环境兼容性说明.md)
- [Deployment Guide](DEPLOYMENT_PACKAGE_README.md)

---

**Thank you for using YOLO Training & Validation Platform!**

# Vehicle Detection

[Version française](README.md)

Vehicle detection project using PyTorch and OpenCV.

## Requirements

- Python 3.10 or newer
- Windows PowerShell, or an equivalent terminal

## Installation

Clone the project:

```powershell
git clone https://github.com/nevekkeven/vehicle-detection.git
cd vehicle-detection
```

Create and activate the virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Install the project in editable mode:

```powershell
python -m pip install -e .
```

## Run

From the project root:

```powershell
python -m src.main
```

The generated video is written to:

```text
output.mp4
```

## Useful Structure

```text
assets/
  images/
  videos/
src/
  main.py
  object_detector.py
  capturers/
  image_processors/
  ui/
```

# Détection de véhicules

[English version](README.en.md)

Projet de détection de véhicules avec PyTorch et OpenCV.

## Prérequis

- Python 3.10 ou plus récent
- Windows PowerShell, ou un terminal équivalent

## Installation

Cloner le projet :

```powershell
git clone https://github.com/nevekkeven/vehicle-detection.git
cd vehicle-detection
```

Créer et activer l'environnement virtuel :

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Installer le projet en mode éditable :

```powershell
python -m pip install -e .
```

## Lancement

Depuis la racine du projet :

```powershell
python -m src.main
```

La vidéo générée est écrite dans :

```text
output.mp4
```

## Structure utile

```text
assets/
  images/
  videos/
src/
  main.py
  object_detector.py
  capturers/
  image_processors/
  iu/
```

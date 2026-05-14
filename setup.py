from pathlib import Path

from setuptools import find_packages, setup


ROOT_DIR = Path(__file__).parent
REQUIREMENTS_FILE = ROOT_DIR / "requirements.txt"


def read_requirements():
    requirements = []
    for line in REQUIREMENTS_FILE.read_text(encoding="utf-8").splitlines():
        requirement = line.strip()
        if requirement and not requirement.startswith("#"):
            requirements.append(requirement)
    return requirements

setup(
    name="vehicle_detection",
    version="0.1.0",
    packages=find_packages(),
    install_requires=read_requirements(),
    author="Keven Dubé",
    description="Vehicle detection with PyTorch and OpenCV",
    python_requires=">=3.10",
)

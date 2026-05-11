from setuptools import setup, find_packages

setup(
    name="vehicle_detection",
    version="0.1.0",
    packages=find_packages(),
    install_requires=['pillow', 'numpy', 'opencv-python', 'torch', 'torchvision', 'matplotlib'],
    author="Keven Dube",
    description="Vehicle detection with PyTorch and OpenCV",
)

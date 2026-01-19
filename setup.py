"""Setup configuration for Slot Machine Game."""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_path = Path(__file__).parent / "README.md"
long_description = ""
if readme_path.exists():
    long_description = readme_path.read_text(encoding="utf-8")

setup(
    name="slot-machine-game",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Production-grade slot machine game with security and persistence",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/slot-machine-game",
    packages=find_packages(include=["src", "src.*", "tests"]),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: X11 Applications",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Natural Language :: English",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Games/Entertainment",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pygame>=2.1.0",
    ],
    entry_points={
        "console_scripts": [
            "slot-machine=main:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)

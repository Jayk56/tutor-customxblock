import os # Import the os module
from setuptools import find_packages, setup

setup(
    name="tutor-customxblock",
    version="0.1.0",
    author="Your Name", # Replace with your name
    author_email="your.email@example.com", # Replace with your email
    description="A Tutor plugin to install my custom XBlock.",
    long_description=open("README.rst").read() if os.path.exists("README.rst") else "",
    packages=find_packages(include=["tutor_customxblock", "tutor_customxblock.*"]),
    include_package_data=True,
    python_requires=">=3.8",
    install_requires=[
        "tutor>=19.0.0", # Compatible with Tutor v19
    ],
    entry_points={
        "tutor.plugin.v1": [
            "customxblock = tutor_customxblock.plugin",
        ]
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License", # Choose your license
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Framework :: Django",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
)

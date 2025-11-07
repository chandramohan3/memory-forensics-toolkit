from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="memory-forensics-toolkit",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A comprehensive memory forensics analysis toolkit",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/memory-forensics-toolkit",
    packages=find_packages(),
    package_data={
        "": ["*.json", "*.yaml", "*.yml"],
    },
    install_requires=[
        "volatility3>=2.0.0",
        "pandas>=1.3.0",
        "python-magic>=0.4.24",
        "python-evtx>=1.1.2",
        "pylnk3>=0.4.2",
        "pefile>=2021.5.24",
        "colorama>=0.4.4",
        "rich>=10.11.0",
        "pytsk3>=20210419",
        "yara-python>=4.1.0",
        "python-registry>=1.3.1",
        "pytest>=6.2.5",
        "pytest-cov>=2.12.1"
    ],
    entry_points={
        'console_scripts': [
            'mftool=src.main:main',
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.7',
)

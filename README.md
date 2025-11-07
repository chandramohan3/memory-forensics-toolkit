# Memory Forensics Toolkit

A comprehensive toolkit for analyzing memory dumps from Windows systems. This toolkit is designed to help digital forensics professionals and security analysts investigate compromised systems by extracting and analyzing volatile memory artifacts.

## 🚀 Features

- **Process Analysis**: Enumerate running processes, their details, and detect suspicious processes
- **Network Analysis**: Extract active connections, listening ports, and detect suspicious network activity
- **Kernel Module Analysis**: List loaded modules, detect rootkits, and analyze kernel callbacks
- **Registry Analysis**: Examine autoruns, persistence mechanisms, and system configuration
- **Memory Forensics**: Extract and analyze strings, handles, and other memory artifacts
- **Automated Reporting**: Generate detailed reports in JSON format

## 🛠️ Installation

### Prerequisites

- Python 3.7 or higher
- Windows, Linux, or macOS
- 8GB+ RAM recommended for large memory dumps

### Quick Start

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/memory_forensics_toolkit.git
   cd memory_forensics_toolkit
   ```

2. Run the setup script (Windows):
   ```
   run.bat
   ```
   
   Or manually set up the environment:
   ```bash
   # Create and activate virtual environment
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Install in development mode
   pip install -e .
   ```

## 🚀 Usage

### Basic Usage

```bash
# Run all analysis modules on a memory dump
mftool path/to/memory.dmp --all

# Run specific analysis modules
mftool path/to/memory.dmp --processes --network

# Save results to a JSON file
mftool path/to/memory.dmp --all --output results.json
```

### Using the Test Script

```bash
# Create a test memory dump (10MB)
python create_test_dump.py test_memory.dmp 10

# Parse and display the test dump
python parse_test_dump.py test_memory.dmp

# Analyze the test dump with the toolkit
python test_script.py test_memory.dmp
```

### Command Line Options

```
usage: mftool [-h] [-p] [-n] [-m] [-r] [-s] [-a] [-o OUTPUT] memory_dump

positional arguments:
  memory_dump           Path to the memory dump file

options:
  -h, --help            show this help message and exit
  -p, --processes       Analyze running processes
  -n, --network         Analyze network connections
  -m, --modules         Analyze kernel modules
  -r, --registry        Analyze registry hives
  -s, --strings         Extract and analyze strings
  -a, --all             Run all analysis modules
  -o OUTPUT, --output OUTPUT
                        Output file for results (JSON format)
```

## 🧩 Project Structure

```
memory_forensics_toolkit/
├── src/                    # Source code
│   ├── __init__.py         # Package initialization
│   ├── main.py             # Main entry point
│   ├── process_analyzer.py # Process analysis module
│   ├── network_analyzer.py # Network analysis module
│   ├── module_analyzer.py  # Kernel module analysis
│   ├── registry_analyzer.py# Registry analysis
│   └── utils.py            # Utility functions
├── tests/                  # Unit and integration tests
├── data/                   # Sample memory dumps
├── docs/                   # Documentation
├── create_test_dump.py     # Create test memory dumps
├── parse_test_dump.py      # Parse test memory dumps
├── test_script.py          # Test script
├── run.bat                 # Windows setup script
├── setup.py                # Package setup
└── requirements.txt        # Dependencies
```

## 📊 Example Output

### Process Analysis
```
PROCESS ANALYSIS
----------------------------------------
Found 42 running processes
Found 3 suspicious processes
Found 1 orphaned processes
```

### Network Analysis
```
NETWORK ANALYSIS
----------------------------------------
Found 12 active connections
Found 5 listening ports
Found 2 suspicious connections
```

### Kernel Module Analysis
```
KERNEL MODULE ANALYSIS
----------------------------------------
Found 28 loaded modules
Found 1 unlinked/hidden modules
Found 3 SSDT hooks
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built on top of the amazing [Volatility 3](https://github.com/volatilityfoundation/volatility3) framework
- Inspired by various open-source memory forensics tools
- Thanks to all contributors who have helped improve this project

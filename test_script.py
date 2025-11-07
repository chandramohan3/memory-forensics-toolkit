#!/usr/bin/env python3
"""
Test script for Memory Forensics Toolkit.
This script demonstrates how to use the toolkit to analyze a memory dump.
"""
import os
import sys
import logging
from pathlib import Path

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src import (
    ProcessAnalyzer,
    NetworkAnalyzer,
    ModuleAnalyzer,
    RegistryAnalyzer,
    format_hex,
    format_size
)

def setup_logging():
    """Set up logging configuration."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('memory_forensics.log'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

def analyze_memory_dump(memory_dump_path: str):
    """
    Analyze a memory dump using the Memory Forensics Toolkit.
    
    Args:
        memory_dump_path: Path to the memory dump file
    """
    logger = setup_logging()
    
    # Check if the memory dump exists
    if not os.path.isfile(memory_dump_path):
        logger.error(f"Memory dump file not found: {memory_dump_path}")
        return
    
    logger.info(f"Starting analysis of memory dump: {memory_dump_path}")
    
    try:
        # Initialize analyzers
        process_analyzer = ProcessAnalyzer(memory_dump_path)
        network_analyzer = NetworkAnalyzer(memory_dump_path)
        module_analyzer = ModuleAnalyzer(memory_dump_path)
        registry_analyzer = RegistryAnalyzer(memory_dump_path)
        
        # Run analyses
        logger.info("Running process analysis...")
        process_results = process_analyzer.analyze()
        
        logger.info("Running network analysis...")
        network_results = network_analyzer.analyze()
        
        logger.info("Running kernel module analysis...")
        module_results = module_analyzer.analyze()
        
        logger.info("Running registry analysis...")
        registry_results = registry_analyzer.analyze()
        
        # Print summary
        print("\n" + "="*80)
        print("MEMORY FORENSICS TOOLKIT - ANALYSIS SUMMARY")
        print("="*80)
        
        # Process Analysis Summary
        print("\nPROCESS ANALYSIS")
        print("-"*40)
        if 'process_list' in process_results.data:
            print(f"Found {len(process_results.data['process_list'])} running processes")
        if 'suspicious_processes' in process_results.data:
            print(f"Found {len(process_results.data['suspicious_processes'])} suspicious processes")
        if 'orphan_processes' in process_results.data:
            print(f"Found {len(process_results.data['orphan_processes'])} orphaned processes")
        
        # Network Analysis Summary
        print("\nNETWORK ANALYSIS")
        print("-"*40)
        if 'active_connections' in network_results.data:
            print(f"Found {len(network_results.data['active_connections'])} active connections")
        if 'listening_ports' in network_results.data:
            print(f"Found {len(network_results.data['listening_ports'])} listening ports")
        if 'suspicious_connections' in network_results.data:
            print(f"Found {len(network_results.data['suspicious_connections'])} suspicious connections")
        
        # Module Analysis Summary
        print("\nKERNEL MODULE ANALYSIS")
        print("-"*40)
        if 'loaded_modules' in module_results.data:
            print(f"Found {len(module_results.data['loaded_modules'])} loaded modules")
        if 'unlinked_modules' in module_results.data:
            print(f"Found {len(module_results.data['unlinked_modules'])} unlinked/hidden modules")
        if 'ssdt_hooks' in module_results.data:
            print(f"Found {len(module_results.data['ssdt_hooks'])} SSDT hooks")
        
        # Registry Analysis Summary
        print("\nREGISTRY ANALYSIS")
        print("-"*40)
        if 'autoruns' in registry_results.data:
            print(f"Found {len(registry_results.data['autoruns'])} autorun entries")
        if 'persistence_mechanisms' in registry_results.data:
            print(f"Found {len(registry_results.data['persistence_mechanisms'])} persistence mechanisms")
        if 'execution_evidence' in registry_results.data:
            print(f"Found {len(registry_results.data['execution_evidence'])} execution evidence entries")
        
        # Save detailed results to files
        output_dir = "analysis_results"
        os.makedirs(output_dir, exist_ok=True)
        
        def save_results(data, filename):
            import json
            with open(os.path.join(output_dir, filename), 'w') as f:
                json.dump(data, f, indent=2, default=str)
        
        save_results(process_results.data, "process_analysis.json")
        save_results(network_results.data, "network_analysis.json")
        save_results(module_results.data, "module_analysis.json")
        save_results(registry_results.data, "registry_analysis.json")
        
        print(f"\nDetailed results saved to the '{output_dir}' directory.")
        
    except Exception as e:
        logger.error(f"Error during analysis: {str(e)}", exc_info=True)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <path_to_memory_dump>")
        sys.exit(1)
    
    memory_dump_path = sys.argv[1]
    analyze_memory_dump(memory_dump_path)

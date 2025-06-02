"""
Test basic setup and MATLAB connectivity
"""
import pytest
import sys
import os


def test_python_version():
    """Test Python version compatibility"""
    assert sys.version_info >= (3, 8), "Python 3.8+ required"


def test_matlab_engine_import():
    """Test MATLAB Engine import"""
    try:
        import matlab.engine
        print("✓ MATLAB Engine available")
        return True
    except ImportError:
        print("✗ MATLAB Engine not installed")
        return False


def test_mcp_import():
    """Test MCP package import"""
    try:
        import mcp
        print("✓ MCP package available")
        return True
    except ImportError:
        print("✗ MCP package not installed")
        return False


if __name__ == "__main__":
    print("=== Setup Verification ===")
    test_python_version()
    test_matlab_engine_import()
    test_mcp_import()
    print("Setup verification complete!")

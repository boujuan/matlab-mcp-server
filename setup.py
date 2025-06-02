from setuptools import setup, find_packages

setup(
    name="matlab-mcp-server",
    version="0.1.0",
    description="MATLAB Simulink MCP Server for Gradio Agents Hackathon 2025",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "mcp>=1.0.0",
        "numpy>=1.24.0",
        "python-dotenv>=1.0.0",
        "pydantic>=2.0.0",
        "typer>=0.9.0",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "matlab-mcp=src.server:main",
        ],
    },
)
"""
MATLAB MCP Server
A Model Control Protocol server for MATLAB/Simulink integration
"""

__version__ = "0.1.0"
__author__ = "Rasel Mahmud"

#!/bin/bash

# MATLAB MCP Server Wrapper Script
# This script sets up the required environment and starts the MCP server

# Change to the server directory
cd /home/boujuan/Coding/matlab-mcp-server

# Set MATLAB root directory
MATLAB_ROOT="/usr/local/MATLAB/R2025a"

# Check if MATLAB is installed
if [ ! -d "$MATLAB_ROOT" ]; then
    echo "Error: MATLAB not found at $MATLAB_ROOT" >&2
    exit 1
fi

# Set library path for MATLAB engine
export LD_LIBRARY_PATH="$MATLAB_ROOT/bin/glnxa64:$LD_LIBRARY_PATH"

# Set Python path to include local matlab module
export PYTHONPATH="$(pwd):$PYTHONPATH"

# Create workspace directory if it doesn't exist
mkdir -p workspace

# Debug info to stderr (not stdout which must be JSON only)
echo "Starting MATLAB Simulink MCP Server..." >&2
echo "MATLAB Root: $MATLAB_ROOT" >&2
echo "Working Directory: $(pwd)" >&2
echo "Workspace Directory: $(pwd)/workspace" >&2

# Start the server (stdout will be JSON-RPC only)
exec python -m src.server
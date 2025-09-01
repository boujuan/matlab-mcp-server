#!/bin/bash

# Test script for Simulink operations
# Sets up environment and runs the test

# Set MATLAB root directory
MATLAB_ROOT="/usr/local/MATLAB/R2025a"

# Set library path for MATLAB engine
export LD_LIBRARY_PATH="$MATLAB_ROOT/bin/glnxa64:$LD_LIBRARY_PATH"

# Set Python path to include local matlab module
export PYTHONPATH="$(pwd):$PYTHONPATH"

echo "Testing Simulink Operations with proper environment..."
echo "MATLAB Root: $MATLAB_ROOT"
echo "LD_LIBRARY_PATH set"
echo ""

# Run the test
python test_simulink_operations.py
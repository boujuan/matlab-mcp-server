# MATLAB MCP Server Installation Guide

## Prerequisites

1. **MATLAB Installation**
   - MATLAB R2025a or later with Simulink
   - Verify installation: `which matlab`
   - Default location: `/usr/local/MATLAB/R2025a`

2. **Python 3.9-3.12**
   - The MATLAB Engine for Python supports Python 3.9, 3.10, 3.11, and 3.12
   - Verify version: `python --version`

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/matlab-mcp-server.git
cd matlab-mcp-server
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up MATLAB Engine for Python

Since the MATLAB Engine cannot be installed via pip, we need to copy it manually:

```bash
# Copy the MATLAB engine module to the project directory
cp -r /usr/local/MATLAB/R2025a/extern/engines/python/dist/matlab ./

# Create the architecture configuration file
echo -e "glnxa64\n/usr/local/MATLAB/R2025a/bin/glnxa64\n./matlab/engine/glnxa64\n/usr/local/MATLAB/R2025a/extern/bin/glnxa64" > matlab/engine/_arch.txt

# Copy the architecture-specific libraries
cp -r /usr/local/MATLAB/R2025a/extern/engines/python/dist/matlab/engine/glnxa64 ./matlab/engine/
```

### 4. Test the Installation

```bash
# Set the library path and test
export LD_LIBRARY_PATH=/usr/local/MATLAB/R2025a/bin/glnxa64:$LD_LIBRARY_PATH
python test_client.py
```

You should see:
```
✅ MATLAB Engine import OK
✅ MCP package import OK
✅ MATLAB test: 2 + 2 = 4.0
✅ MATLAB Engine manager imported
✅ Model CRUD operations imported  
✅ Simulation operations imported
🎉 All tests passed!
```

### 5. Run the Server

Use the provided wrapper script:

```bash
./run_server.sh
```

Or manually with environment setup:

```bash
export LD_LIBRARY_PATH=/usr/local/MATLAB/R2025a/bin/glnxa64:$LD_LIBRARY_PATH
python -m src.server
```

## Claude Desktop Integration

### 1. Locate Claude Desktop Configuration

Configuration file location:
- **Linux**: `~/.config/Claude/claude_desktop_config.json`
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

### 2. Add MATLAB MCP Server Configuration

Edit the configuration file and add to the `mcpServers` section:

```json
{
  "mcpServers": {
    "matlab-simulink": {
      "command": "/bin/bash",
      "args": [
        "/home/boujuan/Coding/matlab-mcp-server/run_server.sh"
      ],
      "env": {
        "WORKSPACE_DIR": "${CLAUDE_PROJECT_DIR}/simulink_workspace"
      }
    }
  }
}
```

### 3. Restart Claude Desktop

After saving the configuration, restart Claude Desktop to load the new MCP server.

## Troubleshooting

### MATLAB Engine Import Error

If you see `ModuleNotFoundError: No module named 'matlab'`:
- Ensure the matlab module is copied to the project directory
- Check that `_arch.txt` exists in `matlab/engine/`
- Verify the library path is set correctly

### Library Loading Error

If you see `libmx.so: cannot open shared object file`:
- Set the LD_LIBRARY_PATH: `export LD_LIBRARY_PATH=/usr/local/MATLAB/R2025a/bin/glnxa64:$LD_LIBRARY_PATH`
- Check MATLAB installation path is correct

### MATLAB License Error

If MATLAB fails to start:
- Verify your MATLAB license is valid
- Check that MATLAB can be started normally: `matlab -batch "disp('test')"`

### Permission Denied

If you get permission errors:
- Ensure the wrapper script is executable: `chmod +x run_server.sh`
- Check file permissions in the matlab directory

## Available MCP Tools

Once installed, the following tools are available through Claude:

- **create_model**: Create a new Simulink model
- **load_model**: Load an existing Simulink model
- **list_models**: List all available models
- **delete_model**: Delete a Simulink model
- **add_block**: Add blocks to a model
- **run_simulation**: Run a simulation
- **get_simulation_status**: Check simulation status

## Example Usage

After installation, you can ask Claude to:
- "Create a new Simulink model called 'test_model'"
- "Add a sine wave source and scope to the model"
- "Run a 10-second simulation"
- "Show me all available models"

## System Requirements

- **OS**: Linux (x86_64), macOS (Intel/Apple Silicon), Windows
- **RAM**: Minimum 4GB (8GB recommended)
- **Disk**: 100MB for MCP server + MATLAB installation space
- **MATLAB**: R2025a or later with Simulink license
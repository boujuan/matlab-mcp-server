"""
MATLAB Simulink MCP Server
Model Control Protocol server for MATLAB/Simulink integration
"""
import asyncio
import logging
from typing import Any, Sequence
from mcp.server import Server
from mcp.types import (
    Resource, Tool, TextContent, ImageContent, EmbeddedResource
)
import mcp.server.stdio
from .matlab_engine import matlab_engine
from .tools.model_crud import model_crud
from .tools.simulation import simulation

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create MCP server instance
server = Server("matlab-simulink-mcp")


@server.list_resources()
async def list_resources() -> list[Resource]:
    """List available resources"""
    return [
        Resource(
            uri="workspace://models",
            name="Simulink Models",
            description="Available Simulink models in workspace",
            mimeType="application/json"
        )
    ]


@server.read_resource()
async def read_resource(uri: str) -> str:
    """Read resource content"""
    if uri == "workspace://models":
        models = await model_crud.list_models()
        import json
        return json.dumps(models, indent=2)
    else:
        raise ValueError(f"Unknown resource: {uri}")


@server.list_tools()
async def list_tools() -> list[Tool]:
    """List available tools"""
    return [
        Tool(
            name="create_model",
            description="Create a new Simulink model",
            inputSchema={
                "type": "object",
                "properties": {
                    "model_name": {"type": "string", "description": "Name of the model to create"},
                    "description": {"type": "string", "description": "Optional description"}
                },
                "required": ["model_name"]
            }
        ),
        Tool(
            name="load_model",
            description="Load an existing Simulink model",
            inputSchema={
                "type": "object",
                "properties": {
                    "model_name": {"type": "string", "description": "Name of the model to load"}
                },
                "required": ["model_name"]
            }
        ),
        Tool(
            name="list_models",
            description="List all available Simulink models",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="delete_model",
            description="Delete a Simulink model",
            inputSchema={
                "type": "object",
                "properties": {
                    "model_name": {"type": "string", "description": "Name of the model to delete"}
                },
                "required": ["model_name"]
            }
        ),
        Tool(
            name="add_block",
            description="Add a block to a Simulink model",
            inputSchema={
                "type": "object",
                "properties": {
                    "model_name": {"type": "string", "description": "Name of the model"},
                    "block_type": {"type": "string", "description": "Type of block (e.g., 'built-in/Gain')"},
                    "block_name": {"type": "string", "description": "Name for the new block"},
                    "position": {"type": "array", "items": {"type": "number"}, "description": "Block position [x1, y1, x2, y2]"}
                },
                "required": ["model_name", "block_type", "block_name"]
            }
        ),
        Tool(
            name="run_simulation",
            description="Run simulation on a Simulink model",
            inputSchema={
                "type": "object",
                "properties": {
                    "model_name": {"type": "string", "description": "Name of the model to simulate"},
                    "sim_time": {"type": "number", "description": "Simulation time in seconds", "default": 10.0}
                },
                "required": ["model_name"]
            }
        ),
        Tool(
            name="get_simulation_status",
            description="Get simulation status for a model",
            inputSchema={
                "type": "object",
                "properties": {
                    "model_name": {"type": "string", "description": "Name of the model"}
                },
                "required": ["model_name"]
            }
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> Sequence[TextContent]:
    """Handle tool calls"""
    try:
        if name == "create_model":
            result = await model_crud.create_model(
                arguments["model_name"],
                arguments.get("description", "")
            )
        elif name == "load_model":
            result = await model_crud.load_model(arguments["model_name"])
        elif name == "list_models":
            result = await model_crud.list_models()
        elif name == "delete_model":
            result = await model_crud.delete_model(arguments["model_name"])
        elif name == "add_block":
            result = await model_crud.add_block(
                arguments["model_name"],
                arguments["block_type"],
                arguments["block_name"],
                arguments.get("position")
            )
        elif name == "run_simulation":
            result = await simulation.run_simulation(
                arguments["model_name"],
                arguments.get("sim_time", 10.0)
            )
        elif name == "get_simulation_status":
            result = await simulation.get_simulation_status(arguments["model_name"])
        else:
            raise ValueError(f"Unknown tool: {name}")

        import json
        return [TextContent(type="text", text=json.dumps(result, indent=2))]

    except Exception as e:
        logger.error(f"Tool {name} failed: {e}")
        error_result = {"success": False, "error": str(e)}
        import json
        return [TextContent(type="text", text=json.dumps(error_result, indent=2))]


async def main():
    """Main server function"""
    logger.info("Starting MATLAB Simulink MCP Server...")

    # Start MATLAB engine
    if not await matlab_engine.start_engine():
        logger.error("Failed to start MATLAB engine")
        return

    try:
        # Run the MCP server
        async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
            await server.run(
                read_stream,
                write_stream,
                server.create_initialization_options()
            )
    finally:
        # Cleanup
        await matlab_engine.stop_engine()
        logger.info("Server shutdown complete")

if __name__ == "__main__":
    asyncio.run(main())

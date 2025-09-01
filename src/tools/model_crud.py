"""
Simulink Model CRUD Operations
Handles creating, reading, updating, and deleting Simulink models
"""
import asyncio
from typing import Dict, List, Any, Optional
from pathlib import Path
import json
from ..matlab_engine import matlab_engine


class SimulinkModelCRUD:
    """CRUD operations for Simulink models"""

    def __init__(self):
        self.workspace_dir = Path("./workspace")
        self.workspace_dir.mkdir(exist_ok=True)

    async def create_model(self, model_name: str, description: str = "") -> Dict[str, Any]:
        """Create a new Simulink model"""
        try:
            # Create new model
            command = f"new_system('{model_name}')"
            await matlab_engine.execute_command(command)

            # Save model to workspace
            model_path = self.workspace_dir / f"{model_name}.slx"
            save_command = f"save_system('{model_name}', '{model_path}')"
            await matlab_engine.execute_command(save_command)

            return {
                "success": True,
                "model_name": model_name,
                "path": str(model_path),
                "description": description,
                "message": f"Model '{model_name}' created successfully"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to create model '{model_name}'"
            }

    async def load_model(self, model_name: str) -> Dict[str, Any]:
        """Load/open an existing Simulink model"""
        try:
            # Try to load from workspace first
            model_path = self.workspace_dir / f"{model_name}.slx"

            if model_path.exists():
                command = f"load_system('{model_path}')"
                await matlab_engine.execute_command(command)

                # Open the model for editing
                open_command = f"open_system('{model_name}')"
                await matlab_engine.execute_command(open_command)

                return {
                    "success": True,
                    "model_name": model_name,
                    "path": str(model_path),
                    "message": f"Model '{model_name}' loaded successfully"
                }
            else:
                return {
                    "success": False,
                    "error": "Model file not found",
                    "message": f"Model '{model_name}' not found in workspace"
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to load model '{model_name}'"
            }

    async def list_models(self) -> Dict[str, Any]:
        """List all available models in workspace"""
        try:
            # Find both .slx (newer) and .mdl (older) model files
            slx_files = list(self.workspace_dir.glob("*.slx"))
            mdl_files = list(self.workspace_dir.glob("*.mdl"))
            model_files = slx_files + mdl_files
            models = [{"name": f.stem, "path": str(f)} for f in model_files]

            # Also get currently loaded models
            try:
                loaded_models = await matlab_engine.execute_command("find_system('type', 'block_diagram')")
            except:
                loaded_models = []

            return {
                "success": True,
                "workspace_models": models,
                "loaded_models": loaded_models if loaded_models else [],
                "count": len(models)
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to list models"
            }

    async def delete_model(self, model_name: str) -> Dict[str, Any]:
        """Delete a Simulink model"""
        try:
            # Close model if open
            try:
                close_command = f"close_system('{model_name}', 0)"
                await matlab_engine.execute_command(close_command)
            except:
                pass  # Model might not be loaded

            # Delete file
            model_path = self.workspace_dir / f"{model_name}.slx"
            if model_path.exists():
                model_path.unlink()

            return {
                "success": True,
                "model_name": model_name,
                "message": f"Model '{model_name}' deleted successfully"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to delete model '{model_name}'"
            }

    async def add_block(self, model_name: str, block_type: str, block_name: str, position: List[int] = None) -> Dict[str, Any]:
        """Add a block to the model"""
        try:
            if position is None:
                position = [100, 100, 150, 130]

            # Add block command
            block_path = f"{model_name}/{block_name}"
            command = f"add_block('{block_type}', '{block_path}', 'Position', {position})"
            await matlab_engine.execute_command(command)

            return {
                "success": True,
                "model_name": model_name,
                "block_name": block_name,
                "block_type": block_type,
                "position": position,
                "message": f"Block '{block_name}' added to model '{model_name}'"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to add block '{block_name}' to model '{model_name}'"
            }


# Global CRUD instance
model_crud = SimulinkModelCRUD()

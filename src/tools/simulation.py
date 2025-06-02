"""
Simulink Simulation Operations
Handles running simulations and collecting results
"""
import asyncio
from typing import Dict, List, Any, Optional
import numpy as np
from ..matlab_engine import matlab_engine


class SimulinkSimulation:
    """Handles Simulink model simulation"""

    async def run_simulation(self, model_name: str, sim_time: float = 10.0, **sim_params) -> Dict[str, Any]:
        """Run simulation on a Simulink model"""
        try:
            # Set simulation parameters
            if sim_params:
                for param, value in sim_params.items():
                    command = f"set_param('{model_name}', '{param}', '{value}')"
                    await matlab_engine.execute_command(command)

            # Set simulation time
            time_command = f"set_param('{model_name}', 'StopTime', '{sim_time}')"
            await matlab_engine.execute_command(time_command)

            # Run simulation
            sim_command = f"sim('{model_name}')"
            result = await matlab_engine.execute_command(sim_command)

            # Get simulation output (if any)
            try:
                # Try to get 'out' variable which is common output name
                output_data = await matlab_engine.execute_command("out")
                sim_output = self._parse_simulation_output(output_data)
            except:
                sim_output = None

            return {
                "success": True,
                "model_name": model_name,
                "simulation_time": sim_time,
                "parameters": sim_params,
                "output": sim_output,
                "message": f"Simulation completed for model '{model_name}'"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Simulation failed for model '{model_name}'"
            }

    async def get_simulation_status(self, model_name: str) -> Dict[str, Any]:
        """Get current simulation status"""
        try:
            status_command = f"get_param('{model_name}', 'SimulationStatus')"
            status = await matlab_engine.execute_command(status_command)

            return {
                "success": True,
                "model_name": model_name,
                "status": status,
                "message": f"Status retrieved for model '{model_name}'"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to get status for model '{model_name}'"
            }

    async def stop_simulation(self, model_name: str) -> Dict[str, Any]:
        """Stop running simulation"""
        try:
            command = f"set_param('{model_name}', 'SimulationCommand', 'stop')"
            await matlab_engine.execute_command(command)

            return {
                "success": True,
                "model_name": model_name,
                "message": f"Simulation stopped for model '{model_name}'"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to stop simulation for model '{model_name}'"
            }

    def _parse_simulation_output(self, output_data) -> Optional[Dict[str, Any]]:
        """Parse MATLAB simulation output data"""
        try:
            # This is a simplified parser - you might need to customize
            # based on your specific simulation output format
            if hasattr(output_data, 'time') and hasattr(output_data, 'signals'):
                return {
                    "time": output_data.time.tolist() if hasattr(output_data.time, 'tolist') else str(output_data.time),
                    # Simplified - you might want more processing
                    "signals": str(output_data.signals)
                }
            return {"raw_output": str(output_data)}
        except:
            return None


# Global simulation instance
simulation = SimulinkSimulation()

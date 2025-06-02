"""
MATLAB Engine wrapper for MCP Server
Handles MATLAB/Simulink operations with proper error handling
"""
import matlab.engine
import asyncio
import logging
from typing import Optional, Dict, Any, List
from pathlib import Path


class MATLABEngineManager:
    """Manages MATLAB Engine connection and operations"""

    def __init__(self):
        self.engine: Optional[matlab.engine.MatlabEngine] = None
        self.logger = logging.getLogger(__name__)

    async def start_engine(self) -> bool:
        """Start MATLAB engine asynchronously"""
        try:
            self.logger.info("Starting MATLAB engine...")
            # Run engine start in thread pool to avoid blocking
            loop = asyncio.get_event_loop()
            self.engine = await loop.run_in_executor(
                None, matlab.engine.start_matlab
            )
            self.logger.info("MATLAB engine started successfully")
            return True
        except Exception as e:
            self.logger.error(f"Failed to start MATLAB engine: {e}")
            return False

    async def stop_engine(self):
        """Stop MATLAB engine"""
        if self.engine:
            try:
                self.engine.quit()
                self.engine = None
                self.logger.info("MATLAB engine stopped")
            except Exception as e:
                self.logger.error(f"Error stopping MATLAB engine: {e}")

    async def execute_command(self, command: str) -> Any:
        """Execute MATLAB command"""
        if not self.engine:
            raise RuntimeError("MATLAB engine not started")

        try:
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(
                None, self.engine.eval, command
            )
            return result
        except Exception as e:
            self.logger.error(f"MATLAB command failed: {command}, Error: {e}")
            raise

    def is_connected(self) -> bool:
        """Check if engine is connected"""
        return self.engine is not None


# Global engine instance
matlab_engine = MATLABEngineManager()

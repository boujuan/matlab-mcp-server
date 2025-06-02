"""
Simple MCP client test for the MATLAB Simulink server
"""
import asyncio
import json
import subprocess
import sys
from pathlib import Path


async def test_basic_setup():
    """Test basic setup without running full MCP server"""
    print("=== Testing Basic Setup ===")

    # Test imports
    try:
        import matlab.engine
        print("✅ MATLAB Engine import OK")
    except ImportError:
        print("❌ MATLAB Engine not available")
        return False

    try:
        import mcp
        print("✅ MCP package import OK")
    except ImportError:
        print("❌ MCP package not available")
        return False

    # Test MATLAB connection
    try:
        print("🔗 Testing MATLAB connection...")
        eng = matlab.engine.start_matlab()
        result = eng.eval("2 + 2")
        print(f"✅ MATLAB test: 2 + 2 = {result}")
        eng.quit()
        return True
    except Exception as e:
        print(f"❌ MATLAB connection failed: {e}")
        return False


async def test_server_components():
    """Test server components individually"""
    print("\n=== Testing Server Components ===")

    try:
        # Test engine manager
        from src.matlab_engine import matlab_engine
        print("✅ MATLAB Engine manager imported")

        # Test CRUD operations
        from src.tools.model_crud import model_crud
        print("✅ Model CRUD operations imported")

        # Test simulation
        from src.tools.simulation import simulation
        print("✅ Simulation operations imported")

        return True
    except Exception as e:
        print(f"❌ Component import failed: {e}")
        return False

if __name__ == "__main__":
    async def run_tests():
        if await test_basic_setup():
            if await test_server_components():
                print("\n🎉 All tests passed! Your server should be ready to run.")
                print("\nTo start the server:")
                print("python -m src.server")
            else:
                print("\n⚠️ Component tests failed - check your code")
        else:
            print("\n❌ Basic setup failed - check your MATLAB installation")

    asyncio.run(run_tests())

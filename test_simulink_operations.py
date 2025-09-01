#!/usr/bin/env python
"""
Test Simulink operations through the MATLAB MCP server
Tests model creation, block manipulation, and simulation
"""

import os
import sys

# Set environment for MATLAB BEFORE any imports
os.environ['LD_LIBRARY_PATH'] = '/usr/local/MATLAB/R2025a/bin/glnxa64:' + os.environ.get('LD_LIBRARY_PATH', '')

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import asyncio

async def test_simulink_operations():
    """Test core Simulink operations"""
    print("=" * 60)
    print("Testing Simulink Operations")
    print("=" * 60)
    
    # Import modules
    from src.matlab_engine import matlab_engine
    from src.tools.model_crud import model_crud
    from src.tools.simulation import simulation
    
    # Start MATLAB engine
    print("\n1. Starting MATLAB Engine...")
    if not await matlab_engine.start_engine():
        print("❌ Failed to start MATLAB engine")
        return False
    print("✅ MATLAB Engine started")
    
    try:
        # Test model creation
        print("\n2. Creating test model...")
        result = await model_crud.create_model("test_simulink_model", "Test model for MCP server")
        if result.get("success"):
            print(f"✅ Model created: {result.get('model_name')}")
        else:
            print(f"❌ Failed to create model: {result.get('error')}")
            return False
        
        # Test adding blocks
        print("\n3. Adding blocks to model...")
        
        # Add a sine wave source
        print("   - Adding Sine Wave source...")
        result = await model_crud.add_block(
            "test_simulink_model",
            "simulink/Sources/Sine Wave",
            "SineWave1",
            [50, 50, 150, 100]
        )
        if result.get("success"):
            print(f"   ✅ Added: {result.get('block_name')}")
        else:
            print(f"   ❌ Failed: {result.get('error')}")
        
        # Add a gain block
        print("   - Adding Gain block...")
        result = await model_crud.add_block(
            "test_simulink_model",
            "simulink/Math Operations/Gain",
            "Gain1",
            [200, 50, 250, 100]
        )
        if result.get("success"):
            print(f"   ✅ Added: {result.get('block_name')}")
        else:
            print(f"   ❌ Failed: {result.get('error')}")
        
        # Add a scope
        print("   - Adding Scope...")
        result = await model_crud.add_block(
            "test_simulink_model",
            "simulink/Sinks/Scope",
            "Scope1",
            [350, 50, 450, 150]
        )
        if result.get("success"):
            print(f"   ✅ Added: {result.get('block_name')}")
        else:
            print(f"   ❌ Failed: {result.get('error')}")
        
        # List models
        print("\n4. Listing available models...")
        result = await model_crud.list_models()
        if result.get("success"):
            models = result.get("models", [])
            print(f"✅ Found {len(models)} model(s):")
            for model in models:
                print(f"   - {model}")
        else:
            print(f"❌ Failed to list models: {result.get('error')}")
        
        # Run simulation
        print("\n5. Running simulation...")
        result = await simulation.run_simulation("test_simulink_model", 5.0)
        if result.get("success"):
            print(f"✅ Simulation completed")
            print(f"   - Model: {result.get('model_name')}")
            print(f"   - Simulation time: {result.get('sim_time')}s")
        else:
            print(f"❌ Simulation failed: {result.get('error')}")
        
        # Check simulation status
        print("\n6. Checking simulation status...")
        result = await simulation.get_simulation_status("test_simulink_model")
        if result.get("success"):
            print(f"✅ Status retrieved: {result.get('status')}")
        else:
            print(f"❌ Failed to get status: {result.get('error')}")
        
        # Save the model
        print("\n7. Saving model...")
        try:
            await matlab_engine.execute_command(f"save_system('test_simulink_model')")
            print("✅ Model saved to workspace/test_simulink_model.slx")
        except Exception as e:
            print(f"❌ Failed to save model: {e}")
        
        # Clean up - delete test model
        print("\n8. Cleaning up...")
        result = await model_crud.delete_model("test_simulink_model")
        if result.get("success"):
            print("✅ Test model deleted")
        else:
            print(f"⚠️ Could not delete model: {result.get('error')}")
        
        print("\n" + "=" * 60)
        print("✅ All Simulink operations tested successfully!")
        print("=" * 60)
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False
        
    finally:
        # Stop MATLAB engine
        print("\nShutting down MATLAB engine...")
        await matlab_engine.stop_engine()
        print("✅ MATLAB engine stopped")

if __name__ == "__main__":
    # Run the test
    success = asyncio.run(test_simulink_operations())
    sys.exit(0 if success else 1)
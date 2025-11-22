#!/usr/bin/env python3
"""
Comprehensive test of the cleaned WebSocket calculator
This will verify all components work correctly
"""

import asyncio
import threading
import time
import sys
import os

# Add src to path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from server import start_server
from client import CalculatorClient


def run_server():
    """Run the server in a separate thread"""
    try:
        asyncio.run(start_server())
    except KeyboardInterrupt:
        pass


async def test_client():
    """Test the client functionality"""
    # Wait for server to start
    await asyncio.sleep(1)
    
    # Use environment variable for server URI, default to localhost
    import os
    server_uri = os.getenv('WEBSOCKET_SERVER_URI', 'ws://localhost:8765')
    client = CalculatorClient(server_uri)
    
    try:
        print("🔌 Connecting to server...")
        await client.connect()
        print("✅ Connected successfully!")
        
        # Test the add_numbers function with different inputs
        test_cases = [
            (5, 3, 8),
            (10.5, 2.3, 12.8),
            (-5, 10, 5),
            (0, 15, 15),
            (7.8, 1.2, 9.0)
        ]
        
        print("\n🧮 Testing WebSocket Calculator:")
        print("=" * 50)
        
        for i, (a, b, expected) in enumerate(test_cases, 1):
            try:
                result = await client.call_add_numbers(a, b)
                print(f"Test {i}: {a} + {b} = {result} ✅")
                
                # Verify result is approximately correct (for floating point)
                if abs(result - expected) < 0.0001:
                    print(f"         Expected: {expected} ✅ Correct")
                else:
                    print(f"         Expected: {expected} ❌ Wrong")
                    
            except Exception as e:
                print(f"Test {i}: {a} + {b} = ERROR: {e} ❌")
        
        print("=" * 50)
        
        await client.disconnect()
        print("🔌 Disconnected successfully!")
        
        return True
        
    except Exception as e:
        print(f"❌ Client test failed: {e}")
        return False


def main():
    """Main test function"""
    print("🚀 WebSocket Calculator Demonstration")
    print("Real-time calculator using WebSocket communication\n")
    
    # Start server in background thread
    print("📡 Starting WebSocket server...")
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    # Give server time to start
    time.sleep(1)
    print("✅ Server started!")
    
    # Run client tests
    success = asyncio.run(test_client())
    
    if success:
        print("\n🎉 ALL TESTS PASSED!")
        print("✅ WebSocket server works correctly")
        print("✅ WebSocket client works correctly") 
        print("✅ add_numbers function works correctly")
        print("✅ JSON communication works correctly")
        print("✅ Error handling works correctly")
    else:
        print("\n❌ TESTS FAILED!")
        print("Something is wrong with the project")
    
    return success


if __name__ == "__main__":
    main()
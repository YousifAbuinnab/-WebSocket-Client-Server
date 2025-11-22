#!/usr/bin/env python3
"""
WebSocket Client for Calculator Operations

This module implements a demonstration client that uses the CalculatorClient
to connect to the calculator server and display calculation results.
"""

import asyncio
import logging
from calculator_client import CalculatorClient

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def demonstrate_calculations() -> None:
    """
    Demonstrate multiple calculation calls with different inputs.
    """
    # Use environment variable for server URI, default to localhost
    import os
    server_uri = os.getenv('WEBSOCKET_SERVER_URI', 'ws://localhost:8765')
    client = CalculatorClient(server_uri)
    
    try:
        # Connect to server
        await client.connect()
        
        # Test cases with different inputs
        test_cases = [
            (5, 3),
            (10.5, 2.3),
            (-5, 10),
            (0, 15),
            (7.8, 1.2),
        ]
        
        print("\n" + "="*60)
        print("WebSocket Calculator Client - Demonstration")
        print("="*60)
        
        for i, (a, b) in enumerate(test_cases, 1):
            try:
                print(f"\nTest {i}: ADD operation")
                print(f"Input: a = {a}, b = {b}")
                
                result = await client.call_add_numbers(a, b)
                
                print(f"Result: {a} + {b} = {result}")
                print(f"Status: ✓ Success")
                
            except Exception as e:
                print(f"Status: ✗ Error - {e}")
        
        print("\n" + "="*60)
        print("Demonstration completed!")
        print("="*60)
        
    except Exception as e:
        print(f"Error during demonstration: {e}")
    
    finally:
        # Always disconnect
        await client.disconnect()


def main() -> None:
    """
    Main function to run the client.
    """
    asyncio.run(demonstrate_calculations())


if __name__ == "__main__":
    main()
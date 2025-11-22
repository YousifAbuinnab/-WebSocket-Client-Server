#!/usr/bin/env python3
"""
WebSocket Server Handler Module

This module contains the WebSocketServer class that handles client connections
and processes calculation requests.
"""

import asyncio
import json
import logging
import websockets
from websockets import WebSocketServerProtocol
from typing import Dict, Any
from calculator import Calculator

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class WebSocketServer:
    """
    WebSocket server for handling calculator operations.
    """
    
    def __init__(self, host: str = "localhost", port: int = 8765):
        """
        Initialize the WebSocket server.
        
        Args:
            host: Server host address
            port: Server port number
        """
        self.host = host
        self.port = port
        self.calculator = Calculator()
    
    async def handle_client(self, websocket: WebSocketServerProtocol, path: str) -> None:
        """
        Handle WebSocket client connections and process calculation requests.
        
        Args:
            websocket: The WebSocket connection
            path: The connection path (unused)
        """
        client_address = f"{websocket.remote_address[0]}:{websocket.remote_address[1]}"
        logger.info(f"Client connected: {client_address}")
        
        try:
            async for message in websocket:
                try:
                    # Parse the incoming JSON message
                    data = json.loads(message)
                    logger.info(f"Received from {client_address}: {data}")
                    
                    # Validate required fields
                    if not all(key in data for key in ['operation', 'a', 'b']):
                        raise ValueError("Missing required fields: operation, a, b")
                    
                    operation = data['operation']
                    a = data['a']
                    b = data['b']
                    
                    # Check if operation is supported
                    if operation != 'add':
                        raise ValueError(f"Unsupported operation: {operation}")
                    
                    # Perform the calculation
                    result = self.calculator.add_numbers(a, b)
                    
                    # Send success response
                    response = {
                        'status': 'success',
                        'result': result,
                        'operation': operation,
                        'inputs': {'a': a, 'b': b}
                    }
                    
                    await websocket.send(json.dumps(response))
                    logger.info(f"Sent to {client_address}: {response}")
                    
                except json.JSONDecodeError:
                    # Handle invalid JSON
                    error_response = {
                        'status': 'error',
                        'error': 'Invalid JSON format'
                    }
                    await websocket.send(json.dumps(error_response))
                    logger.warning(f"Invalid JSON from {client_address}")
                    
                except (ValueError, TypeError) as e:
                    # Handle calculation errors
                    error_response = {
                        'status': 'error',
                        'error': str(e)
                    }
                    await websocket.send(json.dumps(error_response))
                    logger.warning(f"Calculation error from {client_address}: {e}")
                    
                except Exception as e:
                    # Handle unexpected errors
                    error_response = {
                        'status': 'error',
                        'error': f'Unexpected error: {str(e)}'
                    }
                    await websocket.send(json.dumps(error_response))
                    logger.error(f"Unexpected error from {client_address}: {e}")
        
        except websockets.exceptions.ConnectionClosed:
            logger.info(f"Client disconnected: {client_address}")
        except Exception as e:
            logger.error(f"Error handling client {client_address}: {e}")
    
    async def start(self) -> None:
        """
        Start the WebSocket server.
        """
        logger.info(f"Starting WebSocket server on {self.host}:{self.port}")
        
        # Create a wrapper function that matches the expected signature
        async def websocket_handler(websocket):
            await self.handle_client(websocket, "")
        
        server = await websockets.serve(websocket_handler, self.host, self.port)
        logger.info(f"Server is running on ws://{self.host}:{self.port}")
        
        # Keep the server running
        await server.wait_closed()
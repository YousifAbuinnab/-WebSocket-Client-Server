#!/usr/bin/env python3
"""
WebSocket Calculator Client Class

This module contains the CalculatorClient class for connecting to the calculator server.
"""

import json
import logging
import os
import websockets
from typing import Union, Dict, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class CalculatorClient:
    """
    WebSocket client for calculator operations.
    """
    
    def __init__(self, uri: str = None):
        """
        Initialize the calculator client.
        
        Args:
            uri: WebSocket server URI (defaults to ws://localhost:8765 or WEBSOCKET_URI env var)
        """
        if uri is None:
            uri = os.environ.get('WEBSOCKET_URI', 'ws://localhost:8765')
        self.uri = uri
        self.websocket = None
    
    async def connect(self) -> None:
        """
        Connect to the WebSocket server.
        
        Raises:
            ConnectionError: If unable to connect to server
        """
        try:
            self.websocket = await websockets.connect(self.uri)
            logger.info(f"Connected to server at {self.uri}")
        except Exception as e:
            raise ConnectionError(f"Failed to connect to server: {e}")
    
    async def disconnect(self) -> None:
        """
        Disconnect from the WebSocket server.
        """
        if self.websocket:
            await self.websocket.close()
            logger.info("Disconnected from server")
    
    async def send_calculation(
        self, 
        operation: str, 
        a: Union[int, float], 
        b: Union[int, float]
    ) -> Dict[str, Any]:
        """
        Send a calculation request to the server.
        
        Args:
            operation: The operation to perform ('add')
            a: First number
            b: Second number
            
        Returns:
            Server response as dictionary
            
        Raises:
            ConnectionError: If not connected to server
            ValueError: If server returns an error
        """
        if not self.websocket:
            raise ConnectionError("Not connected to server. Call connect() first.")
        
        # Prepare the request
        request = {
            'operation': operation,
            'a': a,
            'b': b
        }
        
        logger.info(f"Sending request: {request}")
        
        try:
            # Send request
            await self.websocket.send(json.dumps(request))
            
            # Receive response
            response_str = await self.websocket.recv()
            response = json.loads(response_str)
            
            logger.info(f"Received response: {response}")
            
            # Check for errors
            if response.get('status') == 'error':
                raise ValueError(f"Server error: {response.get('error')}")
            
            return response
            
        except websockets.exceptions.ConnectionClosed:
            raise ConnectionError("Connection to server was closed")
        except json.JSONDecodeError:
            raise ValueError("Received invalid JSON from server")
    
    async def call_add_numbers(
        self, 
        a: Union[int, float], 
        b: Union[int, float]
    ) -> Union[int, float]:
        """
        Add two numbers using the server.
        
        Args:
            a: First number to add
            b: Second number to add
            
        Returns:
            The sum of a and b
        """
        response = await self.send_calculation('add', a, b)
        return response['result']
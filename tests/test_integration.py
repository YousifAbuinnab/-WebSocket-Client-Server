"""
End-to-end integration tests for the WebSocket calculator.
"""

import asyncio
import json
import pytest
import websockets
from websockets.exceptions import ConnectionClosed
from src.server import start_server
from src.client import CalculatorClient


class TestWebSocketIntegration:
    """Integration tests for WebSocket client-server communication."""
    
    @pytest.fixture
    async def server(self):
        """Start a test server."""
        server = await websockets.serve(
            lambda ws, path: self.handle_test_client(ws, path),
            "localhost",
            8766  # Use different port for testing
        )
        yield server
        server.close()
        await server.wait_closed()
    
    async def handle_test_client(self, websocket, path):
        """Handle test client connections (simplified server logic)."""
        from src.server import handle_client
        await handle_client(websocket, path)
    
    @pytest.mark.asyncio
    async def test_client_server_connection(self):
        """Test basic client-server connection."""
        # Start test server
        server = await websockets.serve(
            self.handle_test_client,
            "localhost",
            8766
        )
        
        try:
            # Test client connection
            client = CalculatorClient("ws://localhost:8766")
            await client.connect()
            await client.disconnect()
        finally:
            server.close()
            await server.wait_closed()
    
    @pytest.mark.asyncio
    async def test_add_operation_end_to_end(self):
        """Test addition operation end-to-end."""
        # Start test server
        server = await websockets.serve(
            self.handle_test_client,
            "localhost",
            8766
        )
        
        try:
            client = CalculatorClient("ws://localhost:8766")
            await client.connect()
            
            # Test addition
            result = await client.call_add_numbers(5, 3)
            assert result == 8
            
            # Test with floats
            result = await client.call_add_numbers(2.5, 1.7)
            assert result == pytest.approx(4.2, rel=1e-9)
            
            await client.disconnect()
        finally:
            server.close()
            await server.wait_closed()
    
    @pytest.mark.asyncio
    async def test_error_handling_invalid_operation(self):
        """Test error handling for invalid operations."""
        server = await websockets.serve(
            self.handle_test_client,
            "localhost",
            8766
        )
        
        try:
            client = CalculatorClient("ws://localhost:8766")
            await client.connect()
            
            # Test invalid operation
            with pytest.raises(ValueError, match="Server error"):
                await client.send_calculation("multiply", 10, 2)
            
            await client.disconnect()
        finally:
            server.close()
            await server.wait_closed()
    
    @pytest.mark.asyncio
    async def test_error_handling_invalid_input_types(self):
        """Test error handling for invalid input types."""
        server = await websockets.serve(
            self.handle_test_client,
            "localhost",
            8766
        )
        
        try:
            client = CalculatorClient("ws://localhost:8766")
            await client.connect()
            
            # Test with string input (should be caught by server)
            with pytest.raises(ValueError, match="Server error"):
                await client.send_calculation("add", "not_a_number", 5)
            
            await client.disconnect()
        finally:
            server.close()
            await server.wait_closed()
    
    @pytest.mark.asyncio
    async def test_multiple_concurrent_clients(self):
        """Test multiple clients connecting simultaneously."""
        server = await websockets.serve(
            self.handle_test_client,
            "localhost",
            8766
        )
        
        try:
            # Create multiple clients
            clients = [CalculatorClient("ws://localhost:8766") for _ in range(3)]
            
            # Connect all clients
            await asyncio.gather(*[client.connect() for client in clients])
            
            # Perform operations simultaneously
            tasks = [
                clients[0].call_add_numbers(1, 2),
                clients[1].call_add_numbers(3, 4),
                clients[2].call_add_numbers(10, 5)
            ]
            
            results = await asyncio.gather(*tasks)
            
            assert results[0] == 3
            assert results[1] == 7
            assert results[2] == 15
            
            # Disconnect all clients
            await asyncio.gather(*[client.disconnect() for client in clients])
        
        finally:
            server.close()
            await server.wait_closed()
    
    @pytest.mark.asyncio
    async def test_connection_error_handling(self):
        """Test client behavior when server is unavailable."""
        client = CalculatorClient("ws://localhost:9999")  # Non-existent server
        
        with pytest.raises(ConnectionError, match="Failed to connect to server"):
            await client.connect()
    
    @pytest.mark.asyncio
    async def test_client_without_connection(self):
        """Test client operations without establishing connection."""
        client = CalculatorClient()
        
        with pytest.raises(ConnectionError, match="Not connected to server"):
            await client.call_add_numbers(1, 2)
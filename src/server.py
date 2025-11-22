#!/usr/bin/env python3
"""
WebSocket Server Entry Point

This module provides the main entry point for starting the WebSocket server.
"""

import asyncio
import logging
import os
from websocket_server import WebSocketServer

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def start_server(host: str = None, port: int = None) -> None:
    """
    Start the WebSocket server.
    
    Args:
        host: Server host address (defaults to localhost or SERVER_HOST env var)
        port: Server port number (defaults to 8765 or SERVER_PORT env var)
    """
    # Get host and port from environment variables if not provided
    if host is None:
        host = os.environ.get('SERVER_HOST', 'localhost')
    if port is None:
        port = int(os.environ.get('SERVER_PORT', '8765'))
    
    server = WebSocketServer(host, port)
    await server.start()


def main() -> None:
    """
    Main function to start the server.
    """
    try:
        asyncio.run(start_server())
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Server error: {e}")


if __name__ == "__main__":
    main()
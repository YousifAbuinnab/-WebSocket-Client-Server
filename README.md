# WebSocket Calculator

A Python package I created that implements a WebSocket-based calculator with a clean, modular architecture. I designed the server to perform addition operations while the client sends requests and receives results over WebSocket connections. I organized each class in its own file for better maintainability and code clarity.

🐳 **Fully Dockerized** - Run everything with a single `docker compose up` command!

## 🚀 Quick Start with Docker

The easiest way to run my project:

```bash
cd websocket_calculator
docker compose up
```

That's it! Docker will automatically:
- Build the containers
- Start the WebSocket server
- Run the client demonstration
- Show all test results

To stop:
```bash
docker compose down
```

## Architecture

I designed this project with a clean, modular architecture where each class has its own dedicated file:

- **`Calculator`** (calculator.py) - I implemented mathematical operations with type checking and logging
- **`WebSocketServer`** (websocket_server.py) - I created this to handle client connections and message processing
- **`CalculatorClient`** (calculator_client.py) - I built this WebSocket client for communicating with the server
- **Entry Points** (server.py, client.py) - Simple scripts I wrote that use the above classes

## ✨ Key Features

- 🐳 **Docker Support** - Run with `docker compose up`
- 📦 **Poetry Package Management** - Modern dependency management
- 🏗️ **Modular Architecture** - Each class in its own file
- 🧪 **Comprehensive Tests** - Unit and integration tests
- 📝 **Full Documentation** - Docstrings and type hints throughout
- 🔒 **Type Safety** - Complete type annotations
- 🚨 **Error Handling** - Robust error handling and logging
- 🌐 **WebSocket Communication** - Real-time bidirectional communication

## Requirements

- Python 3.10+ (or just Docker)
- WebSockets library (>=12.0)
- Docker & Docker Compose (for containerized deployment)

## Why Poetry?

I chose Poetry as the package manager because it provides:
- **Dependency Resolution**: Automatically resolves and locks dependencies
- **Virtual Environment Management**: Creates and manages virtual environments automatically
- **Build System**: Easy package building and publishing
- **Scripts**: Convenient command shortcuts for running the application
- **Dev Dependencies**: Separate development dependencies (like pytest) from production ones

## Docker Support

I've containerized this project with Docker for easy deployment and consistent environments:
- **Dockerfile**: Optimized multi-stage build with Poetry
- **Docker Compose**: Orchestrates server, client, and test services
- **Health Checks**: Ensures services start in the correct order
- **Environment Variables**: Configurable WebSocket URI for different environments

## Project Structure

```
websocket_calculator/
├── src/
│   ├── __init__.py
│   ├── calculator.py           # Calculator class with mathematical operations
│   ├── calculator_client.py    # CalculatorClient class for WebSocket client
│   ├── websocket_server.py     # WebSocketServer class for handling connections
│   ├── server.py              # Server entry point script
│   └── client.py              # Client demonstration script
├── tests/
│   ├── __init__.py
│   ├── test_server_functions.py    # Unit tests for server functions
│   └── test_integration.py         # End-to-end integration tests
├── Dockerfile             # Container configuration
├── docker-compose.yml     # Multi-service orchestration
├── .dockerignore         # Docker build context exclusions
├── pyproject.toml        # Poetry configuration
├── poetry.lock          # Dependency lock file
├── test_project.py       # Complete project test demonstration
└── README.md            # This file
```

## Installation

### Using Docker (Easiest)

1. **Make sure Docker and Docker Compose are installed**:
   - Install [Docker Desktop](https://www.docker.com/products/docker-desktop/)

2. **Run the entire project**:
   ```bash
   docker compose up
   ```

3. **Run with test demonstration**:
   ```bash
   docker compose --profile test up
   ```

4. **Run in background**:
   ```bash
   docker compose up -d
   ```

### Using Poetry (Recommended for Development)

1. **Install Poetry** (if not already installed):
   ```bash
   pip install poetry
   ```

2. **Install the project and dependencies**:
   ```bash
   poetry install
   ```

3. **Activate the virtual environment**:
   ```bash
   poetry shell
   ```

### Alternative: Using pip

1. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Server

**Using Poetry (Recommended)**:
```bash
poetry run python src/server.py
# or use the convenient script:
poetry run websocket-server
```

**Using Python directly**:
```bash
python src/server.py
```

My server will start on `ws://localhost:8765` by default.

You should see output like:
```
2024-11-21 10:30:15,123 - __main__ - INFO - Starting WebSocket server on localhost:8765
2024-11-21 10:30:15,125 - __main__ - INFO - Server is running on ws://localhost:8765
```

### Running with Docker

**Start the server only**:
```bash
docker compose up websocket-server
```

**Run client demonstration**:
```bash
docker compose up websocket-client
```

**Run complete test suite**:
```bash
docker compose --profile test up test-runner
```

**Stop all services**:
```bash
docker compose down
```

### Running the Client (Local Development)

**Using Poetry (Recommended)**:
```bash
poetry run python src/client.py
# or use the convenient script:
poetry run websocket-client
```

**Using Python directly**:
```bash
python src/client.py
```

## Example Output

### Server Output
```
2024-11-21 10:30:15,123 - __main__ - INFO - Starting WebSocket server on localhost:8765
2024-11-21 10:30:15,125 - __main__ - INFO - Server is running on ws://localhost:8765
2024-11-21 10:30:20,200 - __main__ - INFO - Client connected: 127.0.0.1:52341
2024-11-21 10:30:20,201 - __main__ - INFO - Received from 127.0.0.1:52341: {'operation': 'add', 'a': 5, 'b': 3}
2024-11-21 10:30:20,201 - __main__ - INFO - Calculated: 5 + 3 = 8
2024-11-21 10:30:20,202 - __main__ - INFO - Sent to 127.0.0.1:52341: {'status': 'success', 'result': 8, 'operation': 'add', 'inputs': {'a': 5, 'b': 3}}
```

### Client Output (Demonstration Mode)
```
============================================================
WebSocket Calculator Client - Demonstration
============================================================

Test 1: ADD operation
Input: a = 5, b = 3
Result: 5 + 3 = 8
Status: ✓ Success

Test 2: ADD operation
Input: a = 10.5, b = 2.3
Result: 10.5 + 2.3 = 12.8
Status: ✓ Success

Test 3: ADD operation
Input: a = -5, b = 10
Result: -5 + 10 = 5
Status: ✓ Success

Test 4: ADD operation
Input: a = 0, b = 15
Result: 0 + 15 = 15
Status: ✓ Success

Test 5: ADD operation
Input: a = 7.8, b = 1.2
Result: 7.8 + 1.2 = 9.0
Status: ✓ Success

============================================================
Demonstration completed!
============================================================
```

## API Reference

### Calculator Class (calculator.py)

#### `Calculator.add_numbers(a, b)`
- **Description**: Adds two numbers together with type checking and logging
- **Parameters**: 
  - `a` (int | float): First number
  - `b` (int | float): Second number
- **Returns**: Sum of a and b
- **Raises**: `TypeError` if inputs are not numbers

### WebSocketServer Class (websocket_server.py)

#### `WebSocketServer(host="localhost", port=8765)`
- **Description**: WebSocket server for handling calculator operations
- **Methods**:
  - `start()`: Start the server and handle client connections
  - `handle_client(websocket, path)`: Process individual client requests

### CalculatorClient Class (calculator_client.py)

#### `CalculatorClient(uri="ws://localhost:8765")`
- **Description**: WebSocket client for calculator operations
- **Methods**:
  - `connect()`: Connect to the WebSocket server
  - `disconnect()`: Disconnect from server
  - `call_add_numbers(a, b)`: Send addition request and get result
  - `send_calculation(operation, a, b)`: Generic calculation method

### WebSocket Message Format

#### Request Format
```json
{
    "operation": "add",
    "a": number,
    "b": number
}
```

#### Success Response Format
```json
{
    "status": "success",
    "result": number,
    "operation": "add",
    "inputs": {"a": number, "b": number}
}
```

#### Error Response Format
```json
{
    "status": "error",
    "error": "Error message describing what went wrong"
}
```

## Quick Test

To quickly verify my entire project works:

**Using Docker (Easiest)**:
```bash
docker compose up
```

**Using Poetry**:
```bash
poetry run python test_project.py
```

**Using Python directly**:
```bash
python test_project.py
```

This test script I created will start the server, run client tests, and show complete results.

## Running Tests

### Install Test Dependencies

With Poetry, dev dependencies are installed automatically:
```bash
poetry install  # Installs both main and dev dependencies
```

If using pip:
```bash
pip install pytest pytest-asyncio
```

### Run All Tests

**Using Poetry (Recommended)**:
```bash
poetry run pytest
```

**Using Python directly**:
```bash
pytest
```

### Run Specific Test Files

**Using Poetry**:
```bash
# Unit tests only
poetry run pytest tests/test_server_functions.py

# Integration tests only
poetry run pytest tests/test_integration.py
```

**Using Python directly**:
```bash
pytest tests/test_server_functions.py
pytest tests/test_integration.py
```

### Run Tests with Verbose Output

```bash
poetry run pytest -v
```


# Architecture Notes - Blender MCP

**Author's Learning Notes** - Understanding how the Blender MCP system works

## Overview

Blender MCP is a bridge between Blender (3D software) and AI coding assistants (like Cursor/Claude) using the Model Context Protocol (MCP). This document explains the architecture from a learner's perspective.

## System Components

### 1. Blender Addon (`addon.py`)

**What it does:**
- Runs inside Blender as a Python addon
- Creates a socket server on `localhost:9876`
- Listens for commands from the MCP server
- Executes Blender operations (create objects, modify scenes, etc.)

**Key Classes:**
- `BlenderMCPServer`: Manages the socket server
- Handles JSON-based command protocol
- Executes Python code in Blender's context

**How it works:**
1. User enables addon in Blender
2. Addon starts socket server on port 9876
3. Waits for connections from MCP server
4. Receives JSON commands like:
   ```json
   {
     "type": "create_object",
     "params": {"type": "CUBE", "location": [0, 0, 0]}
   }
   ```
5. Executes command in Blender
6. Returns result as JSON

### 2. MCP Server (`src/blender_mcp/server.py`)

**What it does:**
- Implements the Model Context Protocol
- Exposes Blender operations as MCP "tools"
- Connects to Blender addon via socket
- Provides tools that AI assistants can call

**Key Components:**

#### FastMCP Server
```python
mcp = FastMCP("BlenderMCP", lifespan=server_lifespan)
```
- Main MCP server instance
- Manages tool registration
- Handles MCP protocol communication

#### BlenderConnection Class
```python
class BlenderConnection:
    host: str = "localhost"
    port: int = 9876
```
- Manages socket connection to Blender
- Sends commands, receives responses
- Handles reconnection logic

#### MCP Tools
Each tool is decorated with `@mcp.tool()`:
- `get_scene_info()` - Query scene data
- `create_object()` - Create 3D objects
- `modify_object()` - Transform objects
- `delete_object()` - Remove objects
- `search_csm_models()` - Search CSM.ai for models
- `import_csm_model()` - Import models from CSM.ai
- `animate_object()` - Animate characters

**Tool Flow:**
1. AI assistant calls tool (e.g., `create_object`)
2. Tool validates inputs (security layer)
3. Tool gets Blender connection
4. Tool sends command to Blender addon
5. Tool receives response
6. Tool returns result to AI assistant

### 3. Security Module (`src/blender_mcp/security.py`)

**What it does:**
- Validates all user inputs
- Prevents injection attacks
- Enforces security policies

**Key Functions:**
- `sanitize_object_name()` - Prevents `../`, `;`, `|` in names
- `validate_location()` - Checks coordinate ranges
- `validate_scale()` - Prevents zero/negative scales
- `sanitize_file_path()` - Blocks path traversal
- `validate_object_type()` - Allowlist enforcement

**Why it matters:**
- AI assistants can generate malicious inputs
- Security layer catches dangerous patterns
- Protects Blender from code injection

## Data Flow

### Command Flow: AI → Blender

```
Cursor/Claude
    ↓ (calls MCP tool)
MCP Server (server.py)
    ↓ (validates input)
Security Module (security.py)
    ↓ (sends JSON command)
Blender Addon (addon.py)
    ↓ (executes in Blender)
Blender 3D Scene
```

### Response Flow: Blender → AI

```
Blender 3D Scene
    ↓ (returns result)
Blender Addon (addon.py)
    ↓ (sends JSON response)
MCP Server (server.py)
    ↓ (formats response)
Cursor/Claude
```

## Connection Management

### Global Connection Pattern

The server uses a global connection to Blender:
```python
_blender_connection = None

def get_blender_connection():
    global _blender_connection
    if _blender_connection is None:
        _blender_connection = BlenderConnection(...)
    return _blender_connection
```

**Why global?**
- MCP tools can't share context easily
- Need persistent connection across tool calls
- Reuses connection for efficiency

### Connection Lifecycle

1. **Startup**: Server tries to connect to Blender
2. **Tool Call**: Gets or creates connection
3. **Validation**: Checks if connection still valid
4. **Reconnection**: Creates new connection if dead
5. **Shutdown**: Closes connection cleanly

## MCP Protocol Integration

### Tool Registration

Tools are registered when the module loads:
```python
@mcp.tool()
def create_object(...):
    """Tool description for AI"""
    # Implementation
```

The `@mcp.tool()` decorator:
- Registers function as MCP tool
- Makes it available to AI assistants
- Includes docstring as tool description

### Resource Endpoints

Resources provide read-only data:
```python
@mcp.resource()
def scene_resource():
    """Current Blender scene state"""
    # Returns scene data
```

### Prompt Templates

Prompts guide AI behavior:
```python
@mcp.prompt()
def asset_creation_strategy():
    """How to create assets in Blender"""
    return "When creating 3D content..."
```

## CSM.ai Integration

### How It Works

1. **Search**: `search_csm_models()` queries CSM.ai API
2. **Results**: Returns list of matching 3D models
3. **Import**: `import_csm_model()` downloads and imports GLB
4. **Scene**: Model appears in Blender scene

### API Key Management

- Stored in Blender scene properties (not hardcoded)
- Retrieved via `get_correct_tier()` command
- Sent in API requests as `x-api-key` header

### Fallback Strategy

If Blender addon method fails:
1. Try direct API call with user's token
2. Handle errors gracefully
3. Return helpful error messages

## Security Architecture

### Defense in Depth

Multiple layers of security:

1. **Input Validation** (security.py)
   - Sanitize all user inputs
   - Validate ranges and types
   - Block dangerous patterns

2. **Allowlist Enforcement**
   - Object types must be in allowlist
   - File formats restricted
   - Commands validated

3. **Path Traversal Prevention**
   - Block `../` patterns
   - Validate file paths
   - Restrict to allowed directories

4. **DoS Prevention**
   - Limit search text length
   - Validate coordinate ranges
   - Prevent resource exhaustion

### Security Error Handling

```python
try:
    sanitized = sanitize_object_name(user_input)
except SecurityError as e:
    logger.error(f"Security error: {e}")
    return f"Security error: {e}"
```

Security errors are:
- Logged for audit
- Returned to user (not hidden)
- Prevent execution

## Design Decisions

### Why Socket Communication?

**Choice**: Socket server in Blender addon

**Alternatives considered:**
- File-based communication (too slow)
- HTTP server (more complex)
- Direct Python import (Blender's Python is isolated)

**Why sockets:**
- Fast bidirectional communication
- Real-time command/response
- Works across process boundaries

### Why Global Connection?

**Choice**: Global `_blender_connection` variable

**Alternatives:**
- Per-tool connections (inefficient)
- Connection pool (overkill)
- Dependency injection (complex for MCP)

**Why global:**
- Simple and effective
- MCP tools need shared state
- Connection reuse is efficient

### Why Security Module?

**Choice**: Separate `security.py` module

**Alternatives:**
- Inline validation (repetitive)
- Decorator-based (complex)
- External library (dependency)

**Why separate module:**
- Reusable across tools
- Easy to test
- Clear separation of concerns
- Policy compliance

## Key Learnings

### 1. MCP Protocol

MCP is a protocol for AI assistants to interact with tools:
- **Tools**: Functions AI can call
- **Resources**: Data AI can read
- **Prompts**: Guidance for AI behavior

### 2. Socket Communication

Sockets enable inter-process communication:
- Blender runs in separate process
- MCP server connects via socket
- JSON protocol for commands/responses

### 3. Security First

Always validate inputs:
- AI can generate malicious inputs
- Security layer catches dangerous patterns
- Defense in depth approach

### 4. Error Handling

Graceful error handling:
- Connection failures → reconnect
- Invalid inputs → clear error messages
- Security violations → logged and blocked

## Common Patterns

### Tool Pattern

```python
@mcp.tool()
def my_tool(ctx: Context, param: str) -> str:
    try:
        # 1. Validate input
        sanitized = sanitize_param(param)
        
        # 2. Get connection
        blender = get_blender_connection()
        
        # 3. Send command
        result = blender.send_command("my_command", {"param": sanitized})
        
        # 4. Return result
        return json.dumps(result, indent=2)
    except SecurityError as e:
        return f"Security error: {e}"
    except Exception as e:
        return f"Error: {e}"
```

### Connection Pattern

```python
def get_blender_connection():
    global _blender_connection
    
    # Check if exists and valid
    if _blender_connection:
        try:
            # Test connection
            _blender_connection.send_command("ping")
            return _blender_connection
        except:
            # Dead connection, recreate
            _blender_connection = None
    
    # Create new connection
    _blender_connection = BlenderConnection(...)
    _blender_connection.connect()
    return _blender_connection
```

## Questions to Explore

1. **How does MCP protocol work under the hood?**
   - Study MCP specification
   - Understand stdio transport
   - Learn about tool calling format

2. **How does Blender's Python API work?**
   - Explore `bpy` module
   - Understand object creation
   - Learn about scene manipulation

3. **How to extend with new tools?**
   - Add `@mcp.tool()` function
   - Implement security validation
   - Test with Blender

4. **How to optimize performance?**
   - Connection pooling
   - Command batching
   - Caching strategies

## References

- [MCP Specification](https://modelcontextprotocol.io)
- [Blender Python API](https://docs.blender.org/api/current/)
- [FastMCP Documentation](https://github.com/jlowin/fastmcp)
- [CSM.ai API](https://3d.csm.ai)

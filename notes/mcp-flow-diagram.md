# MCP Flow Diagram - Blender MCP

**Author's Learning Notes** - Understanding the data flow and communication patterns

## High-Level Flow

```
┌─────────────┐
│   Cursor    │
│  / Claude   │
└──────┬──────┘
       │
       │ 1. User types prompt
       │    "Create a cube in Blender"
       │
       ▼
┌─────────────────────────────────┐
│      MCP Server                 │
│  (blender_mcp/server.py)        │
│                                  │
│  • Receives tool call request   │
│  • Validates inputs             │
│  • Formats command              │
└──────┬──────────────────────────┘
       │
       │ 2. Calls create_object tool
       │
       ▼
┌─────────────────────────────────┐
│    Security Module              │
│  (blender_mcp/security.py)      │
│                                  │
│  • sanitize_object_name()       │
│  • validate_location()          │
│  • validate_object_type()       │
└──────┬──────────────────────────┘
       │
       │ 3. Validated parameters
       │
       ▼
┌─────────────────────────────────┐
│  BlenderConnection              │
│  (socket client)                │
│                                  │
│  • Connects to localhost:9876   │
│  • Sends JSON command           │
│  • Receives JSON response       │
└──────┬──────────────────────────┘
       │
       │ 4. Socket communication
       │    JSON: {"type": "create_object", ...}
       │
       ▼
┌─────────────────────────────────┐
│  Blender Addon                  │
│  (addon.py)                     │
│                                  │
│  • Socket server (port 9876)    │
│  • Receives commands            │
│  • Executes in Blender context  │
└──────┬──────────────────────────┘
       │
       │ 5. Executes Blender Python
       │    bpy.ops.mesh.primitive_cube_add()
       │
       ▼
┌─────────────────────────────────┐
│      Blender 3D Scene           │
│                                  │
│  • Cube appears in scene        │
│  • Object created               │
└─────────────────────────────────┘
```

## Detailed Tool Call Flow

### Step-by-Step: Creating an Object

```
1. USER PROMPT
   "Create a red cube at position [2, 0, 1]"
   
2. CURSOR/CLAUDE
   Analyzes prompt → Identifies need for create_object tool
   
3. MCP TOOL CALL
   create_object(
       type="CUBE",
       location=[2, 0, 1],
       name=None
   )
   
4. SECURITY VALIDATION
   ├─ validate_object_type("CUBE") → "CUBE" ✓
   ├─ validate_location([2, 0, 1]) → [2.0, 0.0, 1.0] ✓
   └─ sanitize_object_name(None) → None ✓
   
5. GET CONNECTION
   get_blender_connection()
   ├─ Check if _blender_connection exists
   ├─ Test connection (send ping)
   └─ Return connection (or create new)
   
6. SEND COMMAND
   blender.send_command("create_object", {
       "type": "CUBE",
       "location": [2.0, 0.0, 1.0]
   })
   
7. SOCKET TRANSMISSION
   JSON → TCP Socket → localhost:9876
   
8. BLENDER ADDON RECEIVES
   {
       "type": "create_object",
       "params": {
           "type": "CUBE",
           "location": [2.0, 0.0, 1.0]
       }
   }
   
9. BLENDER EXECUTION
   bpy.ops.mesh.primitive_cube_add(location=(2, 0, 1))
   obj = bpy.context.active_object
   obj.name = "Cube"  # or generated name
   
10. RESPONSE FORMATTING
    {
        "status": "success",
        "result": {
            "name": "Cube",
            "type": "MESH",
            "location": [2.0, 0.0, 1.0]
        }
    }
    
11. SOCKET RESPONSE
    JSON ← TCP Socket ← localhost:9876
    
12. MCP SERVER RECEIVES
    Parse JSON response
    Extract result data
    
13. RETURN TO AI
    "Created CUBE object: Cube"
    
14. AI RESPONSE TO USER
    "I've created a red cube at position [2, 0, 1] in Blender."
```

## Connection Lifecycle

### Startup Sequence

```
┌─────────────────┐
│  MCP Server     │
│  Starts         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  server_lifespan│
│  (startup)      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Try to connect │
│  to Blender     │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌──────┐  ┌──────────┐
│Success│  │  Failure │
└───┬──┘  └────┬─────┘
    │          │
    │          ▼
    │     ┌──────────────┐
    │     │ Log warning  │
    │     │ Continue     │
    │     │ (will retry) │
    │     └──────────────┘
    │
    ▼
┌─────────────────┐
│  Server Ready   │
│  (yield {})     │
└─────────────────┘
```

### Tool Call with Connection

```
Tool Called
    │
    ▼
get_blender_connection()
    │
    ├─ _blender_connection exists?
    │  │
    │  ├─ YES → Test connection
    │  │         │
    │  │         ├─ Valid → Return connection
    │  │         │
    │  │         └─ Invalid → Close, set to None
    │  │
    │  └─ NO → Create new connection
    │            │
    │            ├─ Success → Return connection
    │            │
    │            └─ Failure → Raise exception
    │
    ▼
Use connection
    │
    ▼
Send command
    │
    ▼
Receive response
    │
    ▼
Return result
```

### Shutdown Sequence

```
┌─────────────────┐
│  MCP Server     │
│  Shutting down  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  server_lifespan│
│  (cleanup)      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Disconnect from│
│  Blender        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Server Stopped │
└─────────────────┘
```

## CSM.ai Integration Flow

### Search and Import Flow

```
USER: "Search for a chair and import it"
    │
    ▼
┌─────────────────────────────────┐
│  search_csm_models()            │
│  • Sanitize search text         │
│  • Get API key from Blender     │
└────────┬────────────────────────┘
         │
         ├─ Method 1: Blender Addon
         │  └─ blender.send_command("search_csm_models")
         │
         └─ Method 2: Direct API (fallback)
            └─ requests.get("https://api.csm.ai/search")
                │
                ▼
         ┌──────────────┐
         │  CSM.ai API │
         │  Returns    │
         │  model list │
         └──────┬──────┘
                │
                ▼
         Return JSON with models
                │
                ▼
USER: "Import model ID 123"
    │
    ▼
┌─────────────────────────────────┐
│  import_csm_model()            │
│  • Validate model_id            │
│  • Validate mesh_url_glb        │
└────────┬────────────────────────┘
         │
         ├─ Method 1: Blender Addon
         │  └─ blender.send_command("import_csm_model")
         │      │
         │      ▼
         │  Blender downloads GLB
         │  Imports into scene
         │
         └─ Method 2: Direct API (fallback)
            └─ Download GLB
               Import via Blender Python
                │
                ▼
         Model appears in scene
```

### Animation Flow

```
USER: "Animate character with walking.fbx"
    │
    ▼
┌─────────────────────────────────┐
│  animate_object()               │
│  • Validate object_name         │
│  • Validate animation_fbx_path  │
│  • Check object exists          │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│  Duplicate object               │
│  (create backup)                │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│  Generate Blender Python code   │
│  (embedded in tool)             │
│                                  │
│  • Export mesh to GLB           │
│  • Read animation FBX           │
│  • Encode both to base64         │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│  Execute code in Blender        │
│  (via execute_code command)     │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│  Blender Python Execution       │
│                                  │
│  1. Export mesh → GLB           │
│  2. Read animation FBX          │
│  3. POST to CSM animation API   │
│  4. Receive animated FBX        │
│  5. Import animated FBX         │
│  6. Organize in collection      │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│  Return result                  │
│  • Status: success              │
│  • Collection name              │
│  • Object names                 │
└─────────────────────────────────┘
```

## Error Handling Flow

### Security Error Flow

```
Invalid Input
    │
    ▼
Security Validation
    │
    ├─ Valid → Continue
    │
    └─ Invalid → SecurityError raised
                  │
                  ▼
         ┌─────────────────┐
         │  Catch Error    │
         │  Log to logger  │
         └────────┬─────────┘
                  │
                  ▼
         ┌─────────────────┐
         │  Return Error   │
         │  to AI          │
         │  "Security      │
         │   error: ..."    │
         └─────────────────┘
                  │
                  ▼
         AI informs user
```

### Connection Error Flow

```
Tool Call
    │
    ▼
get_blender_connection()
    │
    ├─ Connection exists?
    │  │
    │  ├─ YES → Test connection
    │  │         │
    │  │         ├─ Works → Use it
    │  │         │
    │  │         └─ Fails → Close, recreate
    │  │
    │  └─ NO → Create new
    │            │
    │            ├─ Success → Use it
    │            │
    │            └─ Fails → Exception
    │                          │
    │                          ▼
    │                  ┌──────────────┐
    │                  │  Return      │
    │                  │  Error:      │
    │                  │  "Could not  │
    │                  │   connect"   │
    │                  └──────────────┘
    │
    ▼
Send Command
    │
    ├─ Success → Return result
    │
    └─ Failure → Exception
                  │
                  ▼
         ┌──────────────┐
         │  Log error   │
         │  Return      │
         │  error msg   │
         └──────────────┘
```

## State Management

### Global State

```
┌─────────────────────────────────┐
│  Module Level (server.py)       │
│                                  │
│  _blender_connection = None     │
│  _csm_enabled = False           │
└─────────────────────────────────┘
         │
         │ Shared across all tools
         │
         ▼
┌─────────────────────────────────┐
│  Tool Calls                     │
│                                  │
│  • get_scene_info()             │
│  • create_object()              │
│  • modify_object()              │
│  • ...                          │
│                                  │
│  All use same connection        │
└─────────────────────────────────┘
```

### Connection State Machine

```
[None]
  │
  │ get_blender_connection() called
  │
  ▼
[Creating]
  │
  │ connect() succeeds
  │
  ▼
[Connected]
  │
  │ Tool uses connection
  │
  ├─ Success → [Connected] (stays)
  │
  └─ Failure → [None] (recreate next time)
```

## Message Formats

### Command Format (MCP → Blender)

```json
{
  "type": "create_object",
  "params": {
    "type": "CUBE",
    "location": [1.0, 2.0, 3.0],
    "rotation": [0.0, 0.0, 0.0],
    "scale": [1.0, 1.0, 1.0],
    "name": "MyCube"
  }
}
```

### Response Format (Blender → MCP)

```json
{
  "status": "success",
  "result": {
    "name": "MyCube",
    "type": "MESH",
    "location": [1.0, 2.0, 3.0],
    "world_bounding_box": {
      "min": [-0.5, -0.5, -0.5],
      "max": [0.5, 0.5, 0.5]
    }
  }
}
```

### Error Format

```json
{
  "status": "error",
  "message": "Object 'NonExistent' not found"
}
```

## Key Insights

### 1. Bidirectional Communication

- MCP server → Blender: Commands
- Blender → MCP server: Results
- Both use JSON over socket

### 2. Asynchronous by Design

- Socket I/O can block
- Connection can fail
- Need error handling at every step

### 3. Stateful Connection

- Connection persists across tool calls
- Reused for efficiency
- Recreated on failure

### 4. Security Layer

- Every input validated
- Dangerous patterns blocked
- Errors logged and returned

## Questions to Explore

1. **How does MCP stdio transport work?**
   - Study MCP protocol spec
   - Understand message framing
   - Learn about tool calling format

2. **How to handle concurrent tool calls?**
   - Current: Sequential (one at a time)
   - Future: Threading? Async?
   - Considerations: Blender thread safety

3. **How to optimize connection reuse?**
   - Connection pooling?
   - Keep-alive mechanism?
   - Timeout handling?

4. **How to add new communication patterns?**
   - Streaming responses?
   - Progress updates?
   - Event notifications?

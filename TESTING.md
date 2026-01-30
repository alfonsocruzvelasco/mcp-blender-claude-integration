# Testing Guide

This guide explains how to test the Blender MCP server yourself.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Quick Tests (No Blender Required)](#quick-tests-no-blender-required)
- [Full Integration Test (With Blender)](#full-integration-test-with-blender)
- [Manual Testing with Cursor](#manual-testing-with-cursor)
- [Troubleshooting](#troubleshooting)

---

## Prerequisites

1. **Python 3.10+** installed
2. **Blender** installed (for full integration tests)
3. **MCP package** installed (for server tests)

### Install Dependencies

```bash
cd blender-mcp

# Install the package in development mode
pip install -e .

# Or install just MCP if you only want to test imports
pip install "mcp[cli]>=1.3.0"
```

---

## Quick Tests (No Blender Required)

These tests verify that the code works without needing Blender running.

### 1. Run the Automated Test Suite

```bash
cd blender-mcp
PYTHONPATH=src python3 test_functionality.py
```

**Expected Output:**
```
✓ PASS: Imports
✓ PASS: Security Functions
✓ PASS: Server Structure
✓ PASS: Tool Registration
✓ PASS: Code Compilation

Total: 5/5 tests passed

🎉 ALL TESTS PASSED! The Blender MCP server is functional.
```

### 2. Run the Security Demonstration

```bash
PYTHONPATH=src python3 demo_security.py
```

This shows all security validations working:
- Object name sanitization
- Location/rotation/scale validation
- Search text sanitization
- Object type validation
- File path sanitization

### 3. Test Individual Components

**Test Security Module:**
```bash
PYTHONPATH=src python3 -c "
from blender_mcp.security import sanitize_object_name, validate_location
print('✓ Security module works')
print(f'  sanitize_object_name(\"test\"): {sanitize_object_name(\"test\")}')
print(f'  validate_location([1,2,3]): {validate_location([1,2,3])}')
"
```

**Test Server Import:**
```bash
PYTHONPATH=src python3 -c "
from blender_mcp.server import mcp, main
print(f'✓ Server imported: {mcp.name}')
print(f'✓ Has run method: {hasattr(mcp, \"run\")}')
print(f'✓ Main callable: {callable(main)}')
"
```

**Test Code Compilation:**
```bash
python3 -m py_compile src/blender_mcp/*.py && echo "✓ All files compile"
```

---

## Full Integration Test (With Blender)

### Step 1: Start Blender and Enable Addon

1. **Launch Blender**
   ```bash
   blender
   ```

2. **Install the Addon:**
   - Go to `Edit → Preferences → Add-ons`
   - Click `Install...`
   - Navigate to the `addon.py` file in this repository
   - Select and install
   - Enable the "Blender MCP" addon

3. **Configure the Addon:**
   - In Blender, open the sidebar (press `N` in 3D viewport)
   - Find the "BlenderMCP" panel
   - Click "Start MCP Server" button
   - (Optional) Enter your CSM.ai API key if you want to test CSM integration
   - Verify the server status shows "Running"

### Step 2: Test with Python Client

The repository includes a test client that connects to Blender:

```bash
cd blender-mcp

# Make sure Blender is running with the addon enabled
python3 chat_client.py
```

**Expected Output:**
```
Connected to Blender MCP server

=== AVAILABLE BLENDER MCP TOOLS ===
Total tools: [number]

[Query Tools]
  - get_scene_info: Get detailed information about the current Blender scene
  - get_object_info: Get detailed information about a specific object
  ...

Getting Blender scene info...
Scene name: [scene name]
Objects in scene: [count]

Creating a cube...
Result: Created CUBE object: MCP_Cube

Getting cube info...
Cube name: MCP_Cube
Cube type: MESH
...
```

### Step 3: Test Individual MCP Tools

You can test tools programmatically:

```python
# test_tools.py
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test_tools():
    server_params = StdioServerParameters(
        command="python",
        args=["-m", "blender_mcp.server"],
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # Test get_scene_info
            result = await session.call_tool("get_scene_info", arguments={})
            print("Scene info:", result.content)
            
            # Test create_object
            result = await session.call_tool(
                "create_object",
                arguments={
                    "type": "SPHERE",
                    "name": "test_sphere",
                    "location": [2, 0, 0]
                }
            )
            print("Create result:", result.content)
            
            # Test get_object_info
            result = await session.call_tool(
                "get_object_info",
                arguments={"object_name": "test_sphere"}
            )
            print("Object info:", result.content)

asyncio.run(test_tools())
```

Run it:
```bash
PYTHONPATH=src python3 test_tools.py
```

---

## Manual Testing with Cursor

### Step 1: Configure Cursor MCP

1. **Open Cursor Settings:**
   - `Cursor → Settings → Cursor Settings → MCP`

2. **Add Blender MCP Server:**
   - Click "Add a new server"
   - Add this configuration:

```json
{
    "mcpServers": {
        "blender": {
            "command": "python",
            "args": [
                "-m", "blender_mcp.server"
            ],
            "cwd": "/path/to/blender-mcp"
        }
    }
}
```

**Note:** Make sure you're in the blender-mcp directory when using Cursor, or adjust the `cwd` path.

### Step 2: Verify MCP Connection

1. **Check MCP Status:**
   - In Cursor, open the MCP panel
   - Verify "blender" server shows as connected
   - You should see available tools listed

2. **Test Basic Query:**
   - Open a chat in Cursor
   - Ask: "What tools are available from the Blender MCP server?"
   - Or: "Get the current Blender scene information"

### Step 3: Test Creating Objects

Try this prompt in Cursor:

```
Create a simple test scene in Blender:
1. Clear the scene first
2. Create a cube at position [0, 0, 0]
3. Create a sphere at position [3, 0, 0]
4. Create a cylinder at position [-3, 0, 0]
5. Get information about all objects in the scene
```

### Step 4: Test CSM Integration (If API Key Set)

```
Search CSM.ai for a "chair" model and import it into the Blender scene.
Then get information about the imported object.
```

### Step 5: Test Security Validation

Try to trigger security errors (they should be caught):

```
Try to create an object with a dangerous name like "../test" or "test; rm -rf"
```

The security validation should reject these and return an error message.

---

## Testing Checklist

### Basic Functionality
- [ ] All Python modules import without errors
- [ ] Security validation functions work
- [ ] MCP server can be imported
- [ ] Code compiles without syntax errors

### Blender Integration
- [ ] Blender addon installs and enables
- [ ] MCP server starts in Blender
- [ ] Python client can connect to Blender
- [ ] Can query scene information
- [ ] Can create objects
- [ ] Can modify objects
- [ ] Can delete objects
- [ ] Can get object information

### Security Features
- [ ] Dangerous object names are rejected
- [ ] Invalid coordinates are rejected
- [ ] Invalid scales (zero/negative) are rejected
- [ ] Path traversal attempts are blocked
- [ ] Long search text is limited

### CSM Integration (Optional)
- [ ] Can check CSM status
- [ ] Can search for models
- [ ] Can import models
- [ ] Models appear in Blender scene

### Cursor Integration
- [ ] Cursor can connect to MCP server
- [ ] Tools are available in Cursor
- [ ] Can execute commands from Cursor
- [ ] Results appear in Blender

---

## Troubleshooting

### "Module not found" errors

**Problem:** `ModuleNotFoundError: No module named 'blender_mcp'`

**Solution:**
```bash
# Set PYTHONPATH
export PYTHONPATH=$(pwd)/src:$PYTHONPATH

# Or install in development mode
pip install -e .
```

### Blender addon not starting server

**Problem:** Server status shows "Not Running"

**Solution:**
1. Check Blender console for errors (Window → Toggle System Console)
2. Verify Python version matches (Blender uses its own Python)
3. Check that port 9876 is not already in use
4. Try restarting Blender

### Cursor can't connect to MCP server

**Problem:** MCP server shows as disconnected in Cursor

**Solution:**
1. Verify the `cwd` path in MCP config is correct
2. Check that Python command is correct (`python` vs `python3`)
3. Verify you're in the correct directory
4. Check Cursor's MCP logs for errors

### Security validation too strict

**Problem:** Valid inputs are being rejected

**Solution:**
- Check the error message - it should explain what was wrong
- Review `src/blender_mcp/security.py` for validation rules
- Common issues:
  - Object names with spaces (allowed, but check formatting)
  - File paths outside allowed directory (if `allowed_base` is set)
  - Coordinates outside reasonable range

### Objects not appearing in Blender

**Problem:** Commands succeed but nothing appears

**Solution:**
1. Check Blender console for errors
2. Verify you're looking at the correct viewport
3. Check if objects are hidden (`visible=False`)
4. Try `get_scene_info` to see if objects exist
5. Check object locations - they might be outside view

---

## Advanced Testing

### Test Animation Workflow

1. Import a character from CSM.ai
2. Download an FBX animation from Mixamo
3. Use `animate_object` tool with the character and FBX path
4. Wait 30-60 seconds
5. Check Blender for animated character in new collection

### Test Complex Scenes

Follow the examples in `EXAMPLES.md`:
- Medium complexity: Interior design scene
- Advanced: Multi-object scene with CSM integration

### Test Error Handling

Try various error conditions:
- Invalid object names
- Non-existent objects
- Invalid coordinates
- Missing CSM API key (for CSM features)
- Invalid file paths

All should return clear error messages without crashing.

---

## Quick Test Script

Save this as `quick_test.sh`:

```bash
#!/bin/bash
cd blender-mcp

echo "=== Testing Blender MCP ==="
echo ""

echo "1. Code Compilation..."
python3 -m py_compile src/blender_mcp/*.py && echo "✓ Pass" || echo "✗ Fail"

echo ""
echo "2. Security Module..."
PYTHONPATH=src python3 -c "from blender_mcp.security import sanitize_object_name; print('✓ Pass')" || echo "✗ Fail"

echo ""
echo "3. Server Import..."
PYTHONPATH=src python3 -c "from blender_mcp.server import mcp; print('✓ Pass')" || echo "✗ Fail"

echo ""
echo "4. Full Test Suite..."
PYTHONPATH=src python3 test_functionality.py

echo ""
echo "=== Testing Complete ==="
```

Make it executable and run:
```bash
chmod +x quick_test.sh
./quick_test.sh
```

---

## Next Steps

After testing:
1. Review `EXAMPLES.md` for modeling workflows
2. Check `SECURITY.md` for security practices
3. Read `COMPLIANCE.md` for policy compliance
4. See `FUNCTIONALITY_PROOF.md` for detailed test results

Happy testing! 🎉


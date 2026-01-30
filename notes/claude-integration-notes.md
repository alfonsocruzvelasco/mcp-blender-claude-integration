# Claude Integration Notes - Blender MCP

**Author's Learning Notes** - How to effectively use Blender MCP with Claude/Cursor

## Overview

This document captures learnings about using Blender MCP with Claude (via Cursor) for 3D modeling workflows. It covers practical patterns, common issues, and best practices.

## Setup and Configuration

### Cursor MCP Configuration

**Location:** `Cursor → Settings → Cursor Settings → MCP`

**Configuration:**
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

**Key Points:**
- `cwd` must point to the repository root
- Use `python` or `python3` depending on your system
- MCP server runs as subprocess of Cursor

### Verification

**Check MCP Connection:**
1. Open Cursor
2. Check MCP panel (should show "blender" server)
3. Verify tools are listed
4. Test with: "What Blender tools are available?"

## Effective Prompt Patterns

### Pattern 1: Explicit Step-by-Step

**Good:**
```
Create a scene in Blender:
1. Clear the scene first
2. Create a floor plane (20x20 units)
3. Search CSM.ai for "modern chair"
4. Import the first result
5. Position it on the floor
6. Get scene info to verify
```

**Why it works:**
- Clear sequence
- Explicit actions
- Verification step included

### Pattern 2: Natural Language with Context

**Good:**
```
I want to create a living room scene. Start by clearing the scene, 
then create a floor. Search CSM.ai for furniture like a sofa and 
coffee table. Import them and position them appropriately. Make sure 
to check the world_bounding_box to ensure nothing is clipping.
```

**Why it works:**
- Natural language
- Includes important details (bounding box check)
- Clear intent

### Pattern 3: Iterative Refinement

**Good:**
```
First, create a simple test scene with a cube and sphere. 
Then show me the scene info. After that, I'll tell you what to add next.
```

**Why it works:**
- Breaks complex tasks into steps
- Includes verification
- Allows for iteration

### Anti-Patterns (What NOT to Do)

**Bad:**
```
Create a complex architectural visualization with multiple rooms, 
furniture, lighting, materials, and animations all at once.
```

**Why it fails:**
- Too complex for one prompt
- No verification steps
- Hard to debug if something goes wrong

**Better:**
```
Let's build an architectural scene step by step. First, create the 
basic structure (floor, walls, ceiling). Then we'll add furniture 
in the next step.
```

## Tool Usage Patterns

### Query First, Then Act

**Pattern:**
```
1. Get scene info to see current state
2. Create/modify objects
3. Get object info to verify
4. Adjust if needed
```

**Example:**
```
First, get the current scene information. Then create a cube. 
After that, get information about the cube to verify its properties.
```

### Use CSM.ai Strategically

**When to use CSM.ai:**
- Complex models (furniture, characters, props)
- When you need variety (different styles)
- When you want high-quality assets

**When NOT to use:**
- Simple primitives (cubes, spheres) - use Blender directly
- When you need precise control over creation
- When offline or API unavailable

**Pattern:**
```
For the table, create it directly in Blender using create_object. 
For the chair, search CSM.ai and import a model.
```

### Verify After Operations

**Always verify:**
- Object creation → `get_object_info()`
- Scene changes → `get_scene_info()`
- CSM imports → Check `world_bounding_box`

**Pattern:**
```
Create a sphere, then get its information to verify the location 
and scale are correct.
```

## Common Workflows

### Workflow 1: Simple Scene Creation

```
1. Clear scene (if needed)
2. Create base (floor/ground)
3. Create main objects
4. Add details
5. Verify scene
```

**Example Prompt:**
```
Create a simple scene:
1. Clear the scene
2. Create a floor plane (15x15)
3. Create a cube on the floor
4. Create a sphere next to the cube
5. Get scene info to show me what was created
```

### Workflow 2: CSM.ai Integration

```
1. Check CSM status
2. Search for models
3. Review results
4. Import selected model
5. Verify import
6. Adjust position/scale
```

**Example Prompt:**
```
First check if CSM.ai is enabled. Then search for "modern sofa". 
Show me the results, and I'll tell you which one to import.
```

### Workflow 3: Material Application

```
1. Create/modify object
2. Apply material with set_material
3. Verify object info
4. Adjust if needed
```

**Example Prompt:**
```
Create a cube and apply a red material to it. Then get the cube's 
info to verify the material was applied.
```

### Workflow 4: Animation Setup

```
1. Import/create character
2. Verify it's a MESH
3. Note the object name
4. Prepare animation FBX (user downloads from Mixamo)
5. Call animate_object
6. Wait for processing
7. Verify result
```

**Example Prompt:**
```
Import a character from CSM.ai. Check its object info to verify 
it's a mesh. Then I'll provide an FBX file path for animation.
```

## Debugging Patterns

### When Things Go Wrong

**1. Check Scene State**
```
Get the current scene information to see what objects exist.
```

**2. Verify Object Exists**
```
Get information about the object named "MyCube" to see if it exists.
```

**3. Check CSM Status**
```
Check if CSM.ai integration is enabled and working.
```

**4. Verify Connections**
```
Try creating a simple test object to verify Blender connection.
```

### Common Issues and Solutions

**Issue: Objects not appearing**
- **Check:** Scene info to see if objects exist
- **Check:** Object locations (might be outside view)
- **Check:** Object visibility settings

**Issue: CSM search fails**
- **Check:** CSM status (is it enabled?)
- **Check:** API key is set
- **Try:** Different search terms

**Issue: Animation not working**
- **Check:** Object is MESH type (not armature, etc.)
- **Check:** FBX file path is correct
- **Wait:** Animation takes 30-60 seconds

**Issue: Security errors**
- **Check:** Object names don't contain `../`, `;`, etc.
- **Check:** Coordinates are reasonable values
- **Check:** Scales are positive numbers

## Advanced Techniques

### Using Prompts Effectively

**The `asset_creation_strategy` prompt guides Claude:**
- When to use CSM.ai vs Blender primitives
- How to check scene state
- Animation workflow preferences

**You can reference it:**
```
Follow the asset creation strategy. Search CSM.ai for a chair first, 
and only create primitives if no suitable model is found.
```

### Iterative Scene Building

**Pattern: Build incrementally**
```
Step 1: Create basic structure
Step 2: Verify structure
Step 3: Add furniture
Step 4: Verify furniture placement
Step 5: Add details
Step 6: Final verification
```

**Benefits:**
- Easier to debug
- Can adjust at each step
- Clear progress

### Combining Tools

**Example: Complex scene**
```
1. get_scene_info() - see current state
2. create_object() - add floor
3. search_csm_models() - find furniture
4. import_csm_model() - add furniture
5. modify_object() - position furniture
6. get_object_info() - verify placement
7. set_material() - apply materials
8. get_scene_info() - final check
```

## Best Practices

### 1. Always Verify

**After every significant operation:**
- Get scene info
- Get object info
- Check bounding boxes

### 2. Use Meaningful Names

**When creating objects:**
```
Create a cube and name it "table_base" instead of leaving it as "Cube.001"
```

### 3. Check Scale Relationships

**Before positioning:**
```
Get the world_bounding_box for both objects to ensure they're 
appropriately sized relative to each other.
```

### 4. Handle Errors Gracefully

**When errors occur:**
- Read the error message
- Check what went wrong
- Try a simpler approach
- Verify prerequisites

### 5. Break Down Complex Tasks

**Instead of:**
```
Create a complete architectural visualization with 10 rooms, 
furniture, lighting, and materials.
```

**Do:**
```
Let's build this step by step. First, create the basic room structure. 
Then we'll add furniture in the next step.
```

## Learning from Examples

### Study the Examples

**See `EXAMPLES.md` for:**
- Medium complexity workflows
- Advanced scene creation
- Animation workflows
- Best practices

### Adapt Patterns

**Take patterns from examples:**
- Scene setup sequences
- Material application
- Lighting setup
- Organization strategies

### Experiment

**Try variations:**
- Different object types
- Various CSM.ai searches
- Material combinations
- Scene compositions

## Tips and Tricks

### 1. Use Scene Info for Debugging

```
When something doesn't work, first get scene info to see the 
current state of everything.
```

### 2. Name Objects Descriptively

```
Always specify meaningful names when creating objects. This makes 
it easier to reference them later.
```

### 3. Check Bounding Boxes

```
After importing from CSM.ai, always check the world_bounding_box 
to understand the object's size and position.
```

### 4. Verify Before Modifying

```
Before modifying an object, get its info first to see current 
properties.
```

### 5. Use Collections for Organization

```
When creating complex scenes, think about how to organize objects 
into logical groups (collections).
```

## Common Mistakes to Avoid

### 1. Assuming Objects Exist

**Wrong:**
```
Modify the object named "MyCube"
```

**Right:**
```
First get scene info to see what objects exist. Then modify the 
object if it exists.
```

### 2. Not Checking Scale

**Wrong:**
```
Import a chair and place it next to the table.
```

**Right:**
```
Import a chair, check its world_bounding_box, then position it 
appropriately relative to the table.
```

### 3. Skipping Verification

**Wrong:**
```
Create a cube, sphere, and cylinder. Done.
```

**Right:**
```
Create a cube, sphere, and cylinder. Then get scene info to verify 
all three objects were created correctly.
```

### 4. Too Complex in One Step

**Wrong:**
```
Create a complete scene with 20 objects, all materials, lighting, 
and camera setup.
```

**Right:**
```
Let's build this scene incrementally. First, create the basic 
structure. Then we'll add details step by step.
```

## Questions to Explore

1. **How does Claude decide which tool to use?**
   - Study tool descriptions
   - Understand prompt context
   - Learn about tool selection

2. **How to guide Claude's tool usage?**
   - Use explicit instructions
   - Reference the asset_creation_strategy prompt
   - Provide context about goals

3. **How to handle Claude's mistakes?**
   - Verify after each step
   - Provide corrections
   - Break down into smaller steps

4. **How to optimize prompts for better results?**
   - Be specific
   - Include verification steps
   - Use step-by-step format

## Practical Examples

### Example 1: Learning Basic Operations

**Prompt:**
```
Let's learn the basics. First, get the current scene info. Then 
create a simple cube. After that, get the cube's information to 
see all its properties.
```

**What you learn:**
- How to query scene
- How to create objects
- How to get object details
- Property structure

### Example 2: Understanding CSM Integration

**Prompt:**
```
Check if CSM.ai is enabled. If it is, search for "chair" and show 
me what models are available. Explain what information each model 
provides.
```

**What you learn:**
- CSM status checking
- Search functionality
- Model data structure
- Integration workflow

### Example 3: Material Workflow

**Prompt:**
```
Create a sphere and apply a blue material to it. Then get the 
sphere's info to see how the material is represented in the data.
```

**What you learn:**
- Material application
- Color specification
- Material data structure

## Resources

- **Examples:** See `EXAMPLES.md` for detailed workflows
- **Testing:** See `TESTING.md` for testing procedures
- **Architecture:** See `architecture-notes.md` for system design
- **Flow:** See `mcp-flow-diagram.md` for data flow

## Key Takeaways

1. **Start Simple:** Begin with basic operations, build complexity
2. **Verify Often:** Check scene/object state frequently
3. **Use CSM Strategically:** For complex models, not simple primitives
4. **Break Down Tasks:** Complex scenes need multiple steps
5. **Learn from Errors:** Security errors teach input validation
6. **Iterate:** Build scenes incrementally, adjust as needed

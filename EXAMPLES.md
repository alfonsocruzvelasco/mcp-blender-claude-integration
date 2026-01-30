# Blender MCP Modeling Examples

This document provides examples of increasing complexity for using Blender MCP tools to create 3D models.

## Table of Contents

- [Basic Examples](#basic-examples)
- [Medium Complexity Examples](#medium-complexity-examples)
- [Difficult/Advanced Examples](#difficultadvanced-examples)

---

## Basic Examples

### Example 1: Simple Scene Setup

Create a basic scene with a table and chair.

```prompt
First, make sure to clear the scene. Then create a simple table just using blender, do no search for that. Once the table has been crafted, search for a chair on CSM AI, add it to the scene and place it next to the table. Then spell out the word "CSM x MCP" above the CSM asset, color it in #A157EE and make it very shiny metallic and rotate it 90deg so that it makes for a nice display facing the user. Also ensure that the table has nice textures.
```

---

## Medium Complexity Examples

### Example 2: Interior Design Scene

Create a complete room interior with furniture, lighting, and materials.

```prompt
Create a modern living room scene:

1. Clear the scene first
2. Create a floor plane (20x20 units) with a wood texture material
3. Create walls using planes:
   - Back wall: 20 units wide, 10 units tall
   - Left wall: 20 units wide, 10 units tall, rotated 90 degrees
   - Right wall: 20 units wide, 10 units tall, rotated -90 degrees
4. Search CSM.ai for a "modern sofa" and import it, position it facing the camera
5. Search CSM.ai for a "coffee table" and place it in front of the sofa
6. Search CSM.ai for a "floor lamp" and position it next to the sofa
7. Create a camera positioned to view the scene nicely
8. Add a light source (area light) above the scene
9. Apply materials:
   - Floor: dark wood with slight roughness
   - Walls: light beige color
   - Sofa: use the imported material or apply a fabric texture
10. Ensure all objects are properly positioned and not clipping through each other
```

### Example 3: Product Visualization

Create a product display with multiple objects and staging.

```prompt
Create a product visualization scene for a tech product:

1. Clear the scene
2. Create a curved platform (use a torus with major_radius=5, minor_radius=0.5) as the base
3. Search CSM.ai for "smartphone" or "electronic device" and import it
4. Position the device on the platform, slightly tilted for visual interest
5. Create 3-4 spotlight lights positioned around the product to create dramatic lighting
6. Create a subtle background plane behind the product (positioned 10 units back)
7. Apply materials:
   - Platform: glossy black material (metallic, high specular)
   - Product: keep original material or enhance with slight metallic reflection
   - Background: gradient material (dark at bottom, lighter at top)
8. Create a camera with a slight angle looking at the product
9. Ensure the product is the focal point with proper lighting
10. Add subtle rim lighting to separate the product from the background
```

### Example 4: Architectural Visualization

Create a simple architectural scene with structure and details.

```prompt
Create a minimalist architectural scene:

1. Clear the scene
2. Create the foundation/base:
   - Main floor: large plane (30x30 units) with concrete material
3. Create structural elements:
   - 4 columns (cylinders, radius=0.5, height=8) positioned at corners of a 10x10 square
   - Roof plane (15x15) positioned above the columns
4. Create walls:
   - Front wall with opening (create wall, then delete a section for doorway)
   - Two side walls (partial, not full height)
5. Search CSM.ai for "modern chair" and import 2-3 chairs, arrange them inside
6. Search CSM.ai for "table" and place it in the center
7. Add lighting:
   - Main light: large area light above (daylight simulation)
   - Fill light: smaller light from side
8. Create a camera positioned outside looking into the structure
9. Apply materials:
   - Concrete: rough, gray material
   - Columns: smooth white material
   - Roof: slightly darker material
10. Ensure proper scale relationships between all elements
```

### Example 5: Character Scene with Animation Setup

Create a character scene ready for animation.

```prompt
Create a character scene with animation preparation:

1. Clear the scene
2. Create a ground plane (20x20) with grass-like material
3. Search CSM.ai for "humanoid character" or "person model" and import it
4. Position the character in the center of the scene
5. Check the character's world_bounding_box to understand its scale
6. Create a simple environment:
   - Background elements: 2-3 simple objects (cubes/spheres) positioned around
   - Sky dome: large sphere (radius=50) with sky material, inverted normals
7. Add lighting:
   - Key light: positioned at 45-degree angle (main character light)
   - Fill light: opposite side, softer
   - Rim light: behind character for separation
8. Create a camera positioned to frame the character nicely
9. Apply materials:
   - Ground: textured material with slight bump
   - Character: keep original materials
   - Environment objects: varied materials for interest
10. Name all objects meaningfully (character_main, ground_plane, etc.)
11. Organize objects into collections (Characters, Environment, Lights, Camera)
12. Ensure character is ready for animation (check if it has armature/rig)
```

---

## Difficult/Advanced Examples

### Example 6: Complex Multi-Object Scene with CSM Integration

Create a detailed scene combining multiple CSM models with custom Blender objects.

```prompt
Create a detailed workshop/studio scene:

1. Clear the scene completely
2. Create the room structure:
   - Floor: large plane (25x25) with worn wood material
   - Walls: 4 planes forming a room (back, left, right walls, leave front open for camera)
   - Ceiling: plane above with industrial material
3. Import multiple CSM.ai models:
   - Search for "workbench" and import, position against back wall
   - Search for "tool cabinet" and import, position next to workbench
   - Search for "stool" or "chair" and import, position at workbench
   - Search for "lamp" and import, position on workbench
   - Search for "shelf" and import, position on side wall
4. Create custom Blender objects to fill the scene:
   - Create small detail objects (cylinders as pipes, boxes as storage)
   - Create hanging lights (torus shapes) from ceiling
   - Create window openings in walls (delete sections of wall planes)
5. Apply comprehensive materials:
   - Floor: aged wood with scratches and wear
   - Walls: industrial concrete with texture variation
   - Workbench: stained wood material
   - Tools: metallic materials with varying roughness
   - Lighting: warm, slightly orange tint
6. Set up advanced lighting:
   - Main light: large area light simulating window light
   - Task lights: spotlights on workbench
   - Ambient fill: subtle light from all directions
   - Rim lights: positioned to highlight object edges
7. Create camera setup:
   - Main camera: positioned to show the full scene
   - Ensure proper depth of field (focus on workbench area)
8. Organize everything:
   - Create collections: Structure, Furniture, Tools, Lighting, Details
   - Name all objects descriptively
   - Check world_bounding_box for all major objects to ensure proper spacing
9. Final adjustments:
   - Verify no objects are clipping through each other
   - Adjust scale relationships (tools should be appropriately sized)
   - Fine-tune material properties for realism
   - Position camera for best composition
```

### Example 7: Procedural Scene Generation

Create a scene with procedural placement and variation.

```prompt
Create a procedural city street scene:

1. Clear the scene
2. Create the street base:
   - Main road: long plane (50x10) with asphalt material
   - Sidewalks: two planes on either side (50x3) with concrete material
   - Road markings: create white lines using thin boxes
3. Create building structures procedurally:
   - Building 1: Large box (10x10x20) on left side, add windows (small boxes inset)
   - Building 2: Medium box (8x8x15) next to building 1, different style
   - Building 3: Tall box (6x6x25) on right side
   - Add variation: different heights, widths, and positions
4. Search CSM.ai for street furniture:
   - Import "street lamp" and duplicate 3-4 times along the street
   - Import "bench" and place on sidewalk
   - Import "car" or "vehicle" and position on road
5. Create environmental details:
   - Trees: use torus for trunk, sphere for foliage (or search CSM for "tree")
   - Create small boxes as trash cans
   - Create cylinders as fire hydrants
6. Apply materials with variation:
   - Buildings: different brick/concrete materials per building
   - Windows: glass material with slight reflection
   - Street: worn asphalt with oil stains (darker patches)
   - Sidewalk: aged concrete with cracks
7. Set up cinematic lighting:
   - Main light: simulate sun (directional light at angle)
   - Sky light: large area light for ambient
   - Street lights: point lights at each lamp post
   - Car headlights: spotlights if car is present
8. Create camera movement setup:
   - Main camera: positioned for street-level view
   - Ensure proper framing showing depth
   - Consider adding a second camera for different angle
9. Organize and optimize:
   - Group objects into collections (Buildings, Street, Furniture, Vehicles, Environment)
   - Use meaningful names (building_left_01, street_lamp_02, etc.)
   - Check all world_bounding_box values to ensure proper city scale
10. Final polish:
    - Adjust material roughness and specular values for realism
    - Fine-tune lighting intensity and color temperature
    - Verify scale consistency (cars should fit on road, people-sized objects appropriate)
    - Add atmospheric effects consideration (fog, depth)
```

### Example 8: Character Animation Workflow

Complete character setup and animation using CSM animation API.

```prompt
Create an animated character scene:

1. Clear the scene
2. Set up the environment:
   - Ground plane (15x15) with appropriate material (grass, floor, etc.)
   - Simple background elements for context
3. Search CSM.ai for a humanoid character:
   - Import "character" or "person" model
   - Check object info to verify it's a MESH type
   - Position character in center of scene
   - Note the character's name for animation
4. Prepare for animation:
   - Verify character has proper topology (should be a single mesh)
   - Check world_bounding_box to understand scale
   - Ensure character is in T-pose or A-pose (if needed, adjust rotation)
5. Set up lighting for character:
   - Key light: positioned to highlight character
   - Fill light: softer, opposite side
   - Rim light: behind character for edge definition
6. Create camera:
   - Position to frame character nicely
   - Consider multiple angles if needed
7. ANIMATION SETUP:
   - User must download FBX animation from Mixamo (https://www.mixamo.com)
   - Download with "Without Skin" option
   - Save to local filesystem (e.g., /path/to/walking.fbx)
8. Animate the character:
   - Use animate_object tool with:
     * object_name: [character name from step 3]
     * animation_fbx_path: [path to Mixamo FBX file]
     * temp_format: "glb" (recommended)
     * handle_original: "hide" (hides original, keeps animated version)
   - Wait 30-60 seconds for processing
   - Animated character will appear in new collection
9. Post-animation setup:
   - Check the animated character's collection
   - Verify armature and mesh are present
   - Adjust camera to follow animation if needed
   - Fine-tune lighting on animated character
10. Create additional scene elements:
    - Add environment objects that complement the animation
    - Ensure nothing interferes with character movement
    - Apply final materials and lighting adjustments
```

### Example 9: Product Configurator Scene

Create a scene where products can be swapped and configured.

```prompt
Create a product configurator scene with multiple product options:

1. Clear the scene
2. Create the display environment:
   - Base platform: elegant curved surface (torus with large major_radius, small minor_radius)
   - Background: gradient plane or curved surface
   - Lighting rig: 3-point lighting setup (key, fill, rim)
3. Import primary product from CSM.ai:
   - Search for your product category (e.g., "watch", "headphones", "camera")
   - Import the first product
   - Position on platform center
   - Note the product name
4. Import alternative products:
   - Search for variations (different colors, styles, models)
   - Import 2-3 alternative products
   - Position them OFF the platform initially (to the side)
   - Name them clearly (product_variant_01, product_variant_02, etc.)
5. Create material variations:
   - For each product, create material variants:
     * Original material
     * Color variant 1 (e.g., red, blue, gold)
     * Material variant (e.g., matte, glossy, metallic)
   - Apply materials using set_material tool
6. Set up camera system:
   - Main camera: product showcase angle
   - Alternative camera: different angle for variety
   - Ensure both cameras frame products nicely
7. Create UI elements (using Blender text/objects):
   - Create text objects for product names
   - Create indicator objects (small spheres/boxes) for selection
   - Position these elements around the scene
8. Organize for easy swapping:
   - Create collections: Active_Product, Alternatives, UI_Elements, Environment
   - Use consistent naming: product_base, product_alt_01, product_alt_02
   - Hide alternative products initially (set visible=False)
9. Lighting refinement:
   - Adjust lights to highlight product details
   - Create separate lighting setups for each product variant
   - Use area lights for soft, product-photography style lighting
10. Final configuration:
    - Verify all products are properly scaled relative to each other
    - Check world_bounding_box for all products
    - Ensure materials are applied correctly
    - Test visibility toggling (hide/show different variants)
    - Position camera for best product presentation
```

### Example 10: Architectural Walkthrough Preparation

Create a detailed architectural scene optimized for walkthrough animation.

```prompt
Create a detailed interior architectural scene for walkthrough:

1. Clear the scene
2. Create the architectural shell:
   - Floor: large plane (30x30) with polished material
   - Walls: create room perimeter (4 walls, leave openings for doorways)
   - Ceiling: plane above with appropriate material
   - Windows: create openings in walls, add window frames (boxes)
3. Import architectural elements from CSM.ai:
   - Search for "door" and import, position in doorway openings
   - Search for "window" and import, position in window openings
   - Search for "architectural column" if needed
4. Create room divisions:
   - Use planes or boxes to create interior walls/partitions
   - Create openings between rooms for walkthrough path
   - Add doorways with proper proportions
5. Import furniture systematically:
   - Living area: Search CSM for "sofa", "coffee table", "tv stand"
   - Dining area: Search for "dining table", "chairs" (import 4-6)
   - Kitchen: Search for "kitchen cabinet", "counter", "appliances"
   - Bedroom: Search for "bed", "nightstand", "dresser"
   - Position all furniture appropriately, check world_bounding_box
6. Create detailed lighting setup:
   - Natural light: large area light simulating windows (daylight color)
   - Interior lights: spotlights/point lights for each room
   - Accent lights: small lights for artwork, features
   - Ambient fill: subtle overall illumination
7. Apply comprehensive materials:
   - Floor: polished wood or tile with reflection
   - Walls: paint material with slight texture
   - Ceiling: matte white
   - Furniture: appropriate materials (wood, fabric, metal)
   - Windows: glass with slight reflection and transparency
8. Create camera path setup:
   - Main camera: starting position (entrance view)
   - Create waypoint objects (empty objects) to mark camera path
   - Position cameras at key viewpoints:
     * Entrance view
     * Living room view
     * Kitchen view
     * Bedroom view
   - Ensure smooth transitions between views
9. Add environmental details:
   - Create small objects: books, plants, decorations
   - Use CSM.ai to search for "plant", "book", "decoration"
   - Position details throughout the scene
   - Apply appropriate materials
10. Organize for walkthrough:
    - Create collections: Structure, Furniture_Living, Furniture_Kitchen, 
      Furniture_Bedroom, Lighting, Details, Cameras
    - Name all objects with room prefix (living_sofa_01, kitchen_cabinet_01)
    - Check all world_bounding_box values for proper spacing
11. Optimization and polish:
    - Verify no objects clip through walls or each other
    - Ensure proper scale (doors should be human-sized, furniture appropriate)
    - Fine-tune lighting for each room's atmosphere
    - Adjust materials for realism (roughness, specular, color)
    - Position cameras for smooth walkthrough experience
    - Create camera markers/empty objects for animation path
```

---

## Tips for Complex Scenes

### Organization Best Practices

1. **Naming Convention**: Use descriptive, hierarchical names
   - `room_living_sofa_01`
   - `light_key_main`
   - `camera_entrance_view`

2. **Collections**: Group related objects
   - Structure (walls, floors, ceilings)
   - Furniture by room
   - Lighting
   - Details/Props
   - Cameras

3. **Scale Verification**: Always check `world_bounding_box` for imported objects to ensure proper sizing

### Material Application

- Use `set_material` tool for consistent material application
- Consider material variations for visual interest
- Test materials under different lighting conditions

### Lighting Strategy

- Start with main light (key light)
- Add fill light for balance
- Use rim lights for separation
- Add accent lights for specific features

### CSM.ai Integration

- Search with descriptive terms for best results
- Review search results before importing
- Check object info after import to verify scale and properties
- Use CSM models for complex objects, Blender primitives for simple shapes

### Animation Workflow

- Always verify object is MESH type before animating
- Download Mixamo FBX files with "Without Skin" option
- Animation processing takes 30-60 seconds
- Animated objects appear in new collections
- Original object can be hidden, kept, or deleted

---

## Troubleshooting

### Objects Clipping Through Each Other
- Check `world_bounding_box` for all objects
- Adjust positions using `modify_object` with precise coordinates
- Verify scale is appropriate

### CSM Models Too Large/Small
- Check `get_object_info` to see actual dimensions
- Use `modify_object` to adjust scale
- Consider searching for differently sized models

### Animation Not Working
- Verify object is MESH type (not armature, camera, etc.)
- Ensure FBX file path is correct and file exists
- Check that CSM API key is set in Blender addon
- Wait for full processing (30-60 seconds)

### Lighting Issues
- Adjust light intensity and position
- Use multiple lights for complex scenes
- Consider light color temperature (warm vs cool)

---

## Next Steps

After creating your scene:

1. Review all objects using `get_scene_info`
2. Verify materials are applied correctly
3. Test camera angles
4. Fine-tune lighting
5. Prepare for rendering or animation

For animation workflows, see Example 8 for detailed character animation setup.


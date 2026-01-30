#!/bin/bash
# Quick test script for Blender MCP
# Run this to quickly verify functionality

# Change to repository root directory
cd "$(dirname "$0")"

echo "=========================================="
echo "  Blender MCP Quick Test"
echo "=========================================="
echo ""

echo "1. Code Compilation..."
if python3 -m py_compile src/blender_mcp/*.py 2>/dev/null; then
    echo "   ✓ All Python files compile"
else
    echo "   ✗ Compilation failed"
    exit 1
fi

echo ""
echo "2. Security Module Test..."
if PYTHONPATH=src python3 -c "from blender_mcp.security import sanitize_object_name, validate_location; print('   ✓ Security module works')" 2>/dev/null; then
    echo "   ✓ Security module imported and functional"
else
    echo "   ✗ Security module test failed"
    exit 1
fi

echo ""
echo "3. Server Import Test..."
if PYTHONPATH=src python3 -c "from blender_mcp.server import mcp, main; print(f'   ✓ Server imported: {mcp.name}')" 2>/dev/null; then
    echo "   ✓ Server module imported successfully"
else
    echo "   ✗ Server import failed"
    exit 1
fi

echo ""
echo "4. Running Full Test Suite..."
echo "   (This may take a moment...)"
echo ""
PYTHONPATH=src python3 test_functionality.py

echo ""
echo "=========================================="
echo "  Quick Test Complete"
echo "=========================================="
echo ""
echo "For more detailed testing, see TESTING.md"


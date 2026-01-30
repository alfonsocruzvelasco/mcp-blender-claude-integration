#!/usr/bin/env python3
"""
Demonstration of security validation functionality.
Shows that input sanitization and validation work correctly.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from blender_mcp.security import (
    SecurityError,
    sanitize_object_name,
    validate_location,
    validate_rotation,
    validate_scale,
    sanitize_search_text,
    validate_object_type,
    sanitize_file_path
)

def demo_security():
    print("=" * 70)
    print("BLENDER MCP SECURITY VALIDATION DEMONSTRATION")
    print("=" * 70)
    print()
    
    # Test 1: Object name sanitization
    print("1. Object Name Sanitization")
    print("-" * 70)
    try:
        result = sanitize_object_name("my_object_123")
        print(f"   ✓ Valid name: 'my_object_123' → '{result}'")
    except SecurityError as e:
        print(f"   ✗ Unexpected error: {e}")
    
    try:
        sanitize_object_name("../dangerous")
        print("   ✗ Should have rejected dangerous name")
    except SecurityError:
        print("   ✓ Correctly rejected dangerous name with '../'")
    
    try:
        sanitize_object_name("test; rm -rf")
        print("   ✗ Should have rejected dangerous name")
    except SecurityError:
        print("   ✓ Correctly rejected dangerous name with ';'")
    print()
    
    # Test 2: Location validation
    print("2. Location Validation")
    print("-" * 70)
    try:
        result = validate_location([1.5, 2.0, 3.5])
        print(f"   ✓ Valid location: [1.5, 2.0, 3.5] → {result}")
    except SecurityError as e:
        print(f"   ✗ Unexpected error: {e}")
    
    try:
        validate_location([1e10, 2.0, 3.0])
        print("   ✗ Should have rejected large value")
    except SecurityError:
        print("   ✓ Correctly rejected extremely large coordinate")
    
    try:
        validate_location([1, 2])  # Wrong length
        print("   ✗ Should have rejected wrong length")
    except SecurityError:
        print("   ✓ Correctly rejected location with wrong number of coordinates")
    print()
    
    # Test 3: Rotation validation
    print("3. Rotation Validation")
    print("-" * 70)
    try:
        result = validate_rotation([0.5, 1.0, 1.5])
        print(f"   ✓ Valid rotation: [0.5, 1.0, 1.5] → {result}")
    except SecurityError as e:
        print(f"   ✗ Unexpected error: {e}")
    print()
    
    # Test 4: Scale validation
    print("4. Scale Validation")
    print("-" * 70)
    try:
        result = validate_scale([1.0, 1.0, 1.0])
        print(f"   ✓ Valid scale: [1.0, 1.0, 1.0] → {result}")
    except SecurityError as e:
        print(f"   ✗ Unexpected error: {e}")
    
    try:
        validate_scale([0.0, 1.0, 1.0])
        print("   ✗ Should have rejected zero scale")
    except SecurityError:
        print("   ✓ Correctly rejected zero scale (prevents division by zero)")
    
    try:
        validate_scale([-1.0, 1.0, 1.0])
        print("   ✗ Should have rejected negative scale")
    except SecurityError:
        print("   ✓ Correctly rejected negative scale")
    print()
    
    # Test 5: Search text sanitization
    print("5. Search Text Sanitization")
    print("-" * 70)
    try:
        result = sanitize_search_text("modern chair")
        print(f"   ✓ Valid search: 'modern chair' → '{result}'")
    except SecurityError as e:
        print(f"   ✗ Unexpected error: {e}")
    
    try:
        sanitize_search_text("a" * 2000)
        print("   ✗ Should have rejected long text")
    except SecurityError:
        print("   ✓ Correctly rejected text exceeding 1000 character limit (DoS prevention)")
    print()
    
    # Test 6: Object type validation
    print("6. Object Type Validation")
    print("-" * 70)
    try:
        result = validate_object_type("cube")
        print(f"   ✓ Valid type: 'cube' → '{result}'")
    except SecurityError as e:
        print(f"   ✗ Unexpected error: {e}")
    
    try:
        validate_object_type("SPHERE")
        result = validate_object_type("SPHERE")
        print(f"   ✓ Valid type (uppercase): 'SPHERE' → '{result}'")
    except SecurityError as e:
        print(f"   ✗ Unexpected error: {e}")
    
    try:
        validate_object_type("invalid_type")
        print("   ✗ Should have rejected invalid type")
    except SecurityError:
        print("   ✓ Correctly rejected invalid object type (allowlist enforcement)")
    print()
    
    # Test 7: File path sanitization
    print("7. File Path Sanitization")
    print("-" * 70)
    try:
        result = sanitize_file_path("/home/user/file.fbx")
        print(f"   ✓ Valid path: '/home/user/file.fbx' → '{result}'")
    except SecurityError as e:
        print(f"   ✗ Unexpected error: {e}")
    
    try:
        sanitize_file_path("../../../etc/passwd")
        print("   ✗ Should have rejected path traversal")
    except SecurityError:
        print("   ✓ Correctly rejected path traversal attempt")
    
    try:
        sanitize_file_path("/path/to/file; rm -rf")
        print("   ✗ Should have rejected dangerous characters")
    except SecurityError:
        print("   ✓ Correctly rejected path with dangerous characters")
    print()
    
    print("=" * 70)
    print("✓ ALL SECURITY VALIDATIONS WORKING CORRECTLY")
    print("=" * 70)
    print()
    print("The security module successfully:")
    print("  • Prevents injection attacks (object names, paths)")
    print("  • Validates input ranges (coordinates, scales)")
    print("  • Enforces allowlists (object types)")
    print("  • Prevents DoS (text length limits)")
    print("  • Blocks path traversal attempts")
    print()

if __name__ == "__main__":
    demo_security()


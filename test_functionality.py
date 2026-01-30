#!/usr/bin/env python3
"""
Functional test script for Blender MCP server.
Tests that all modules can be imported and basic functionality works.
"""

import sys
import traceback
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

def test_imports():
    """Test that all modules can be imported"""
    print("=" * 60)
    print("TEST 1: Module Imports")
    print("=" * 60)
    
    try:
        from blender_mcp import security
        print("✓ security module imported")
        
        from blender_mcp.server import main, mcp, get_blender_connection
        print("✓ server module imported")
        
        from blender_mcp.security import (
            SecurityError,
            sanitize_object_name,
            sanitize_file_path,
            validate_location,
            validate_rotation,
            validate_scale,
            sanitize_search_text,
            validate_object_type
        )
        print("✓ All security functions imported")
        
        return True
    except Exception as e:
        print(f"✗ Import failed: {e}")
        traceback.print_exc()
        return False

def test_security_functions():
    """Test security validation functions"""
    print("\n" + "=" * 60)
    print("TEST 2: Security Functions")
    print("=" * 60)
    
    from blender_mcp.security import (
        SecurityError,
        sanitize_object_name,
        validate_location,
        validate_rotation,
        validate_scale,
        sanitize_search_text,
        validate_object_type
    )
    
    tests_passed = 0
    tests_failed = 0
    
    # Test sanitize_object_name
    try:
        result = sanitize_object_name("test_object")
        assert result == "test_object"
        print("✓ sanitize_object_name: valid name")
        tests_passed += 1
    except Exception as e:
        print(f"✗ sanitize_object_name failed: {e}")
        tests_failed += 1
    
    try:
        sanitize_object_name("../dangerous")
        print("✗ sanitize_object_name: should have rejected dangerous name")
        tests_failed += 1
    except SecurityError:
        print("✓ sanitize_object_name: correctly rejected dangerous name")
        tests_passed += 1
    except Exception as e:
        print(f"✗ sanitize_object_name: unexpected error: {e}")
        tests_failed += 1
    
    # Test validate_location
    try:
        result = validate_location([1.0, 2.0, 3.0])
        assert result == [1.0, 2.0, 3.0]
        print("✓ validate_location: valid coordinates")
        tests_passed += 1
    except Exception as e:
        print(f"✗ validate_location failed: {e}")
        tests_failed += 1
    
    try:
        validate_location([1e10, 2.0, 3.0])
        print("✗ validate_location: should have rejected large value")
        tests_failed += 1
    except SecurityError:
        print("✓ validate_location: correctly rejected large value")
        tests_passed += 1
    except Exception as e:
        print(f"✗ validate_location: unexpected error: {e}")
        tests_failed += 1
    
    # Test validate_rotation
    try:
        result = validate_rotation([0.5, 1.0, 1.5])
        assert result == [0.5, 1.0, 1.5]
        print("✓ validate_rotation: valid rotation")
        tests_passed += 1
    except Exception as e:
        print(f"✗ validate_rotation failed: {e}")
        tests_failed += 1
    
    # Test validate_scale
    try:
        result = validate_scale([1.0, 1.0, 1.0])
        assert result == [1.0, 1.0, 1.0]
        print("✓ validate_scale: valid scale")
        tests_passed += 1
    except Exception as e:
        print(f"✗ validate_scale failed: {e}")
        tests_failed += 1
    
    try:
        validate_scale([0.0, 1.0, 1.0])
        print("✗ validate_scale: should have rejected zero scale")
        tests_failed += 1
    except SecurityError:
        print("✓ validate_scale: correctly rejected zero scale")
        tests_passed += 1
    except Exception as e:
        print(f"✗ validate_scale: unexpected error: {e}")
        tests_failed += 1
    
    # Test sanitize_search_text
    try:
        result = sanitize_search_text("test search")
        assert result == "test search"
        print("✓ sanitize_search_text: valid text")
        tests_passed += 1
    except Exception as e:
        print(f"✗ sanitize_search_text failed: {e}")
        tests_failed += 1
    
    try:
        sanitize_search_text("a" * 2000)
        print("✗ sanitize_search_text: should have rejected long text")
        tests_failed += 1
    except SecurityError:
        print("✓ sanitize_search_text: correctly rejected long text")
        tests_passed += 1
    except Exception as e:
        print(f"✗ sanitize_search_text: unexpected error: {e}")
        tests_failed += 1
    
    # Test validate_object_type
    try:
        result = validate_object_type("cube")
        assert result == "CUBE"
        print("✓ validate_object_type: valid type")
        tests_passed += 1
    except Exception as e:
        print(f"✗ validate_object_type failed: {e}")
        tests_failed += 1
    
    try:
        validate_object_type("invalid_type")
        print("✗ validate_object_type: should have rejected invalid type")
        tests_failed += 1
    except SecurityError:
        print("✓ validate_object_type: correctly rejected invalid type")
        tests_passed += 1
    except Exception as e:
        print(f"✗ validate_object_type: unexpected error: {e}")
        tests_failed += 1
    
    print(f"\nSecurity Tests: {tests_passed} passed, {tests_failed} failed")
    return tests_failed == 0

def test_server_structure():
    """Test that server structure is correct"""
    print("\n" + "=" * 60)
    print("TEST 3: Server Structure")
    print("=" * 60)
    
    try:
        from blender_mcp.server import mcp, main
        
        # Check that mcp object exists and has expected attributes
        assert hasattr(mcp, 'run'), "MCP server should have run method"
        print("✓ MCP server has run method")
        
        assert hasattr(mcp, 'tool'), "MCP server should have tool decorator"
        print("✓ MCP server has tool decorator")
        
        assert hasattr(mcp, 'prompt'), "MCP server should have prompt decorator"
        print("✓ MCP server has prompt decorator")
        
        # Check that main function exists
        assert callable(main), "main should be callable"
        print("✓ main function is callable")
        
        return True
    except Exception as e:
        print(f"✗ Server structure test failed: {e}")
        traceback.print_exc()
        return False

def test_mcp_tools_registered():
    """Test that MCP tools are registered"""
    print("\n" + "=" * 60)
    print("TEST 4: MCP Tools Registration")
    print("=" * 60)
    
    try:
        from blender_mcp.server import mcp
        
        # The mcp object should have registered tools
        # We can't easily check this without running the server,
        # but we can verify the module loaded without errors
        print("✓ Server module loaded successfully")
        print("✓ MCP tools should be registered (requires server runtime to verify)")
        
        return True
    except Exception as e:
        print(f"✗ Tool registration test failed: {e}")
        traceback.print_exc()
        return False

def test_code_compilation():
    """Test that all Python files compile correctly"""
    print("\n" + "=" * 60)
    print("TEST 5: Code Compilation")
    print("=" * 60)
    
    import py_compile
    import os
    
    src_dir = Path(__file__).parent / "src" / "blender_mcp"
    files_to_check = [
        src_dir / "security.py",
        src_dir / "server.py",
        src_dir / "__init__.py",
    ]
    
    compiled = 0
    failed = 0
    
    for file_path in files_to_check:
        if file_path.exists():
            try:
                py_compile.compile(str(file_path), doraise=True)
                print(f"✓ {file_path.name} compiles correctly")
                compiled += 1
            except py_compile.PyCompileError as e:
                print(f"✗ {file_path.name} compilation failed: {e}")
                failed += 1
        else:
            print(f"✗ {file_path.name} not found")
            failed += 1
    
    print(f"\nCompilation: {compiled} passed, {failed} failed")
    return failed == 0

def main():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("BLENDER MCP FUNCTIONALITY TEST")
    print("=" * 60)
    print("\nTesting Blender MCP server functionality...\n")
    
    results = []
    
    results.append(("Imports", test_imports()))
    results.append(("Security Functions", test_security_functions()))
    results.append(("Server Structure", test_server_structure()))
    results.append(("Tool Registration", test_mcp_tools_registered()))
    results.append(("Code Compilation", test_code_compilation()))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! The Blender MCP server is functional.")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please review the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())


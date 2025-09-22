#!/usr/bin/env python3
"""
Debug script to replicate the exact MCP server issue
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_mcp_server_exact_flow():
    """Test the exact flow that the MCP server uses"""
    print("🐛 Debugging MCP Server JSON Issue")
    print("=" * 50)
    
    try:
        # Import exactly like the MCP server does
        from mcp_server_sqlite.server import EnhancedSqliteDatabase
        
        print("✅ Imported EnhancedSqliteDatabase successfully")
        
        # Create database instance exactly like MCP server
        db = EnhancedSqliteDatabase('debug_test.db')
        print("✅ Created database instance successfully")
        
        # Test the exact call chain that MCP uses
        print("\n🧪 Testing validate_json tool call chain...")
        
        # Simulate the exact arguments that MCP passes
        arguments = {"json_str": '{"test": "value"}'}
        
        print(f"Arguments: {arguments}")
        
        # Step 1: Check if arguments exist (like MCP server does)
        if not arguments or "json_str" not in arguments:
            raise ValueError("Missing json_str argument")
        print("✅ Arguments validation passed")
        
        # Step 2: Call diagnostics.validate_json (exact MCP server call)
        print("Calling db.diagnostics.validate_json...")
        result = db.diagnostics.validate_json(arguments["json_str"])
        print(f"✅ diagnostics.validate_json result: {result}")
        
        # Step 3: JSON serialize result (like MCP server does)
        import json
        json_result = json.dumps(result, indent=2)
        print(f"✅ JSON serialization successful: {len(json_result)} characters")
        
        print("\n🎉 SUCCESS: No errors found in direct testing!")
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_problematic_json():
    """Test with the problematic JSON that was causing issues"""
    print("\n🧪 Testing with problematic JSON...")
    
    try:
        from mcp_server_sqlite.server import EnhancedSqliteDatabase
        db = EnhancedSqliteDatabase('debug_test.db')
        
        # Test the original problematic JSON
        problematic_json = "{'name': 'John', 'active': True, 'data': None, 'settings': {'theme': 'dark', 'notifications': False,}}"
        
        print(f"Testing: {problematic_json[:50]}...")
        result = db.diagnostics.validate_json(problematic_json)
        print(f"✅ Result: {result}")
        
        return True
        
    except Exception as e:
        print(f"❌ ERROR with problematic JSON: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🚀 Starting MCP JSON Debug Session")
    print("=" * 60)
    
    success1 = test_mcp_server_exact_flow()
    success2 = test_problematic_json()
    
    if success1 and success2:
        print("\n🎉 ALL DEBUG TESTS PASSED!")
        print("✅ The issue might be in the MCP framework integration")
    else:
        print("\n❌ DEBUG TESTS FAILED!")
        print("⚠️  Issue found in the code")
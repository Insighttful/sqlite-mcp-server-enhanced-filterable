#!/usr/bin/env python3
"""
Isolate the exact source of the UnboundLocalError
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_each_function_individually():
    """Test each function in the call chain individually"""
    print("🔍 Testing each function individually")
    print("=" * 50)
    
    try:
        # Test 1: Import and test validate_json_util directly
        print("Test 1: Testing validate_json_util from jsonb_utils...")
        from mcp_server_sqlite.jsonb_utils import validate_json as validate_json_util
        
        result = validate_json_util('{"test": "value"}')
        print(f"✅ validate_json_util result: {result}")
        
        # Test 2: Test with normalization needed
        print("\nTest 2: Testing validate_json_util with normalization...")
        result = validate_json_util("{'name': 'John', 'active': True}")
        print(f"✅ validate_json_util normalization result: {result}")
        
        # Test 3: Test DiagnosticsService creation
        print("\nTest 3: Creating DiagnosticsService...")
        from mcp_server_sqlite.diagnostics import DiagnosticsService
        from mcp_server_sqlite.json_logger import JsonLogger
        
        logger = JsonLogger({'enabled': True})
        diagnostics = DiagnosticsService('test.db', logger)
        print("✅ DiagnosticsService created successfully")
        
        # Test 4: Test DiagnosticsService.validate_json with simple JSON
        print("\nTest 4: Testing DiagnosticsService.validate_json with simple JSON...")
        try:
            result = diagnostics.validate_json('{"test": "value"}')
            print(f"✅ DiagnosticsService.validate_json result: {result}")
        except Exception as e:
            print(f"❌ DiagnosticsService.validate_json failed: {e}")
            print(f"Error type: {type(e).__name__}")
            import traceback
            traceback.print_exc()
            return False
        
        # Test 5: Test DiagnosticsService.validate_json with normalization needed
        print("\nTest 5: Testing DiagnosticsService.validate_json with normalization...")
        try:
            result = diagnostics.validate_json("{'name': 'John', 'active': True}")
            print(f"✅ DiagnosticsService.validate_json normalization result: {result}")
        except Exception as e:
            print(f"❌ DiagnosticsService.validate_json normalization failed: {e}")
            print(f"Error type: {type(e).__name__}")
            import traceback
            traceback.print_exc()
            return False
        
        print("\n🎉 All individual tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Error in individual testing: {e}")
        print(f"Error type: {type(e).__name__}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🚀 Isolating UnboundLocalError Source")
    print("=" * 60)
    
    success = test_each_function_individually()
    
    if success:
        print("\n✅ All functions work individually - issue must be in MCP integration")
    else:
        print("\n❌ Found the problematic function!")
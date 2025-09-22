#!/usr/bin/env python3
"""
Debug script to isolate the exact JSON error
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_step_by_step():
    """Test each step of the JSON validation process"""
    print("🐛 Step-by-step JSON validation debugging")
    print("=" * 50)
    
    try:
        # Step 1: Import the modules
        print("Step 1: Importing modules...")
        from mcp_server_sqlite.jsonb_utils import validate_json as validate_json_util
        print("✅ jsonb_utils.validate_json imported successfully")
        
        from mcp_server_sqlite.diagnostics import DiagnosticsService
        print("✅ DiagnosticsService imported successfully")
        
        from mcp_server_sqlite.json_logger import JsonLogger
        print("✅ JsonLogger imported successfully")
        
        # Step 2: Create the logger
        print("\nStep 2: Creating logger...")
        logger_config = {'enabled': True}
        logger = JsonLogger(logger_config)
        print("✅ JsonLogger created successfully")
        
        # Step 3: Create DiagnosticsService
        print("\nStep 3: Creating DiagnosticsService...")
        diagnostics = DiagnosticsService('test.db', logger)
        print("✅ DiagnosticsService created successfully")
        
        # Step 4: Test the validate_json_util function directly
        print("\nStep 4: Testing validate_json_util directly...")
        test_json = '{"test": "value"}'
        result = validate_json_util(test_json)
        print(f"✅ validate_json_util result: {result}")
        
        # Step 5: Test the diagnostics.validate_json method
        print("\nStep 5: Testing diagnostics.validate_json...")
        try:
            result = diagnostics.validate_json(test_json)
            print(f"✅ diagnostics.validate_json result: {result}")
        except Exception as e:
            print(f"❌ diagnostics.validate_json failed: {e}")
            import traceback
            print("Full traceback:")
            traceback.print_exc()
            return False
        
        print("\n🎉 All steps completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error in step-by-step test: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_with_problematic_json():
    """Test with the JSON that should trigger normalization"""
    print("\n🧪 Testing with problematic JSON...")
    
    try:
        from mcp_server_sqlite.diagnostics import DiagnosticsService
        from mcp_server_sqlite.json_logger import JsonLogger
        
        logger = JsonLogger({'enabled': True})
        diagnostics = DiagnosticsService('test.db', logger)
        
        # Test with JSON that needs normalization
        problematic_json = "{'name': 'John', 'active': True}"
        print(f"Testing: {problematic_json}")
        
        result = diagnostics.validate_json(problematic_json)
        print(f"✅ Result: {result}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error with problematic JSON: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🚀 Starting Detailed JSON Error Debug")
    print("=" * 60)
    
    success1 = test_step_by_step()
    if success1:
        success2 = test_with_problematic_json()
    else:
        success2 = False
    
    if success1 and success2:
        print("\n🎉 ALL DEBUG TESTS PASSED!")
        print("✅ Issue might be elsewhere in the system")
    else:
        print("\n❌ DEBUG TESTS FAILED!")
        print("⚠️  Issue identified in the code")
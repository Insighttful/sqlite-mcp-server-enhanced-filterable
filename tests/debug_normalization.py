#!/usr/bin/env python3
"""Debug the normalize_json function to see why it's not working"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from mcp_server_sqlite.jsonb_utils import normalize_json
import json

def debug_step_by_step():
    """Debug the normalization function step by step"""
    
    test_input = "{'name': 'José', 'city': '北京'}"
    print(f"🔍 DEBUGGING: {test_input}")
    print("=" * 60)
    
    print("1. Calling normalize_json...")
    result = normalize_json(test_input)
    print(f"   Result: {result}")
    print(f"   Type: {type(result)}")
    print(f"   Same as input? {result == test_input}")
    
    print("\n2. Testing manual normalization...")
    import re
    manual_result = test_input
    
    # Test the regex pattern
    print(f"   Before regex: {manual_result}")
    manual_result = re.sub(r"'([^']*)'", r'"\1"', manual_result)
    print(f"   After regex: {manual_result}")
    
    # Test boolean replacement
    manual_result = manual_result.replace('True', 'true').replace('False', 'false')
    manual_result = manual_result.replace('None', 'null')
    print(f"   After boolean/null: {manual_result}")
    
    print("\n3. Testing JSON parsing...")
    try:
        parsed = json.loads(manual_result)
        print(f"   ✅ Manual result parses: {parsed}")
    except Exception as e:
        print(f"   ❌ Manual result fails: {e}")
    
    try:
        parsed = json.loads(result)
        print(f"   ✅ Function result parses: {parsed}")
    except Exception as e:
        print(f"   ❌ Function result fails: {e}")

def test_security():
    """Test security function"""
    print("\n🔒 TESTING SECURITY")
    print("=" * 60)
    
    malicious = "{'key': 'value'; DROP TABLE users; --'}"
    print(f"Testing: {malicious}")
    
    try:
        result = normalize_json(malicious)
        print(f"❌ SECURITY FAILURE - Not rejected: {result}")
    except ValueError as e:
        print(f"✅ SECURITY PASS - Rejected: {e}")
    except Exception as e:
        print(f"❓ UNEXPECTED: {e}")

if __name__ == "__main__":
    debug_step_by_step()
    test_security()
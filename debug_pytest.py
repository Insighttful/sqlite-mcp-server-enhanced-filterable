#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from mcp_server_sqlite.jsonb_utils import normalize_json
import json

def test_unicode_content_debug():
    """Debug version of the failing test"""
    print("\n🐛 DEBUGGING Unicode Content Test")
    print("=" * 50)
    
    input_json = "{'name': 'José', 'city': '北京'}"
    print(f"Input: {input_json}")
    
    result = normalize_json(input_json)
    print(f"Result: {result}")
    print(f"Result type: {type(result)}")
    print(f"Result repr: {repr(result)}")
    
    expected = {"name": "José", "city": "北京"}
    print(f"Expected: {expected}")
    
    try:
        parsed = json.loads(result)
        print(f"Parsed: {parsed}")
        print(f"Parsed == Expected: {parsed == expected}")
        assert parsed == expected
        print("✅ Test would PASS")
    except Exception as e:
        print(f"❌ Test would FAIL: {e}")
        return False
    
    return True

if __name__ == "__main__":
    test_unicode_content_debug()
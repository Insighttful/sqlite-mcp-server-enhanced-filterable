#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from mcp_server_sqlite.jsonb_utils import normalize_json
import json

def debug_failing_cases():
    test_cases = [
        "{'name': 'José', 'city': '北京'}",
        "{'level1': {'level2': {'level3': {'value': True, 'data': None,}}}}",
    ]
    
    for test_case in test_cases:
        print(f"Testing: {test_case}")
        try:
            result = normalize_json(test_case)
            print(f"Normalized: {result}")
            print(f"Result type: {type(result)}")
            print(f"Result repr: {repr(result)}")
            
            # Check if it's actually normalized
            if result == test_case:
                print("⚠️  NO NORMALIZATION APPLIED!")
            else:
                print("✅ Normalization applied")
            
            # Try to parse it
            parsed = json.loads(result)
            print(f"✅ Successfully parsed: {parsed}")
        except Exception as e:
            print(f"❌ Error: {e}")
        print("-" * 60)

if __name__ == "__main__":
    debug_failing_cases()
#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from mcp_server_sqlite.jsonb_utils import normalize_json
import json

def test_normalization():
    test_cases = [
        "{'name': 'José', 'city': '北京'}",
        "{'level1': {'level2': {'level3': {'value': True, 'data': None}}}}",
        "{'items': [{'id': 0, 'name': 'item_0', 'active': True}]}"
    ]
    
    for test_case in test_cases:
        print(f"Testing: {test_case}")
        try:
            normalized = normalize_json(test_case)
            print(f"Normalized: {normalized}")
            
            # Try to parse it
            parsed = json.loads(normalized)
            print(f"✅ Successfully parsed: {parsed}")
        except Exception as e:
            print(f"❌ Error: {e}")
        print("-" * 50)

if __name__ == "__main__":
    test_normalization()
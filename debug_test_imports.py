#!/usr/bin/env python3
"""Debug what the tests are actually importing"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

print("🔍 DEBUGGING TEST IMPORTS")
print("=" * 60)

print("1. Import paths:")
for i, path in enumerate(sys.path[:5]):  # Show first 5 paths
    print(f"   {i}: {path}")

print("\n2. Importing normalize_json...")
from mcp_server_sqlite.jsonb_utils import normalize_json
print(f"   Function: {normalize_json}")
print(f"   Module: {normalize_json.__module__}")
import inspect
print(f"   File: {inspect.getfile(normalize_json)}")

print("\n3. Testing the imported function...")
test_input = "{'name': 'John', 'active': True, 'data': None, 'count': 42,}"
result = normalize_json(test_input)
print(f"   Input: {test_input}")
print(f"   Output: {result}")
print(f"   Changed: {result != test_input}")

print("\n4. Testing validate_json...")
from mcp_server_sqlite.jsonb_utils import validate_json
is_valid, normalized = validate_json(test_input, auto_normalize=True)
print(f"   validate_json result: valid={is_valid}, normalized='{normalized}'")
print(f"   validate_json changed input: {normalized != test_input}")

print("\n5. Testing what the failing test is doing...")
# Simulate the exact test case
input_json = "{'name': 'John', 'active': True, 'data': None, 'count': 42,}"
print(f"   Test input: {input_json}")

# Call validate_json like the test does
is_valid, normalized_json = validate_json(input_json, auto_normalize=True)
print(f"   validate_json returns: is_valid={is_valid}, normalized_json='{normalized_json}'")

if normalized_json != input_json:
    print(f"   ✅ Normalization WAS applied")
else:
    print(f"   ❌ Normalization was NOT applied")

try:
    import json
    parsed = json.loads(normalized_json)
    print(f"   ✅ Result parses successfully: {parsed}")
except Exception as e:
    print(f"   ❌ Result fails to parse: {e}")
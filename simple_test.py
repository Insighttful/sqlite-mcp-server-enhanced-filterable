#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from mcp_server_sqlite.jsonb_utils import validate_json

# Test the exact case from the failing test
input_json = "{'name': 'John', 'active': True, 'data': None, 'count': 42,}"
is_valid, normalized_json = validate_json(input_json, auto_normalize=True)

print(f'Input: {input_json}')
print(f'Is Valid: {is_valid}')
print(f'Normalized: {normalized_json}')
print(f'Changed: {normalized_json != input_json}')

if is_valid:
    print('✅ This should PASS the test')
else:
    print('❌ This would FAIL the test')

# Test the exact case from test_normalization_simple.py
print('\n' + '='*50)
print('Testing exact case from test_normalization_simple.py:')

test_cases = [
    {
        "name": "Single quotes with Python types",
        "input": "{'name': 'John', 'active': True, 'data': None, 'count': 42,}",
        "expected_valid": True
    }
]

for test_case in test_cases:
    print(f"\nTest: {test_case['name']}")
    print(f"Input: {test_case['input']}")
    
    # This is exactly what the failing test does
    is_valid, normalized_json = validate_json(test_case['input'], auto_normalize=True)
    
    print(f"Valid: {is_valid}")
    print(f"Normalized JSON: {normalized_json}")
    print(f"Changed: {normalized_json != test_case['input']}")
    print(f"Expected: {test_case['expected_valid']}")
    
    if is_valid == test_case['expected_valid']:
        print("✅ Test would PASS")
    else:
        print("❌ Test would FAIL")
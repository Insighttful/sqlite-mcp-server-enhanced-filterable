#!/usr/bin/env python3
"""
Detailed debug test to understand what's happening with parameter serialization
"""

import sqlite3
import os
import sys
import json

# Add the src directory to the path so we can import the server
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_direct_sqlite():
    """Test direct SQLite parameter binding"""
    print("🔍 Testing direct SQLite parameter binding...")
    
    db_path = "./debug_direct.db"
    
    # Remove existing test database
    if os.path.exists(db_path):
        os.remove(db_path)
    
    with sqlite3.connect(db_path) as conn:
        conn.execute("CREATE TABLE test (id INTEGER, data TEXT)")
        
        # Test 1: Normal string
        print("\n📝 Test 1: Normal string")
        try:
            conn.execute("INSERT INTO test (id, data) VALUES (?, ?)", [1, "normal"])
            print("✅ Normal string works")
        except Exception as e:
            print(f"❌ Normal string failed: {e}")
        
        # Test 2: Dict (should fail)
        print("\n📦 Test 2: Dict (should fail)")
        try:
            test_dict = {"key": "value"}
            conn.execute("INSERT INTO test (id, data) VALUES (?, ?)", [2, test_dict])
            print("✅ Dict works (unexpected!)")
        except Exception as e:
            print(f"❌ Dict failed as expected: {e}")
        
        # Test 3: Serialized dict (should work)
        print("\n📦 Test 3: Serialized dict (should work)")
        try:
            test_dict = {"key": "value"}
            serialized = json.dumps(test_dict)
            conn.execute("INSERT INTO test (id, data) VALUES (?, ?)", [3, serialized])
            print("✅ Serialized dict works")
        except Exception as e:
            print(f"❌ Serialized dict failed: {e}")
    
    # Clean up
    if os.path.exists(db_path):
        os.remove(db_path)
        print(f"\n🧹 Cleaned up {db_path}")

def test_parameter_processing():
    """Test our parameter processing logic directly"""
    print("\n🔍 Testing parameter processing logic...")
    
    def process_params(params):
        """Simulate our parameter processing"""
        if params:
            processed_params = []
            for param in params:
                if isinstance(param, (dict, list)):
                    serialized = json.dumps(param)
                    processed_params.append(serialized)
                    print(f"  Auto-serialized {type(param).__name__}: {param} -> {serialized}")
                else:
                    processed_params.append(param)
                    print(f"  Kept as-is {type(param).__name__}: {param}")
            return processed_params
        return params
    
    # Test cases
    test_cases = [
        [1, "string", {"key": "value"}],
        ["name", ["item1", "item2"]],
        [42, {"nested": {"data": "test"}}, "end"]
    ]
    
    for i, params in enumerate(test_cases, 1):
        print(f"\n📋 Test case {i}: {params}")
        processed = process_params(params)
        print(f"  Result: {processed}")
        print(f"  Types: {[type(p).__name__ for p in processed]}")

if __name__ == "__main__":
    test_direct_sqlite()
    test_parameter_processing()
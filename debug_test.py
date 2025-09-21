#!/usr/bin/env python3
"""
Debug test for automatic parameter serialization
"""

import sqlite3
import os
import sys
import json

# Add the src directory to the path so we can import the server
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from mcp_server_sqlite.server import EnhancedSqliteDatabase

def test_basic_functionality():
    """Test basic functionality of the database"""
    print("🔍 Testing basic database functionality...")
    
    db_path = "./debug_test.db"
    
    # Remove existing test database
    if os.path.exists(db_path):
        os.remove(db_path)
    
    # Initialize database
    db = EnhancedSqliteDatabase(db_path)
    
    # Create test table
    db._execute_query("""
        CREATE TABLE test_table (
            id INTEGER PRIMARY KEY,
            name TEXT,
            data TEXT
        )
    """)
    
    print("✅ Database and table created successfully")
    
    # Test 1: Normal string parameter
    print("\n📝 Test 1: Normal string parameter")
    try:
        result = db._execute_query(
            "INSERT INTO test_table (name, data) VALUES (?, ?)",
            ["test1", "normal string"]
        )
        print("✅ Normal string parameter works")
    except Exception as e:
        print(f"❌ Normal string parameter failed: {e}")
    
    # Test 2: Dict parameter (should be auto-serialized)
    print("\n📦 Test 2: Dict parameter (should be auto-serialized)")
    try:
        test_dict = {"key": "value", "number": 42}
        result = db._execute_query(
            "INSERT INTO test_table (name, data) VALUES (?, ?)",
            ["test2", test_dict]
        )
        print("✅ Dict parameter works (auto-serialized)")
        
        # Verify it was stored correctly
        query_result = db._execute_query(
            "SELECT data FROM test_table WHERE name = ?",
            ["test2"]
        )
        stored_data = query_result[0]['data']
        parsed_data = json.loads(stored_data)
        if parsed_data == test_dict:
            print("✅ Dict was serialized and stored correctly")
        else:
            print(f"❌ Dict serialization mismatch: {parsed_data} != {test_dict}")
            
    except Exception as e:
        print(f"❌ Dict parameter failed: {e}")
    
    # Test 3: List parameter (should be auto-serialized)
    print("\n📋 Test 3: List parameter (should be auto-serialized)")
    try:
        test_list = ["item1", "item2", 42]
        result = db._execute_query(
            "INSERT INTO test_table (name, data) VALUES (?, ?)",
            ["test3", test_list]
        )
        print("✅ List parameter works (auto-serialized)")
        
        # Verify it was stored correctly
        query_result = db._execute_query(
            "SELECT data FROM test_table WHERE name = ?",
            ["test3"]
        )
        stored_data = query_result[0]['data']
        parsed_data = json.loads(stored_data)
        if parsed_data == test_list:
            print("✅ List was serialized and stored correctly")
        else:
            print(f"❌ List serialization mismatch: {parsed_data} != {test_list}")
            
    except Exception as e:
        print(f"❌ List parameter failed: {e}")
    
    # Test 4: Mixed parameters
    print("\n🔀 Test 4: Mixed parameters")
    try:
        mixed_dict = {"type": "mixed"}
        result = db._execute_query(
            "INSERT INTO test_table (name, data) VALUES (?, ?)",
            ["test4", mixed_dict]
        )
        print("✅ Mixed parameters work")
    except Exception as e:
        print(f"❌ Mixed parameters failed: {e}")
    
    # Show all data
    print("\n📊 All stored data:")
    try:
        all_data = db._execute_query("SELECT * FROM test_table")
        for row in all_data:
            print(f"  ID: {row['id']}, Name: {row['name']}, Data: {row['data']}")
    except Exception as e:
        print(f"❌ Failed to retrieve data: {e}")
    
    # Clean up
    if os.path.exists(db_path):
        os.remove(db_path)
        print(f"\n🧹 Cleaned up {db_path}")

if __name__ == "__main__":
    test_basic_functionality()
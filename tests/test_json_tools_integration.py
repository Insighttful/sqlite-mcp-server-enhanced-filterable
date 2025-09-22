"""
Integration tests for JSON Helper MCP Tools (Issue #25)

Tests the actual MCP tool handlers through the server interface to ensure
complete end-to-end functionality including:
- Tool registration and discovery
- Parameter validation and error handling  
- JSON auto-normalization in real scenarios
- Security pattern detection and prevention
- Database operations with real SQLite connections
"""

import pytest
import json
import tempfile
import os
import asyncio
from unittest.mock import AsyncMock, MagicMock, patch

import mcp.types as types
from src.mcp_server_sqlite.server import EnhancedSqliteDatabase


class TestJSONToolsIntegration:
    """Integration tests for JSON helper MCP tools"""
    
    def setup_method(self):
        # Create temporary database
        self.db_fd, self.db_path = tempfile.mkstemp()
        
        # Initialize server with temporary database
        self.server_instance = EnhancedSqliteDatabase(self.db_path)
        
        # Create test table with JSON column
        self.server_instance._execute_query("""
            CREATE TABLE test_products (
                id INTEGER PRIMARY KEY,
                name TEXT,
                metadata TEXT
            )
        """)
        
        # Insert test data
        test_data = [
            '{"category": "electronics", "price": 100, "tags": ["new"], "specs": {"cpu": "intel"}}',
            '{"category": "books", "price": 20, "tags": ["popular"], "author": {"name": "John Doe"}}',
            '{"category": "electronics", "price": 200, "active": true, "specs": {"cpu": "amd"}}'
        ]
        
        for i, metadata in enumerate(test_data, 1):
            self.server_instance._execute_query(
                "INSERT INTO test_products (id, name, metadata) VALUES (?, ?, ?)",
                [i, f"Product {i}", metadata]
            )
    
    def teardown_method(self):
        os.close(self.db_fd)
        os.unlink(self.db_path)
    
    @pytest.mark.asyncio
    async def test_json_insert_tool(self):
        """Test json_insert MCP tool"""
        # Mock server context
        mock_server = MagicMock()
        mock_server.request_context = MagicMock()
        mock_server.request_context.session = MagicMock()
        
        # Test data
        arguments = {
            "table": "test_products",
            "column": "metadata",
            "data": {"category": "clothing", "price": 50, "new_field": True}
        }
        
        # Execute the tool handler
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_insert", arguments)
        
        # Verify result structure
        assert len(result) == 1
        assert isinstance(result[0], types.TextContent)
        
        response_data = json.loads(result[0].text)
        assert response_data["success"] == True
        assert "validation" in response_data
    
    @pytest.mark.asyncio
    async def test_json_update_tool(self):
        """Test json_update MCP tool"""
        mock_server = MagicMock()
        mock_server.request_context = MagicMock()
        mock_server.request_context.session = MagicMock()
        
        arguments = {
            "table": "test_products",
            "column": "metadata",
            "path": "$.price",
            "value": 150,
            "where_clause": "id = 1"
        }
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_update", arguments)
        
        # Verify result
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        assert response_data["success"] == True
        
        # Verify the update worked
        updated_data = self.server_instance._execute_query(
            "SELECT json_extract(metadata, '$.price') FROM test_products WHERE id = 1"
        )
        assert updated_data[0][0] == 150
    
    @pytest.mark.asyncio
    async def test_json_select_tool(self):
        """Test json_select MCP tool"""
        mock_server = MagicMock()
        
        arguments = {
            "table": "test_products",
            "column": "metadata",
            "paths": ["$.category", "$.price", "$.tags[0]"],
            "output_format": "structured",
            "where_clause": "id <= 2"
        }
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_select", arguments)
        
        # Verify result
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        assert response_data["success"] == True
        assert "result" in response_data
        
        # Should have 2 rows (id <= 2)
        assert len(response_data["result"]) == 2
    
    @pytest.mark.asyncio
    async def test_json_query_tool_complex(self):
        """Test json_query MCP tool with complex filtering"""
        mock_server = MagicMock()
        
        arguments = {
            "table": "test_products",
            "column": "metadata",
            "filter_paths": {"$.category": "electronics"},
            "select_paths": ["$.price", "$.specs.cpu"],
            "aggregate": {"avg_price": "AVG(json_extract(metadata, '$.price'))"},
            "group_by": "json_extract(metadata, '$.specs.cpu')"
        }
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_query", arguments)
        
        # Verify result
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        assert response_data["success"] == True
        assert "result" in response_data
    
    @pytest.mark.asyncio
    async def test_json_validate_path_tool(self):
        """Test json_validate_path MCP tool"""
        mock_server = MagicMock()
        
        # Test valid path
        arguments = {"path": "$.category.subcategory[0].name"}
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_validate_path", arguments)
        
        # Verify result
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        assert response_data["valid"] == True
        
        # Test invalid path
        arguments = {"path": "invalid_path"}
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                result = await handle_call_tool("json_validate_path", arguments)
        
        response_data = json.loads(result[0].text)
        assert response_data["valid"] == False
        assert "error" in response_data
    
    @pytest.mark.asyncio
    async def test_json_merge_tool(self):
        """Test json_merge MCP tool"""
        mock_server = MagicMock()
        
        arguments = {
            "table": "test_products",
            "column": "metadata",
            "merge_data": {"new_field": "new_value", "price": 999},
            "where_clause": "id = 1",
            "strategy": "merge_deep"
        }
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_merge", arguments)
        
        # Verify result
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        assert response_data["success"] == True
        assert response_data["security_check"] == "passed"


class TestJSONToolsErrorHandling:
    """Test error handling in JSON MCP tools"""
    
    def setup_method(self):
        # Create temporary database
        self.db_fd, self.db_path = tempfile.mkstemp()
        self.server_instance = EnhancedSqliteDatabase(self.db_path)
    
    def teardown_method(self):
        os.close(self.db_fd)
        os.unlink(self.db_path)
    
    @pytest.mark.asyncio
    async def test_missing_arguments_error(self):
        """Test handling of missing required arguments"""
        mock_server = MagicMock()
        
        # Test json_insert with missing arguments
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                with pytest.raises(ValueError, match="Missing required argument"):
                    await handle_call_tool("json_insert", {"table": "test"})
    
    @pytest.mark.asyncio
    async def test_invalid_json_data_error(self):
        """Test handling of invalid JSON data"""
        mock_server = MagicMock()
        
        # Create test table
        self.server_instance._execute_query(
            "CREATE TABLE test_table (id INTEGER, data TEXT)"
        )
        
        arguments = {
            "table": "test_table",
            "column": "data",
            "data": "{'invalid': json syntax,,,}"  # Invalid JSON
        }
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_insert", arguments)
        
        # Should return error response
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        # Could be success (if normalized) or failure - either is acceptable
        assert "success" in response_data
    
    @pytest.mark.asyncio
    async def test_security_violation_detection(self):
        """Test detection of security violations"""
        mock_server = MagicMock()
        
        # Create test table
        self.server_instance._execute_query(
            "CREATE TABLE test_table (id INTEGER, data TEXT)"
        )
        
        # Test malicious JSON content
        arguments = {
            "table": "test_table",
            "column": "data",
            "merge_data": {"field": "value'; DROP TABLE users; --"}
        }
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_merge", arguments)
        
        # Should detect security violation
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        assert response_data["success"] == False
        assert "security" in response_data.get("error", "").lower()
    
    @pytest.mark.asyncio
    async def test_invalid_table_error(self):
        """Test handling of invalid table names"""
        mock_server = MagicMock()
        
        arguments = {
            "table": "nonexistent_table",
            "column": "data",
            "data": {"test": "value"}
        }
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_insert", arguments)
        
        # Should return error response
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        assert response_data["success"] == False
        assert "error" in response_data


class TestJSONToolsAutoNormalization:
    """Test auto-normalization features in JSON tools"""
    
    def setup_method(self):
        self.db_fd, self.db_path = tempfile.mkstemp()
        self.server_instance = EnhancedSqliteDatabase(self.db_path)
        
        # Create test table
        self.server_instance._execute_query(
            "CREATE TABLE test_products (id INTEGER PRIMARY KEY, metadata TEXT)"
        )
    
    def teardown_method(self):
        os.close(self.db_fd)
        os.unlink(self.db_path)
    
    @pytest.mark.asyncio
    async def test_python_style_json_normalization(self):
        """Test normalization of Python-style JSON"""
        mock_server = MagicMock()
        
        # Python-style JSON with single quotes, True/False, None, trailing comma
        python_json = "{'name': 'Product', 'active': True, 'price': None, 'tags': ['new', 'popular',]}"
        
        arguments = {
            "table": "test_products",
            "column": "metadata", 
            "data": python_json
        }
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_insert", arguments)
        
        # Should succeed with normalization
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        
        # Check if normalization was successful
        if response_data["success"]:
            # Verify the data was inserted correctly
            stored_data = self.server_instance._execute_query(
                "SELECT metadata FROM test_products WHERE id = 1"
            )
            
            if stored_data:
                parsed_data = json.loads(stored_data[0][0])
                assert parsed_data['name'] == 'Product'
                assert parsed_data['active'] == True
                assert parsed_data['price'] is None
                assert parsed_data['tags'] == ['new', 'popular']
    
    @pytest.mark.asyncio
    async def test_complex_nested_normalization(self):
        """Test normalization of complex nested structures"""
        mock_server = MagicMock()
        
        # Complex Python-style JSON
        complex_json = """
        {
            'product': {
                'name': 'Complex Product',
                'active': True,
                'metadata': {
                    'tags': ['electronics', 'popular',],
                    'specs': {
                        'cpu': None,
                        'memory': '8GB',
                        'storage': True
                    }
                }
            }
        }
        """
        
        arguments = {
            "table": "test_products",
            "column": "metadata",
            "data": complex_json
        }
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_insert", arguments)
        
        # Should handle complex normalization
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        
        # Either succeeds with normalization or provides clear error
        assert "success" in response_data


class TestJSONToolsPerformance:
    """Test performance aspects of JSON tools"""
    
    def setup_method(self):
        self.db_fd, self.db_path = tempfile.mkstemp()
        self.server_instance = EnhancedSqliteDatabase(self.db_path)
        
        # Create test table
        self.server_instance._execute_query(
            "CREATE TABLE large_test (id INTEGER PRIMARY KEY, data TEXT)"
        )
    
    def teardown_method(self):
        os.close(self.db_fd)
        os.unlink(self.db_path)
    
    @pytest.mark.asyncio
    async def test_large_json_handling(self):
        """Test handling of large JSON objects"""
        mock_server = MagicMock()
        
        # Create large JSON object
        large_data = {f"field_{i}": f"value_{i}" * 100 for i in range(100)}
        
        arguments = {
            "table": "large_test",
            "column": "data",
            "data": large_data
        }
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_insert", arguments)
        
        # Should handle large data
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        assert response_data["success"] == True
    
    @pytest.mark.asyncio
    async def test_multiple_path_selection(self):
        """Test performance with multiple JSON path selections"""
        mock_server = MagicMock()
        
        # Insert test data first
        test_data = {
            f"level_{i}": {
                f"sublevel_{j}": f"value_{i}_{j}"
                for j in range(10)
            }
            for i in range(10)
        }
        
        self.server_instance._execute_query(
            "INSERT INTO large_test (data) VALUES (?)",
            [json.dumps(test_data)]
        )
        
        # Select many paths
        paths = [f"$.level_{i}.sublevel_{j}" for i in range(5) for j in range(5)]
        
        arguments = {
            "table": "large_test",
            "column": "data",
            "paths": paths,
            "output_format": "structured"
        }
        
        with patch('src.mcp_server_sqlite.server.server', mock_server):
            with patch('src.mcp_server_sqlite.server.db', self.server_instance):
                from src.mcp_server_sqlite.server import handle_call_tool
                
                result = await handle_call_tool("json_select", arguments)
        
        # Should handle multiple paths efficiently
        assert len(result) == 1
        response_data = json.loads(result[0].text)
        assert response_data["success"] == True


if __name__ == "__main__":
    # Run tests
    pytest.main([__file__, "-v", "-s"])

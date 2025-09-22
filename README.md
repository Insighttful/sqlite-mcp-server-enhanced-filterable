# SQLite MCP Server

*Last Updated: September 21, 2025 11:03 PM EST*

*Enterprise-grade SQLite with AI-native JSON auto-normalization & enhanced error diagnostics – v2.5.0*

[![Docker Pulls](https://img.shields.io/docker/pulls/writenotenow/sqlite-mcp-server)](https://hub.docker.com/r/writenotenow/sqlite-mcp-server)
![License](https://img.shields.io/badge/license-MIT-blue)
![Version](https://img.shields.io/badge/version-v2.50-green)

Transform SQLite into a powerful, AI-ready database engine with **69 specialized tools** for advanced analytics, text processing, vector search, geospatial operations, and intelligent workflow automation.

---

## 📋 Table of Contents

### Quick Start
- [✅ Quick Test - Verify Everything Works](#-quick-test---verify-everything-works)
- [🚀 Quick Start](#-quick-start)
- [🔥 Core Capabilities](#-core-capabilities)
- [🏢 Enterprise Features](#-enterprise-features)

### Configuration & Usage
- [📚 MCP Client Configuration](#-mcp-client-configuration)
- [🎨 Usage Examples](#-usage-examples)
- [📊 Tool Categories](#-tool-categories)

### Resources & Information
- [🏆 Why Choose SQLite MCP Server?](#-why-choose-sqlite-mcp-server)
- [📚 Complete Documentation](#-complete-documentation)
- [🔗 Additional Resources](#-additional-resources)
- [🚀 Quick Links](#-quick-links)
- [📈 Project Stats](#-project-stats)

---

## ✅ **Quick Test - Verify Everything Works**

**Test all 69 tools in 30 seconds!**

```bash
# Quick smoke test
python test_runner.py --quick

# Standard comprehensive test (recommended)
python test_runner.py --standard

# Full test suite with edge cases
python test_runner.py --full
```

**Expected output:**
```
🚀 SQLite MCP Server Comprehensive Test Suite v2.5.0
================================================================

🔍 Environment Detection:
  ✅ SQLite 3.50.4 (JSONB supported)
  ✅ Python 3.12.11  
  ✅ MCP 1.14.0

📊 Testing 69 Tools across 13 categories...

✅ Core Database Operations (8/8 passed)
✅ JSON Operations (12/12 passed)  
✅ Text Processing (8/8 passed)
🎉 SUCCESS: 63/69 tools tested successfully!
```

### 🛡️ **Security Testing**

**NEW: Comprehensive SQL injection protection testing**

```bash
# Test SQL injection protection (from tests directory)
cd tests && python test_sql_injection.py

# Expected result: 🛡️ Overall security posture: STRONG
```

**What it tests:**
- Protection against the SQL injection vulnerability found in original Anthropic SQLite MCP server
- 11 different attack vectors including multiple statements, UNION injection, blind injection
- Parameter binding protection with malicious payloads
- Stacked queries and comment-based injection attempts

[⬆️ Back to Table of Contents](#-table-of-contents)

## 🚀 **Quick Start**

### **Option 1: Docker (Recommended)**
```bash
# Pull and run instantly
docker pull writenotenow/sqlite-mcp-server:latest

docker run -i --rm \
  -v $(pwd):/workspace \
  writenotenow/sqlite-mcp-server:latest \
  --db-path /workspace/database.db
```

### **Option 2: Python Installation**
```bash
# Install from PyPI
pip install mcp-server-sqlite

# Or install from source
git clone https://github.com/neverinfamous/sqlite-mcp-server.git
cd sqlite-mcp-server
pip install -r requirements.txt

# Run the server
python start_sqlite_mcp.py --db-path ./database.db
```

### **Option 3: Test in 30 Seconds**
```bash
git clone https://github.com/neverinfamous/sqlite-mcp-server.git
cd sqlite-mcp-server
python test_runner.py --quick
```

### **🔥 Core Capabilities**
- 🤖 **JSON Auto-Normalization** - Automatically fixes Python-style JSON (single quotes, True/False, None)
- 🛡️ **Built-in Security** - SQL injection protection with automatic parameter binding
- 🧠 **Enhanced Error Diagnostics** - Intelligent JSON error messages with contextual guidance and security warnings
- 📊 **Statistical Analysis** - Descriptive stats, percentiles, time series analysis
- 🔍 **Advanced Text Processing** - Regex, fuzzy matching, phonetic search, similarity
- 🧠 **Vector/Semantic Search** - AI-native embeddings, cosine similarity, hybrid search
- 🗺️ **SpatiaLite Geospatial** - Enterprise GIS with spatial indexing and operations
- 🔐 **Transaction Safety** - Auto-wrapped transactions with rollback protection
- 🎛️ **69 Specialized Tools** - Complete database administration and analytics suite

### **🏢 Enterprise Features**
- 📈 **Business Intelligence** - Integrated insights memo and workflow automation
- 🔄 **Backup/Restore** - Enterprise-grade operations with integrity verification
- 🎯 **Full-Text Search (FTS5)** - Advanced search with BM25 ranking and snippets
- 🏗️ **Virtual Tables** - Smart CSV/JSON import with automatic type inference
- ⚙️ **Advanced PRAGMA** - Complete SQLite configuration and optimization

[⬆️ Back to Table of Contents](#-table-of-contents)

## 📚 **MCP Client Configuration**

### **Claude Desktop**
```json
{
  "mcpServers": {
    "sqlite-mcp-server": {
      "command": "python",
      "args": ["/path/to/sqlite-mcp-server/start_sqlite_mcp.py", "--db-path", "/path/to/database.db"]
    }
  }
}
```

### **Docker with Claude Desktop**
```json
{
  "mcpServers": {
    "sqlite-mcp-server": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "-v", "/path/to/project:/workspace", "writenotenow/sqlite-mcp-server:latest", "--db-path", "/workspace/database.db"]
    }
  }
}
```

[⬆️ Back to Table of Contents](#-table-of-contents)

## 🎨 **Usage Examples**

### **Data Analysis Workflow**
```bash
# 1. Quick validation
python test_runner.py --quick

# 2. Start with your data
python start_sqlite_mcp.py --db-path ./sales_data.db

# 3. Use with Claude/Cursor for:
#    - Statistical analysis of your datasets
#    - Text processing and pattern extraction  
#    - Vector similarity search
#    - Geospatial analysis and mapping
#    - Business intelligence insights
```

### **Docker Development**
```bash
# Development with live reload
docker run -i --rm \
  -v $(pwd):/workspace \
  -e SQLITE_DEBUG=true \
  writenotenow/sqlite-mcp-server:latest \
  --db-path /workspace/dev.db
```

### **🤖 JSON Auto-Normalization - Just Works!**

**NEW in v2.5.0:** Write JSON naturally - the server automatically fixes common formatting issues:

```javascript
// ✅ These all work automatically (auto-normalized):
write_query({
  "query": "INSERT INTO products (data) VALUES (?)",
  "params": [{'name': 'Product', 'active': True, 'price': None, 'tags': ['new', 'sale',]}]
})

// ✅ Python-style JSON automatically becomes valid JSON:
// {'name': 'Product', 'active': True, 'price': None} 
// → {"name": "Product", "active": true, "price": null}
```

**Auto-fixes:**
- 🔧 Single quotes → Double quotes  
- 🔧 Python `True`/`False` → JSON `true`/`false`
- 🔧 Python `None` → JSON `null`
- 🔧 Trailing commas removed
- 🛡️ Security validation prevents malicious input

### **🧠 Enhanced JSON Error Diagnostics**

**NEW in v2.5.0:** When JSON validation fails, get intelligent, contextual error messages with specific guidance:

```javascript
// ❌ Invalid JSON input:
validate_json('{key_without_quotes: "value"}')

// ✅ Enhanced error response:
{
  "valid": false,
  "error": "Expecting property name enclosed in double quotes: line 1 column 2 (char 1)",
  "enhanced_message": "JSON validation failed (structural_syntax): Expecting property name...",
  "error_context": {
    "error_type": "structural_syntax",
    "security_concern": false,
    "suggestions": [
      "Ensure all object keys are properly quoted strings",
      "Check for missing colons (:) between keys and values",
      "Verify proper key-value pair structure: \"key\": \"value\""
    ]
  }
}
```

**Enhanced Error Categories:**
- 🔧 **Structural Issues** - Missing quotes, colons, brackets with specific fix suggestions
- 🛡️ **Security Warnings** - Detects potential SQL injection patterns in JSON strings  
- 📝 **Encoding Problems** - Character encoding and escape sequence guidance
- 🎯 **Context-Aware Tips** - Line/column position with targeted recommendations

### **🛡️ Enhanced Parameter Binding**

**Built-in SQL injection protection with automatic JSON serialization:**

```javascript
// ✅ SECURE: Use parameter binding (recommended)
read_query({
  "query": "SELECT * FROM users WHERE name = ? AND age > ?",
  "params": ["John", 25]
})

// ✅ SECURE: Write operations with parameters
write_query({
  "query": "INSERT INTO users (name, email) VALUES (?, ?)",
  "params": ["Alice", "alice@example.com"]
})

// ✅ NEW: Direct object/array parameters (auto-serialized to JSON)
write_query({
  "query": "INSERT INTO table (json_data, tags) VALUES (?, ?)",
  "params": [{"key": "value", "nested": {"data": "example"}}, ["tag1", "tag2", "tag3"]]
})

// ⚠️ AVOID: Direct string embedding (vulnerable to injection)
read_query({
  "query": "SELECT * FROM users WHERE name = 'John'"
})
```

**Benefits:**
- 🛡️ **Prevents SQL injection** - Malicious input treated as literal data
- 🔄 **Backward compatible** - Existing queries still work unchanged
- ⚡ **Better performance** - Query plan caching and optimization
- 🎯 **Automatic JSON handling** - Dict/list objects auto-serialized to JSON
- 📝 **Cleaner API** - No manual JSON.stringify() required

[⬆️ Back to Table of Contents](#-table-of-contents)

## 📊 **Tool Categories**

The SQLite MCP Server provides **69 specialized tools** across **13 categories**:

> 💡 **Want the complete tool list?** See the [**detailed tool reference**](./docs/FULL-README.md#-available-tools-resources--prompts) with descriptions for all 69 tools, 7 resources, and 7 prompts.

| Category | Tool Count | Description |
|----------|------------|-------------|
| **[Core Database](./docs/FULL-README.md#core-database-tools-15-tools)** | 15 | CRUD operations, schema management, transactions |
| **[Text Processing](./docs/FULL-README.md#text-processing--advanced-search-9-tools)** | 9 | Regex, fuzzy matching, phonetic search, similarity |
| **[Statistical Analysis](./docs/FULL-README.md#statistical-analysis-8-tools)** | 8 | Descriptive stats, percentiles, time series |
| **[Virtual Tables](./docs/FULL-README.md#virtual-table-management-8-tools)** | 8 | CSV, R-Tree, series generation |
| **[Semantic Search](./docs/FULL-README.md#semantic-search--embeddings-8-tools)** | 8 | Embeddings, similarity, hybrid search |
| **[Geospatial](./docs/FULL-README.md#geospatial-spatialite-7-tools)** | 7 | Spatial indexing, geometric operations |
| **[PRAGMA Operations](./docs/FULL-README.md#advanced-pragma-operations-5-tools)** | 5 | Configuration, optimization, introspection |
| **[Full-Text Search](./docs/FULL-README.md#full-text-search-fts5-3-tools)** | 3 | FTS5 creation, indexing, BM25 ranking |
| **[Vector Optimization](./docs/FULL-README.md#vector-index-optimization-2-tools)** | 2 | ANN search, clustering, performance |
| **[Data Analysis](./docs/FULL-README.md#data-analysis--schema-tools-2-tools)** | 2 | Smart CSV/JSON import with type inference |
| **[Resources](./docs/FULL-README.md#-mcp-resources-7-resources)** | 7 | Database meta-awareness, performance insights |
| **[Prompts](./docs/FULL-README.md#-mcp-prompts-7-prompts)** | 7 | Guided workflows, optimization recipes |

> 💡 **Cursor Users:** You can enable only the categories you need in your MCP client settings to reduce tool noise and improve stability. Each number above shows the **count of tools** in that category.

[⬆️ Back to Table of Contents](#-table-of-contents)

## 🏆 **Why Choose SQLite MCP Server?**

✅ **AI-Friendly** - JSON auto-normalization and intelligent error messages reduce debugging time  
✅ **Just Works** - Built-in security and parameter binding with zero configuration  
✅ **Smart Diagnostics** - Enhanced error context provides actionable guidance when issues occur
✅ **Instantly Testable** - Validate all 69 tools in 30 seconds  
✅ **Production Ready** - Enterprise-grade testing and validation  
✅ **Comprehensive** - Everything you need in one package  
✅ **Docker Ready** - Containerized for easy deployment  
✅ **Zero Breaking Changes** - All existing code continues to work

[⬆️ Back to Table of Contents](#-table-of-contents)  

## 📚 **Complete Documentation**

**[→ Full Documentation & Examples](./docs/FULL-README.md)**

Comprehensive documentation including:
- **Detailed tool reference** - All 69 tools with examples
- **Advanced configuration** - Performance tuning and optimization
- **Integration guides** - MCP clients, Docker, CI/CD
- **Feature deep-dives** - Text processing, vector search, geospatial
- **Best practices** - Query patterns, troubleshooting, workflows
- **API reference** - Complete tool schemas and parameters

[⬆️ Back to Table of Contents](#-table-of-contents)

## 🔗 **Additional Resources**

- **[Testing Guide](./tests/README.md)** - Comprehensive testing documentation
- **[Contributing](./CONTRIBUTING.md)** - How to contribute to the project
- **[Security Policy](./SECURITY.md)** - Security guidelines and reporting
- **[Code of Conduct](./CODE_OF_CONDUCT.md)** - Community guidelines
- **[Docker Hub](https://hub.docker.com/r/writenotenow/sqlite-mcp-server)** - Container images
- **[GitHub Releases](https://github.com/neverinfamous/sqlite-mcp-server/releases)** - Version history
- **[Adamic Support Blog](https://adamic.tech/)** - Project announcements and releases

[⬆️ Back to Table of Contents](#-table-of-contents)

## 🚀 **Quick Links**

| Action | Command |
|--------|---------|
| **Test Everything** | `python test_runner.py --standard` |
| **Docker Quick Start** | `docker run -i --rm -v $(pwd):/workspace writenotenow/sqlite-mcp-server:latest` |
| **Install from PyPI** | `pip install mcp-server-sqlite` |
| **View Full Docs** | [docs/FULL-README.md](./docs/FULL-README.md) |
| **Report Issues** | [GitHub Issues](https://github.com/neverinfamous/sqlite-mcp-server/issues) |

[⬆️ Back to Table of Contents](#-table-of-contents)

## 📈 **Project Stats**

- **69 Tools** across 13 categories
- **2,000+ lines** of comprehensive documentation  
- **Multi-platform** support (Windows, Linux, macOS)
- **Docker images** for amd64 and arm64
- **Enterprise testing** with comprehensive validation
- **Active development** with regular updates

[⬆️ Back to Table of Contents](#-table-of-contents)
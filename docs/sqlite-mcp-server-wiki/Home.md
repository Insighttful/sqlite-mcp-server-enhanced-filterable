# SQLite MCP Server Wiki

*Last Updated: September 23, 2025 1:48 PM EST*

[![Docker Pulls](https://img.shields.io/docker/pulls/writenotenow/sqlite-mcp-server)](https://hub.docker.com/r/writenotenow/sqlite-mcp-server)
![License](https://img.shields.io/badge/license-MIT-blue)
![Version](https://img.shields.io/badge/version-2.6.0-green)
[![GitHub Stars](https://img.shields.io/github/stars/neverinfamous/sqlite-mcp-server?style=social)](https://github.com/neverinfamous/sqlite-mcp-server)

---

## 🔍 Overview

The SQLite MCP Server transforms SQLite into a powerful, AI-ready database engine. It combines standard relational operations with advanced analytics, text and vector search, geospatial capabilities, and intelligent workflow automation. By layering business intelligence tools, semantic resources, and guided prompts on top of SQLite, it enables both developers and AI assistants to interact with data more naturally and effectively.

This makes it not just a database interface, but a **workflow-aware assistant** for developers and AI systems.

---

## 📋 Wiki Navigation

### 🚀 Getting Started
- **[Quick-Start](Quick-Start)** - Installation, configuration, and first steps
- **[Core-Database-Tools](Core-Database-Tools)** - Essential CRUD operations (15 tools)

### 🎯 Core Features
- **[JSON-Helper-Tools](JSON-Helper-Tools)** - NEW v2.6.0: Complete JSON manipulation suite (6 tools)
- **[Security-and-Data-Integrity](Security-and-Data-Integrity)** - Parameter binding, JSONB, transactions
- **[Advanced-Text-Processing](Advanced-Text-Processing)** - Regex, fuzzy matching, similarity (8 tools)
- **[Statistical-Analysis](Statistical-Analysis)** - Descriptive stats, percentiles, time series (8 tools)

### 🔍 Advanced Features
- **[Full-Text-Search](Full-Text-Search)** - FTS5 implementation with BM25 ranking (3 tools)
- **[Backup-and-Restore](Backup-and-Restore)** - Enterprise-grade backup operations (5 tools)
- **[PRAGMA-Operations](PRAGMA-Operations)** - Database configuration and optimization (5 tools)
- **[Virtual-Tables](Virtual-Tables)** - R-Tree spatial indexing, CSV import/export (6 tools)
- **[Enhanced-Virtual-Tables](Enhanced-Virtual-Tables)** - Smart CSV/JSON import with schema inference (4 tools)
- **[Semantic-Vector-Search](Semantic-Vector-Search)** - AI-native embeddings and similarity search (6 tools)
- **[SpatiaLite-Geospatial](SpatiaLite-Geospatial)** - Enterprise GIS with spatial analytics (7 tools)
- **[Vector-Index-Optimization](Vector-Index-Optimization)** - ANN search with k-means clustering (4 tools)

### 🤖 Intelligence & Automation
- **[MCP-Resources-and-Prompts](MCP-Resources-and-Prompts)** - Intelligent workflow automation (7 resources + 7 prompts)

### 📚 Usage & Support
- **[Best-Practices](Best-Practices)** - Usage patterns and recommendations
- **[Troubleshooting](Troubleshooting)** - Common issues and solutions

---

## ⭐ Key Features Summary

**73 Total Tools Across 14 Categories** (enterprise-scale but modular):

- **🎯 JSON Helper Tools (6)** - NEW v2.6.0: Parameter serialization, auto-normalization, JSONB binary storage
- **📊 Core Database (15)** - Essential CRUD operations, schema management, and database administration
- **📝 Advanced Text Processing (8)** - Regex, fuzzy matching, phonetic, similarity, normalization, validation
- **📈 Statistical Analysis (8)** - Descriptive stats, percentiles, time series analysis
- **🔍 Full-Text Search (3)** - FTS5 search, indexing, and content management
- **💾 Backup & Restore (5)** - Database backup, restore, and migration tools
- **⚙️ PRAGMA Operations (5)** - Database configuration and optimization
- **📋 Virtual Tables (6)** - CSV import/export and virtual table management
- **📊 Enhanced Virtual Tables (4)** - Smart CSV/JSON import with automatic schema inference
- **🧠 Semantic/Vector Search (6)** - Embeddings and similarity search
- **🌍 Geospatial (SpatiaLite) (7)** - Spatial data analysis and operations
- **⚡ Performance Optimization (4)** - Vector indexing and ANN search optimization
- **🤖 MCP Resources (7)** - Dynamic database meta-awareness resources
- **🔒 Security & Validation (5)** - SQL injection protection and JSON validation

---

## 🚀 Quick Try

Run instantly with Docker (creates a project-local database):

```bash
docker run -i --rm \
  -v $(pwd):/workspace \
  writenotenow/sqlite-mcp-server:latest \
  --db-path /workspace/sqlite_mcp.db
```

---

## 📚 Additional Resources

- **[Testing Guide](https://github.com/neverinfamous/sqlite-mcp-server/blob/main/tests/README.md)** - Comprehensive testing documentation
- **[Contributing](https://github.com/neverinfamous/sqlite-mcp-server/blob/main/CONTRIBUTING.md)** - How to contribute to the project
- **[Security Policy](https://github.com/neverinfamous/sqlite-mcp-server/blob/main/SECURITY.md)** - Security guidelines and reporting
- **[Docker Hub](https://hub.docker.com/r/writenotenow/sqlite-mcp-server)** - Container images
- **[GitHub Releases](https://github.com/neverinfamous/sqlite-mcp-server/releases)** - Version history
- **[Adamic Support Blog](https://adamic.tech/)** - Project announcements and releases

---

*📝 **Note**: MCP Resources (7) and Prompts (7) are separate from the tool count - they provide metadata and workflow guidance but don't count toward the 73-tool limit.*

*⚠️ **Tool Count Consideration**: The server exposes 73 tools by default. MCP clients (e.g., Cursor) may warn around 80 tools and can become unstable past ~100–120. You can disable unneeded tools in client settings to slim down usage for your workflow.*

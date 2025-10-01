/**
 * SQLite MCP Server Wiki Search Worker
 * Provides public AI-powered search interface for the SQLite MCP Server documentation
 */

// Embedded HTML content
const HTML_CONTENT = `<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SQLite MCP Server Wiki Search | AI Documentation</title>
    <meta name="description" content="AI-powered search for SQLite MCP Server docs. Find answers about JSON tools, security, vector search, and 73+ database features.">
    <meta name="keywords" content="SQLite MCP, database search, AI search, vector search, JSON tools, SQL injection prevention, statistical analysis, MCP server documentation">
    <meta name="author" content="Adamic">
    <meta name="theme-color" content="#2563eb">
    
    <!-- Open Graph -->
    <meta property="og:type" content="website">
    <meta property="og:title" content="SQLite MCP Server Wiki Search">
    <meta property="og:description" content="AI-powered search for SQLite MCP Server documentation. Find answers about database operations, JSON tools, security, and more.">
    <meta property="og:url" content="https://search.adamic.tech/">
    
    <!-- Twitter Card -->
    <meta property="twitter:card" content="summary">
    <meta property="twitter:title" content="SQLite MCP Server Wiki Search">
    <meta property="twitter:description" content="AI-powered search for SQLite MCP Server documentation">
    
    <!-- Favicons -->
    <link rel="icon" type="image/png" sizes="32x32" href="https://adamic.tech/assets/images/favicons/favicon-32x32.png">
    <link rel="icon" type="image/png" sizes="16x16" href="https://adamic.tech/assets/images/favicons/favicon-16x16.png">
    <link rel="apple-touch-icon" sizes="180x180" href="https://adamic.tech/assets/images/favicons/apple-touch-icon.png">
    
    <style>
        :root { --primary-color: #2563eb; --text-color: #1f2937; --text-muted: #6b7280; --border-color: #e5e7eb; --background: #ffffff; --background-alt: #f9fafb; }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: var(--background);
            color: var(--text-color);
            min-height: 100vh;
            padding: 2rem 1rem;
        }
        .container { max-width: 900px; margin: 0 auto; width: 100%; }
        .header { text-align: center; margin-bottom: 3rem; padding-bottom: 2rem; border-bottom: 2px solid var(--border-color); }
        .header h1 { font-size: 2.5rem; margin-bottom: 0.75rem; font-weight: 700; color: var(--text-color); }
        .header p { font-size: 1.1rem; color: var(--text-muted); }
        .search-card {
            background: var(--background-alt);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 2rem;
            margin-bottom: 2rem;
        }
        #searchInput {
            width: 100%;
            padding: 1rem 1.5rem;
            font-size: 1rem;
            border: 2px solid var(--border-color);
            border-radius: 8px;
            outline: none;
            margin-bottom: 1.5rem;
            background: var(--background);
            color: var(--text-color);
        }
        #searchInput:focus { border-color: var(--primary-color); }
        .mode-toggle {
            display: flex;
            gap: 0.5rem;
            margin-bottom: 1.5rem;
            background: var(--background);
            padding: 0.5rem;
            border-radius: 8px;
            border: 1px solid var(--border-color);
        }
        .mode-btn {
            flex: 1;
            padding: 0.75rem 1rem;
            border: none;
            border-radius: 6px;
            background: transparent;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.2s;
            color: var(--text-color);
        }
        .mode-btn.active {
            background: var(--primary-color);
            color: white;
        }
        .search-btn {
            padding: 1rem 2rem;
            font-size: 1rem;
            font-weight: 600;
            color: white;
            background: var(--primary-color);
            border: none;
            border-radius: 8px;
            cursor: pointer;
            width: 100%;
            transition: all 0.2s;
        }
        .search-btn:hover:not(:disabled) {
            background: #1e40af;
            transform: translateY(-1px);
        }
        .search-btn:disabled { opacity: 0.6; cursor: not-allowed; }
        .loading { display: none; text-align: center; padding: 2rem; color: var(--text-muted); }
        .loading.show { display: block; }
        .spinner {
            border: 3px solid var(--border-color);
            border-top: 3px solid var(--primary-color);
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 0 auto 1rem;
        }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        .results { display: none; margin-top: 2rem; }
        .results.show { display: block; }
        .result-card {
            background: var(--background-alt);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 2rem;
            margin-bottom: 1.5rem;
        }
        .result-content { line-height: 1.8; color: var(--text-color); white-space: pre-wrap; }
        .error { background: #fee2e2; color: #991b1b; padding: 1rem; border-radius: 8px; border: 1px solid #fecaca; }
        .examples { background: var(--background-alt); border: 1px solid var(--border-color); border-radius: 8px; padding: 2rem; margin-bottom: 2rem; }
        .example-btn {
            display: block;
            width: 100%;
            padding: 1rem;
            margin-bottom: 0.5rem;
            text-align: left;
            background: var(--background);
            border: 1px solid var(--border-color);
            border-radius: 6px;
            cursor: pointer;
            transition: all 0.2s;
            color: var(--text-color);
            font-weight: 500;
        }
        .example-btn:hover { background: var(--background-alt); border-color: var(--primary-color); }
        .about-box {
            margin-top: 2rem;
            padding: 1.5rem;
            background: var(--background-alt);
            border-radius: 8px;
            border-left: 4px solid var(--primary-color);
            border: 1px solid var(--border-color);
            border-left: 4px solid var(--primary-color);
        }
        .about-box h3 {
            font-size: 1.1rem;
            margin-bottom: 0.75rem;
            color: var(--text-color);
        }
        .about-box p {
            margin-bottom: 0.75rem;
            line-height: 1.6;
            color: var(--text-color);
        }
        .about-box p.no-margin {
            margin-bottom: 0;
        }
        .about-box a {
            color: var(--primary-color);
            text-decoration: underline;
        }
        .about-box a:hover {
            color: #1e40af;
        }
        .social-share {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            margin: 1.5rem 0;
            padding: 1rem;
            background: var(--background-alt);
            border: 1px solid var(--border-color);
            border-radius: 8px;
        }
        .social-share-label {
            font-size: 0.875rem;
            font-weight: 500;
            color: var(--text-muted);
            margin-right: 0.5rem;
        }
        .social-btn {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 2.5rem;
            height: 2.5rem;
            border-radius: 6px;
            text-decoration: none;
            transition: all 0.2s;
            font-size: 1.1rem;
            border: 1px solid var(--border-color);
            background: var(--background);
        }
        .social-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px -2px rgb(0 0 0 / 0.1);
        }
        .social-btn.twitter { color: #1da1f2; }
        .social-btn.twitter:hover { background: #1da1f2; color: white; border-color: #1da1f2; }
        .social-btn.linkedin { color: #0077b5; }
        .social-btn.linkedin:hover { background: #0077b5; color: white; border-color: #0077b5; }
        .social-btn.reddit { color: #FF4500; }
        .social-btn.reddit:hover { background: #FF4500; color: white; border-color: #FF4500; }
        .social-btn.discord { color: #5865F2; }
        .social-btn.discord:hover { background: #5865F2; color: white; border-color: #5865F2; }
        .social-btn.copy { color: var(--text-muted); }
        .social-btn.copy:hover { background: var(--primary-color); color: white; border-color: var(--primary-color); }
        .social-btn.copied { background: #10b981; color: white; border-color: #10b981; }
        .share-success {
            font-size: 0.75rem;
            color: #10b981;
            margin-left: 0.5rem;
            opacity: 0;
            transition: opacity 0.3s;
        }
        .share-success.show { opacity: 1; }
        .footer { text-align: center; color: var(--text-muted); margin-top: 3rem; padding-top: 2rem; border-top: 1px solid var(--border-color); }
        .footer a { color: var(--text-color); text-decoration: underline; font-weight: 500; }
        .footer a:hover { color: var(--primary-color); }
        
        /* Dark mode support */
        @media (prefers-color-scheme: dark) {
            :root {
                --primary-color: #60a5fa;
                --text-color: #f9fafb;
                --text-muted: #9ca3af;
                --border-color: #374151;
                --background: #111827;
                --background-alt: #1f2937;
            }
            body { background: var(--background); color: var(--text-color); }
            .search-card { background: var(--background-alt); border-color: var(--border-color); }
            .result-card { background: var(--background-alt); border-color: var(--border-color); }
            .examples { background: var(--background-alt); border-color: var(--border-color); }
            .about-box { background: var(--background-alt); border-color: var(--border-color); border-left-color: var(--primary-color); }
            .about-box h3 { color: var(--text-color); }
            .about-box p { color: var(--text-color); }
            .about-box a { color: var(--primary-color); }
            .about-box a:hover { color: #93c5fd; }
            #searchInput { background: var(--background); color: var(--text-color); border-color: var(--border-color); }
            .example-btn { background: var(--background); border-color: var(--border-color); color: var(--text-color); }
            .example-btn:hover { background: var(--background-alt); }
            .mode-toggle { background: var(--background); border-color: var(--border-color); }
            .social-btn { background: var(--background-alt); border-color: var(--border-color); }
            .social-btn.reddit { color: #FF7B54; border-color: #FF7B54; }
            .social-btn.discord { color: #7289DA; border-color: #7289DA; }
        }
    </style>
</head>
<body>
    <div class="container">
        <header class="header">
            <h1>🔍 SQLite MCP Server Documentation Search</h1>
            <p>AI-Powered Natural Language Search for 73+ Database Tools and Features</p>
        </header>
        
        <main>
            <section class="search-card">
                <h2 style="font-size: 1.25rem; margin-bottom: 1rem; color: #1f2937;">Search the Wiki</h2>
                <input type="text" id="searchInput" placeholder="Ask anything about SQLite MCP Server..." autocomplete="off" aria-label="Search documentation">
                <div class="mode-toggle" role="group" aria-label="Search mode">
                    <button class="mode-btn active" data-mode="ai" aria-pressed="true">✨ AI-Enhanced</button>
                    <button class="mode-btn" data-mode="search" aria-pressed="false">📄 Raw Docs</button>
                </div>
                <button class="search-btn" id="searchBtn">Search Documentation</button>
            </section>
            
            <div class="loading" id="loading" aria-live="polite"><div class="spinner"></div><p>Searching the comprehensive SQLite MCP Server documentation...</p></div>
            <div class="results" id="results" aria-live="polite"></div>
            
            <section class="examples">
                <h2 style="font-size: 1.25rem; margin-bottom: 1rem;">💡 Example Queries</h2>
                <p style="margin-bottom: 1rem; color: #666;">Try these common questions to explore the SQLite MCP Server's powerful features including JSON operations, security best practices, statistical analysis, vector search, and geospatial capabilities.</p>
                <button class="example-btn" data-query="How do I use JSON helper tools for data normalization?">How do I use JSON helper tools for data normalization?</button>
                <button class="example-btn" data-query="How do I prevent SQL injection attacks?">How do I prevent SQL injection attacks with parameter binding?</button>
                <button class="example-btn" data-query="What statistical analysis tools are available?">What statistical analysis tools are available for data science?</button>
                <button class="example-btn" data-query="How do I set up vector search with embeddings?">How do I set up vector search with embeddings for AI applications?</button>
                <button class="example-btn" data-query="How do I backup and restore my database?">How do I backup and restore my database with integrity verification?</button>
                
                <div class="about-box">
                    <h3>About SQLite MCP Server</h3>
                    <p>The SQLite MCP Server is an enterprise-grade database tool that transforms SQLite into a powerful, AI-ready database engine. It provides comprehensive database operations, advanced analytics, JSON manipulation, full-text search, vector search capabilities, and geospatial operations through a unified Model Context Protocol interface.</p>
                    <p>This search interface uses Cloudflare's AutoRAG technology to provide intelligent, context-aware answers from our comprehensive wiki documentation covering all 73 specialized tools across 14 categories including statistical analysis, text processing, semantic search, and backup operations.</p>
                    <p>Whether you're performing statistical analysis, implementing security measures with parameter binding, working with JSONB binary storage, or building AI-powered applications with vector embeddings and semantic search, our documentation provides detailed guidance and code examples for every feature.</p>
                    <p class="no-margin">The server supports advanced features like FTS5 full-text search with BM25 ranking, SpatiaLite geospatial operations, virtual tables for CSV and JSON import, PRAGMA optimization tools, and comprehensive backup and restore functionality with integrity verification. Access detailed documentation for <a href="https://github.com/neverinfamous/sqlite-mcp-server/wiki/Core-Database-Tools">core database tools</a>, <a href="https://github.com/neverinfamous/sqlite-mcp-server/wiki/JSON-Helper-Tools">JSON operations</a>, and <a href="https://github.com/neverinfamous/sqlite-mcp-server/wiki/Statistical-Analysis">statistical analysis</a>.</p>
                </div>
            </section>
            
            <div class="social-share">
                <span class="social-share-label">Share this page:</span>
                <a href="#" class="social-btn twitter" data-platform="twitter" title="Share on Twitter">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
                    </svg>
                </a>
                <a href="#" class="social-btn linkedin" data-platform="linkedin" title="Share on LinkedIn">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>
                    </svg>
                </a>
                <a href="#" class="social-btn reddit" data-platform="reddit" title="Share on Reddit">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M12 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0zm5.01 4.744c.688 0 1.25.561 1.25 1.249a1.25 1.25 0 0 1-2.498.056l-2.597-.547-.8 3.747c1.824.07 3.48.632 4.674 1.488.308-.309.73-.491 1.207-.491.968 0 1.754.786 1.754 1.754 0 .716-.435 1.333-1.01 1.614a3.111 3.111 0 0 1 .042.52c0 2.694-3.13 4.87-7.004 4.87-3.874 0-7.004-2.176-7.004-4.87 0-.183.015-.366.043-.534A1.748 1.748 0 0 1 4.028 12c0-.968.786-1.754 1.754-1.754.463 0 .898.196 1.207.49 1.207-.883 2.878-1.43 4.744-1.487l.885-4.182a.342.342 0 0 1 .14-.197.35.35 0 0 1 .238-.042l2.906.617a1.214 1.214 0 0 1 1.108-.701zM9.25 12C8.561 12 8 12.562 8 13.25c0 .687.561 1.248 1.25 1.248.687 0 1.248-.561 1.248-1.249 0-.688-.561-1.249-1.249-1.249zm5.5 0c-.687 0-1.248.561-1.248 1.25 0 .687.561 1.248 1.249 1.248.688 0 1.249-.561 1.249-1.249 0-.687-.562-1.249-1.25-1.249zm-5.466 3.99a.327.327 0 0 0-.231.094.33.33 0 0 0 0 .463c.842.842 2.484.913 2.961.913.477 0 2.105-.056 2.961-.913a.361.361 0 0 0 .029-.463.33.33 0 0 0-.464 0c-.547.533-1.684.73-2.512.73-.828 0-1.979-.196-2.512-.73a.326.326 0 0 0-.232-.095z"/>
                    </svg>
                </a>
                <a href="#" class="social-btn discord" data-platform="discord" title="Share on Discord">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M20.317 4.37a19.791 19.791 0 0 0-4.885-1.515.074.074 0 0 0-.079.037c-.21.375-.444.864-.608 1.25a18.27 18.27 0 0 0-5.487 0 12.64 12.64 0 0 0-.617-1.25.077.077 0 0 0-.079-.037A19.736 19.736 0 0 0 3.677 4.37a.07.07 0 0 0-.032.027C.533 9.046-.32 13.58.099 18.057a.082.082 0 0 0 .031.057 19.9 19.9 0 0 0 5.993 3.03.078.078 0 0 0 .084-.028c.462-.63.874-1.295 1.226-1.994a.076.076 0 0 0-.041-.106 13.107 13.107 0 0 1-1.872-.892.077.077 0 0 1-.008-.128 10.2 10.2 0 0 0 .372-.292.074.074 0 0 1 .077-.01c3.928 1.793 8.18 1.793 12.062 0a.074.074 0 0 1 .078.01c.12.098.246.198.373.292a.077.077 0 0 1-.006.127 12.299 12.299 0 0 1-1.873.892.077.077 0 0 0-.041.107c.36.698.772 1.362 1.225 1.993a.076.076 0 0 0 .084.028 19.839 19.839 0 0 0 6.002-3.03.077.077 0 0 0 .032-.054c.5-5.177-.838-9.674-3.549-13.66a.061.061 0 0 0-.031-.03zM8.02 15.33c-1.183 0-2.157-1.085-2.157-2.419 0-1.333.956-2.419 2.157-2.419 1.21 0 2.176 1.096 2.157 2.42 0 1.333-.956 2.418-2.157 2.418zm7.975 0c-1.183 0-2.157-1.085-2.157-2.419 0-1.333.955-2.419 2.157-2.419 1.21 0 2.176 1.096 2.157 2.42 0 1.333-.946 2.418-2.157 2.418z"/>
                    </svg>
                </a>
                <a href="#" class="social-btn copy" data-platform="copy" title="Copy link">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect>
                        <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path>
                    </svg>
                </a>
                <span class="share-success">Copied!</span>
            </div>
        </main>
        
        <footer class="footer">
            <p>Powered by <a href="https://github.com/neverinfamous/sqlite-mcp-server" target="_blank" rel="noopener">SQLite MCP Server</a> • <a href="https://adamic.tech" target="_blank" rel="noopener">Adamic.tech</a> • <a href="https://github.com/neverinfamous/sqlite-mcp-server/wiki" target="_blank" rel="noopener">Full Documentation</a></p>
        </footer>
    </div>
    <script>
        let currentMode = 'ai';
        document.querySelectorAll('.mode-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                document.querySelectorAll('.mode-btn').forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
                currentMode = btn.dataset.mode;
            });
        });
        async function performSearch(query) {
            const loading = document.getElementById('loading');
            const results = document.getElementById('results');
            const searchBtn = document.getElementById('searchBtn');
            loading.classList.add('show');
            results.classList.remove('show');
            searchBtn.disabled = true;
            try {
                const response = await fetch('/api/search', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ query, mode: currentMode, max_results: 5 })
                });
                const data = await response.json();
                loading.classList.remove('show');
                results.classList.add('show');
                if (data.success) {
                    let content = '';
                    if (currentMode === 'ai' && data.data && data.data.response) {
                        // AI mode - show the synthesized response
                        content = '<div class="result-card">';
                        content += '<h3 style="color: #667eea; margin-bottom: 1rem;">✨ AI Answer</h3>';
                        content += '<div class="result-content" style="white-space: pre-wrap;">' + data.data.response + '</div>';
                        
                        // Show sources if available
                        if (data.data.data && data.data.data.length > 0) {
                            content += '<hr style="margin: 2rem 0; border: none; border-top: 2px solid #f0f0f0;">';
                            content += '<h4 style="color: #999; margin-bottom: 1rem;">📚 Sources:</h4>';
                            data.data.data.forEach(function(source) {
                                content += '<div style="background: #f8f9fa; padding: 1rem; border-radius: 8px; margin-bottom: 0.5rem; border-left: 4px solid #667eea;">';
                                content += '<strong>' + source.filename + '</strong> <span style="color: #999;">(Score: ' + (source.score * 100).toFixed(1) + '%)</span>';
                                content += '</div>';
                            });
                        }
                        content += '</div>';
                    } else {
                        // Raw search mode or fallback
                        content = '<div class="result-card"><div class="result-content"><pre>' + JSON.stringify(data.data, null, 2) + '</pre></div></div>';
                    }
                    results.innerHTML = content;
                } else {
                    results.innerHTML = '<div class="result-card"><div class="error">Error: ' + data.error + '</div></div>';
                }
            } catch (error) {
                loading.classList.remove('show');
                results.classList.add('show');
                results.innerHTML = '<div class="result-card"><div class="error">Error: ' + error.message + '</div></div>';
            } finally {
                searchBtn.disabled = false;
            }
        }
        document.getElementById('searchBtn').addEventListener('click', () => {
            const query = document.getElementById('searchInput').value.trim();
            if (query) performSearch(query);
        });
        document.getElementById('searchInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                const query = e.target.value.trim();
                if (query) performSearch(query);
            }
        });
        document.querySelectorAll('.example-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                const query = btn.dataset.query;
                document.getElementById('searchInput').value = query;
                performSearch(query);
            });
        });
        // Social sharing functionality
        document.querySelectorAll('.social-btn').forEach(btn => {
            btn.addEventListener('click', function(e) {
                e.preventDefault();
                const platform = this.dataset.platform;
                const url = encodeURIComponent(window.location.href);
                const title = encodeURIComponent('SQLite MCP Server Wiki Search - AI Documentation');
                const successMsg = document.querySelector('.share-success');
                
                if (platform === 'twitter') {
                    const twitterUrl = 'https://twitter.com/intent/tweet?url=' + url + '&text=' + title;
                    window.open(twitterUrl, '_blank', 'width=600,height=400');
                } else if (platform === 'linkedin') {
                    const linkedinUrl = 'https://www.linkedin.com/sharing/share-offsite/?url=' + url;
                    window.open(linkedinUrl, '_blank', 'width=600,height=400');
                } else if (platform === 'reddit') {
                    const redditUrl = 'https://www.reddit.com/submit?url=' + url + '&title=' + title;
                    window.open(redditUrl, '_blank', 'width=600,height=400');
                } else if (platform === 'discord') {
                    navigator.clipboard.writeText(window.location.href).then(() => {
                        window.open('https://discord.com/channels/@me', '_blank');
                        alert('URL copied to clipboard. Paste it in Discord to share.');
                    }).catch(() => {
                        alert('Failed to copy URL. Please copy it manually and share on Discord.');
                    });
                } else if (platform === 'copy') {
                    navigator.clipboard.writeText(window.location.href).then(() => {
                        this.classList.add('copied');
                        if (successMsg) {
                            successMsg.classList.add('show');
                        }
                        setTimeout(() => {
                            this.classList.remove('copied');
                            if (successMsg) {
                                successMsg.classList.remove('show');
                            }
                        }, 2000);
                    }).catch(() => {
                        alert('Failed to copy URL to clipboard.');
                    });
                }
            });
        });
    </script>
</body>
</html>`;

export interface Env {
	AI: Ai;
	// CORS origins you want to allow (set in wrangler.toml vars)
	ALLOWED_ORIGINS?: string;
}

interface SearchRequest {
	query: string;
	mode?: 'ai' | 'search'; // ai = AI-enhanced, search = standard vector search
	max_results?: number;
}

interface SearchResponse {
	success: boolean;
	data?: any;
	error?: string;
	mode: string;
	timestamp: string;
}

export default {
	async fetch(request: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
		// Handle CORS preflight
		if (request.method === 'OPTIONS') {
			return handleCORS(request, env);
		}

		// Handle different endpoints
		const url = new URL(request.url);
		const path = url.pathname;

		try {
			// Serve web interface at root
			if (path === '/') {
				return new Response(HTML_CONTENT, {
					headers: {
						'Content-Type': 'text/html; charset=utf-8',
					},
				});
			}

			// Health check endpoint
			if (path === '/health') {
				return jsonResponse({
					status: 'healthy',
					service: 'SQLite MCP Server Wiki Search',
					version: '1.0.0',
					endpoints: {
						search: '/api/search (POST)',
						health: '/health (GET)',
					},
					documentation: 'https://github.com/neverinfamous/sqlite-mcp-server/wiki',
				});
			}

			// Search endpoint
			if (path === '/api/search' && request.method === 'POST') {
				return await handleSearch(request, env);
			}

			// Not found
			return jsonResponse(
				{ error: 'Endpoint not found' },
				404
			);
		} catch (error) {
			console.error('Worker error:', error);
			return jsonResponse(
				{
					success: false,
					error: error instanceof Error ? error.message : 'Internal server error',
				},
				500
			);
		}
	},
};

async function handleSearch(request: Request, env: Env): Promise<Response> {
	try {
		// Parse request body
		const body = await request.json() as SearchRequest;
		
		if (!body.query || typeof body.query !== 'string') {
			return jsonResponse(
				{
					success: false,
					error: 'Query parameter is required and must be a string',
				},
				400
			);
		}

		// Validate query length
		if (body.query.length < 3) {
			return jsonResponse(
				{
					success: false,
					error: 'Query must be at least 3 characters long',
				},
				400
			);
		}

		if (body.query.length > 500) {
			return jsonResponse(
				{
					success: false,
					error: 'Query must be less than 500 characters',
				},
				400
			);
		}

		const mode = body.mode || 'ai';
		const maxResults = body.max_results || 5;

		// Call AutoRAG based on mode
		let result;
		const startTime = Date.now();

		if (mode === 'ai') {
			// AI-enhanced search with generated response
			result = await env.AI.autorag('sqlite-mcp-server-wiki').aiSearch({
				query: body.query,
				max_num_results: maxResults,
				rewrite_query: true, // Improve search accuracy
				ranking_options: {
					score_threshold: 0.3, // Filter low-quality results
				},
			});
		} else {
			// Standard vector search (returns raw chunks)
			result = await env.AI.autorag('sqlite-mcp-server-wiki').search({
				query: body.query,
				max_num_results: maxResults,
				rewrite_query: true,
				ranking_options: {
					score_threshold: 0.3,
				},
			});
		}

		const responseTime = Date.now() - startTime;

		const response: SearchResponse = {
			success: true,
			data: result,
			mode,
			timestamp: new Date().toISOString(),
		};

		// Add response time header
		return jsonResponse(response, 200, {
			'X-Response-Time': `${responseTime}ms`,
		});
	} catch (error) {
		console.error('Search error:', error);
		return jsonResponse(
			{
				success: false,
				error: error instanceof Error ? error.message : 'Search failed',
				mode: 'unknown',
				timestamp: new Date().toISOString(),
			},
			500
		);
	}
}

function handleCORS(request: Request, env: Env): Response {
	const origin = request.headers.get('Origin');
	const allowedOrigins = env.ALLOWED_ORIGINS?.split(',') || ['*'];
	
	const headers: Record<string, string> = {
		'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
		'Access-Control-Allow-Headers': 'Content-Type',
		'Access-Control-Max-Age': '86400', // 24 hours
	};

	if (allowedOrigins.includes('*') || (origin && allowedOrigins.includes(origin))) {
		headers['Access-Control-Allow-Origin'] = origin || '*';
	}

	return new Response(null, {
		status: 204,
		headers,
	});
}

function jsonResponse(data: any, status = 200, additionalHeaders?: Record<string, string>): Response {
	const headers: Record<string, string> = {
		'Content-Type': 'application/json',
		...additionalHeaders,
	};

	// Add CORS headers to all responses
	headers['Access-Control-Allow-Origin'] = '*'; // Adjust based on your needs
	headers['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS';
	headers['Access-Control-Allow-Headers'] = 'Content-Type';

	return new Response(JSON.stringify(data, null, 2), {
		status,
		headers,
	});
}


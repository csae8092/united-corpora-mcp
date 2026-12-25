# United Corpora MCP

An [MCP](https://modelcontextprotocol.io/) server that lets LLMs search the `united_corpora` [Typesense](https://typesense.org/) collection, which contains texts from several digital editions and corpora.

## Tools

| Tool | Purpose |
|---|---|
| `search_documents` | Combined keyword and semantic search, with optional project and language filters |
| `search_similar_documents` | Semantic search only |
| `get_document` | Get a single passage by its ID |
| `get_search_facets` | Count matches for a query per project and language |
| `get_facet_values` | List the valid project and language filter values |
| `get_collection_schema` | Show the fields of the collection |

## How to run

You need [uv](https://docs.astral.sh/uv/) and a running Typesense instance with the `united_corpora` collection. The connection settings (`localhost:8108` by default) and the API key are set at the top of `my_server.py`. The key needs the `documents:search` and `collections:get` permissions.

```bash
uv sync
uv run my_server.py
```

The server is then available at `http://localhost:8000/mcp`.

To change the address, set these environment variables:

| Variable | Default |
|---|---|
| `MCP_HOST` | `0.0.0.0` (all network interfaces) |
| `MCP_PORT` | `8000` |
| `MCP_PATH` | `/mcp` |

## Connect a client

For example, with Claude Code:

```bash
claude mcp add --transport http united-corpora http://localhost:8000/mcp
```

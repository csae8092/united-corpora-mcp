import os

import typesense
from fastmcp import FastMCP
from fastmcp.exceptions import ToolError

mcp = FastMCP("United Corpora")

TYPESENSE_API_KEY = "Ltg49B7PV9efxjhxKYf8ILBufUeoDwER"  # search only
TYPESENSE_TIMEOUT = "120" 
TYPESENSE_HOST = "localhost"
TYPESENSE_PORT = "8108"
TYPESENSE_PROTOCOL = "http"
client = typesense.Client(
    {
        "nodes": [
            {
                "host": TYPESENSE_HOST,
                "port": TYPESENSE_PORT,
                "protocol": TYPESENSE_PROTOCOL,
            }
        ],
        "api_key": TYPESENSE_API_KEY,
        "connection_timeout_seconds": int(TYPESENSE_TIMEOUT),
    }
)

COLLECTION = "united_corpora"
MAX_FACET_VALUES = 250  # also the maximum page size Typesense allows


@mcp.tool
def search_documents(
    query: str,
    project_id: str | None = None,
    language: str | None = None,
    limit: int = 10,
) -> dict:
    """Search corpus documents using hybrid full-text and semantic search.

    Optionally restrict results to a project or document language.
    Get the valid `project_id` and `language` values from `get_facet_values`.
    """

    filters = []

    if project_id:
        filters.append(f"project_id:={project_id}")

    if language:
        filters.append(f"doc_lang:={language}")

    params = {
        "q": query,
        "query_by": "doc_title,doc_text,embedding",
        "per_page": min(limit, 50),
        "exclude_fields": "embedding",
        "drop_tokens_threshold": 0,
    }

    if filters:
        params["filter_by"] = " && ".join(filters)

    return client.collections[COLLECTION].documents.search(params)


@mcp.tool
def search_similar_documents(
    query: str,
    limit: int = 10,
) -> dict:
    """Find documents semantically similar to a natural-language query."""

    params = {
        "q": query,
        "query_by": "embedding",
        "vector_query": f"embedding:([], k:{min(limit, 50)})",
        "per_page": min(limit, 50),
        "exclude_fields": "embedding",
    }

    return client.collections[COLLECTION].documents.search(params)


@mcp.tool
def get_document(doc_id: str, project_id: str | None = None) -> dict:
    """Retrieve a corpus document by the `doc_id` or `id` of a search result.

    A `doc_id` may occur in more than one project; pass `project_id` as well
    to say which one is meant. An `id` is always unique.
    """

    # Backticks quote the value, so special characters are matched literally.
    value = doc_id.replace("`", "")
    filter_by = f"(id:=`{value}` || doc_id:=`{value}`)"

    if project_id:
        filter_by += f" && project_id:=`{project_id.replace('`', '')}`"

    result = client.collections[COLLECTION].documents.search(
        {
            "q": "*",
            "query_by": "doc_title",
            "filter_by": filter_by,
            "exclude_fields": "embedding",
            "per_page": 10,
        }
    )
    documents = [hit["document"] for hit in result["hits"]]

    if not documents:
        raise ToolError(f"No document found with doc_id or id {doc_id!r}.")

    if len(documents) > 1:
        ids = ", ".join(document["id"] for document in documents)
        raise ToolError(f"{doc_id!r} is ambiguous, use one of these ids: {ids}")

    return documents[0]


@mcp.tool
def get_search_facets(
    query: str = "*",
) -> dict:
    """Retrieve available project and language facets."""

    params = {
        "q": query,
        "query_by": "doc_title,doc_text",
        "facet_by": "project_title,doc_lang",
        "max_facet_values": MAX_FACET_VALUES,
        "per_page": 0,
    }

    return client.collections[COLLECTION].documents.search(params)


@mcp.tool
def get_facet_values() -> dict:
    """List all valid values for project_id, project_title and doc_lang.

    Call this before filtering a search, and copy the values exactly:
    pass a `project_id` from `projects` as `project_id`, and a `doc_lang` from
    `languages` as `language` to `search_documents`. `count` is the number of
    documents. Use `project_title` to work out which project a user means.
    """

    documents = client.collections[COLLECTION].documents

    # project_id is not a facet field in the collection, so read it from one
    # document per project_title group.
    projects = []
    page = 1
    while True:
        result = documents.search(
            {
                "q": "*",
                "query_by": "doc_title",
                "group_by": "project_title",
                "group_limit": 1,
                "include_fields": "project_id,project_title",
                "per_page": MAX_FACET_VALUES,
                "page": page,
            }
        )
        groups = result["grouped_hits"]
        for group in groups:
            document = group["hits"][0]["document"]
            projects.append(
                {
                    "project_id": document["project_id"],
                    "project_title": document["project_title"],
                    "count": group["found"],
                }
            )
        if len(groups) < MAX_FACET_VALUES:
            break
        page += 1

    result = documents.search(
        {
            "q": "*",
            "query_by": "doc_title",
            "facet_by": "doc_lang",
            "max_facet_values": MAX_FACET_VALUES,
            "per_page": 0,
        }
    )
    languages = [
        {"doc_lang": item["value"], "count": item["count"]}
        for item in result["facet_counts"][0]["counts"]
    ]

    return {
        "projects": sorted(projects, key=lambda p: p["count"], reverse=True),
        "languages": languages,
    }


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host=os.environ.get("MCP_HOST", "0.0.0.0"),
        port=int(os.environ.get("MCP_PORT", "8000")),
        path=os.environ.get("MCP_PATH", "/mcp"),
    )
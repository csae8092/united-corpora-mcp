import os
from typing import Annotated

import typesense
from fastmcp import FastMCP
from fastmcp.exceptions import ToolError
from pydantic import Field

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

Limit = Annotated[
    int,
    Field(description="Number of results to return; values above 50 count as 50."),
]


@mcp.tool
def search_documents(
    query: Annotated[
        str,
        Field(
            description="Words, names or a phrase to look for, preferably in "
            "the language of the documents (mostly German)."
        ),
    ],
    project_id: Annotated[
        str | None,
        Field(
            description="Only search this project, e.g. 'schnitzlerbriefe'. "
            "Must be an exact `project_id` from `get_facet_values`, not a title."
        ),
    ] = None,
    language: Annotated[
        str | None,
        Field(
            description="Only search documents in this language, e.g. 'deu'. "
            "Must be an exact `doc_lang` from `get_facet_values`."
        ),
    ] = None,
    limit: Limit = 10,
) -> dict:
    """Search the corpora by keyword and meaning combined.

    This is the default search tool, and the only one that can be restricted
    to a project or language. Call `get_facet_values` first to get valid
    filter values.

    Each result is a passage of a longer text, not the whole text. Matches are
    in `hits`, each with a `document` containing `doc_text`, `doc_title`,
    `project_title` and `doc_url`, the link to cite as the source. `found` is
    the total number of matches.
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
    query: Annotated[
        str,
        Field(
            description="A sentence, question or text passage describing the "
            "content to find."
        ),
    ],
    limit: Limit = 10,
) -> dict:
    """Find passages with a similar meaning, even if they share no words.

    Use this for themes, paraphrases or queries in another language than the
    documents. For names, exact terms, or to filter by project or language,
    use `search_documents` instead.

    Always returns the closest passages, even if none is really relevant, so
    check `doc_text` before relying on a result. Results have the same
    structure as those of `search_documents`, but `found` depends on `limit`
    and does not say how common a topic is.
    """

    params = {
        "q": query,
        "query_by": "embedding",
        "vector_query": f"embedding:([], k:{min(limit, 50)})",
        "per_page": min(limit, 50),
        "exclude_fields": "embedding",
    }

    return client.collections[COLLECTION].documents.search(params)


@mcp.tool
def get_document(
    doc_id: Annotated[
        str,
        Field(
            description="The `id` or `doc_id` of a search result, e.g. "
            "'schnitzlertagebuch__entry__1913-09-21__00003' or "
            "'entry__1913-09-21__00003'. Prefer `id`, which is always unique."
        ),
    ],
    project_id: Annotated[
        str | None,
        Field(
            description="The project the document belongs to. Only needed if "
            "a `doc_id` occurs in more than one project."
        ),
    ] = None,
) -> dict:
    """Retrieve one passage and its metadata by the ID from a search result.

    Use this to look up a known ID, not to search. It returns a single passage
    of a longer text; the whole text is available at its `doc_url`.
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
    query: Annotated[
        str,
        Field(description="Keywords to count matches for; '*' counts everything."),
    ] = "*",
) -> dict:
    """Count the passages matching a query, per project and per language.

    Use this to see where a topic occurs before searching in detail. The
    counts are in `facet_counts`; no passages are returned. It matches keywords
    only, so totals can differ from `search_documents`.

    It returns project titles, not IDs. To get valid filter values, use
    `get_facet_values` instead.
    """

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
    """List all projects and languages that can be used as search filters.

    Call this before filtering with `search_documents`, or when the user asks
    which projects or languages are available. Use `project_title` to work out
    which project a user means, then copy the values exactly: `project_id` goes
    into `project_id`, `doc_lang` into `language`.

    `count` is the number of passages in the whole collection. For counts for
    a specific query, use `get_search_facets`.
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


@mcp.tool
def get_collection_schema() -> dict:
    """Describe the data structure of the collection: its fields and size.

    Use this for questions about how the data is organised; it is not needed
    for searching. Shows each field's name and type, and whether it supports
    faceting (`facet`) or sorting (`sort`). `embedded_from` lists the source
    fields of an automatically generated embedding. `num_documents` counts
    passages.

    For the values that can be used in filters, call `get_facet_values`.
    """

    schema = client.collections[COLLECTION].retrieve()

    fields = []
    for field in schema["fields"]:
        info = {key: field[key] for key in ("name", "type", "facet", "sort", "optional")}
        if "embed" in field:
            info["embedded_from"] = field["embed"]["from"]
        fields.append(info)

    return {
        "name": schema["name"],
        "num_documents": schema["num_documents"],
        "fields": fields,
    }


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host=os.environ.get("MCP_HOST", "0.0.0.0"),
        port=int(os.environ.get("MCP_PORT", "8000")),
        path=os.environ.get("MCP_PATH", "/mcp"),
    )
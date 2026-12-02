# Optional advanced demonstration: Cognee graph memory

**Instructor demo only.** Not needed to finish the 90-minute workshop.

Cognee supports an MCP server and graph-oriented retrieval. Run this only on a machine where Docker Desktop/Engine and enough storage are available. Download the upstream repository on demand:

```sh
git clone https://github.com/topoteretes/cognee.git
cd cognee
docker compose --profile ui --profile mcp up
```

The upstream integration documentation currently documents MCP on `http://127.0.0.1:8001/mcp` with that profile. Check ports, authentication, environment files, model downloads and containers for the exact revision you cloned. Do not assume the Cognee database automatically reuses Basic Memory's Markdown index: importing `memory/` would create a **new index and storage system**. For portability, preserve the Markdown as canonical and use Cognee as a derivative retrieval/visualization layer.

For a five-minute instructor comparison: choose two memory notes, ingest them according to the current upstream Cognee docs, query a relationship, and explain why the result is an inferred/indexed graph rather than the source document.

Reference: https://github.com/topoteretes/cognee

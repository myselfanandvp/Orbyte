# AI and RAG Architecture — Orbyte

## Design Principles

- **Structured data** must be retrieved from authoritative application data sources (Django ORM).
- **Semantic knowledge** (HR policies, project documentation, technical specifications) should use vector search.
- **Permission-aware retrieval** is a mandatory security requirement — filter by tenant/organization/department/project permissions _before_ supplying context to the LLM.
- **Untrusted documents** must be isolated from synchronous HTTP requests; inputs sanitized; traceability/auditability maintained.
- LLM, embedding, and vector-store integrations must be wrapped behind adapter interfaces; vendor SDKs never called directly from views or serializers.

## LLM Provider Abstraction

- **Status:** Not yet implemented; adapter interface planned in `apps/ai/` or `apps/knowledge/`
- **Purpose:** Support multiple LLM providers through a common interface
- **Implementation:** Abstract base class or protocol defining `generate(context, question)` method
- **Providers:** OpenAI, Anthropic, etc. — concrete implementations behind the abstraction
- **Fallback:** Mechanism to switch between providers without view-level changes

## Embedding Provider

- **Status:** Not yet implemented
- **Purpose:** Convert text chunks into vector embeddings for semantic search
- **Abstraction:** Interface defining `embed(texts) → embeddings` method
- **Configuration:** Model name, dimensions, provider API keys via environment variables

## Document Ingestion Pipeline

```text
Upload → Validation → Sanitization → Parsing → Chunking → Embedding → Vector Store → Indexing
```

### Text Extraction

- Supported formats: PDF, DOCX, TXT, other common formats planned
- Untrusted input: sanitize before processing; isolate from request cycle
- Audit trail: record upload metadata, processing status, and errors

### Chunking

- **Status:** Not yet implemented
- **Strategy:** Section-aware splitting; token-count-aware chunks; overlap between chunks for context continuity
- **Target size:** ~512-1000 tokens per chunk (configurable)
- **Metadata per chunk:** source document ID, page numbers, section path, upload timestamp, uploader

### Embedding Generation

- **Status:** Not yet implemented
- **Provider:** Abstraction layer; model converts chunk text → vector embedding
- **Dimensionality:** Configurable (e.g., 1536 for OpenAI embeddings)
- **Batch processing:** Embeddings generated in batches for efficiency

## Vector Indexing

- **Status:** Not yet implemented
- **Vector Store:** Planned; could be PostgreSQL `pgvector`, Pinecone, Weaviate, Qdrant, or Milvus
- **Index Type:** Flat inner product for small datasets; HNSW or IVF for larger datasets
- **Dimension:** Match embedding provider output dimensions
- **Multi-tenancy:** Vector keys/namespace isolated per tenant/organization

## Retrieval

```text
User query → Intent classification → Permission filter → Vector search → Reranking → Context construction → Answer generation
```

### Permission-Aware Retrieval (Mandatory Security)

1. Extract user's organization, department, and project permissions from authentication context
2. Apply filters to vector search query: `tenant_id = user_tenant_id` AND (department access OR project access)
3. Retrieve top-k results from vector store
4. **Double-filter:** Cross-reference retrieved chunk's source document ownership
5. Only then supply context to LLM

### Reranking (If Implemented)

- Re-rank initial vector results using cross-encoder or similar for improved relevance
- Apply permission filters _after_ reranking to ensure no security bypass

## Context Construction

```text
[Authoritative structured data from Django ORM] +
[Relevant document snippets from vector search, permission-filtered] +
[Citation metadata: source, section, page, upload date]
```

- Structured information (employee data, leave balances, project metadata) retrieved from Django ORM
- Semantic knowledge (HR policies, project docs) retrieved from vector store with permission filtering
- Citations displayed separately from generated prose; never `dangerouslySetInnerHTML` on LLM output
- "Verified", "Uncertain", and "Unavailable" answer categories clearly distinguished

## Answer Generation

- LLM produces natural language response with source citations
- Unsupported information never presented as verified
- Answers categorized as: Verified (authoritative data), Uncertain (insufficient evidence), Unavailable (outside scope)
- Source citations displayed as separate, identifiable references with links/references to original documents

## Citation Handling

- Each answer segment referencing external information must have a corresponding citation
- Citation format: `[Source: Document Title, Section, Upload Date]` — separate from answer text
- Citation data includes: document ID, chunk ID, relevance score, permission validation status
- Frontend renders citations in dedicated component; not inline in answer text

## Evaluation

- **Status:** Not yet implemented
- **Metrics:** Retrieval precision/recall, answer relevance, citation accuracy, permission compliance
- **Human Review:** Periodic evaluation of LLM answers with citation verification
- **Automated:** Question-answer pairs with expected sources for regression testing

## AI Security

| Threat | Mitigation |
|---|---|
| Prompt Injection | Documents treated as untrusted input; sanitize; isolate ingestion; no direct SDK calls from views |
| Data Leakage | Permission-aware retrieval at every layer; vector namespace isolation per tenant; HttpOnly JWT cookies |
| Model Hallucination | Verified category for authoritative data; citations separate from prose; "Uncertain"/"Unavailable" categories |
| Unauthorized Access | Multi-tenant isolation; permission filtering on both ORM queries and vector search; RBAC on all AI operations |
| Toxaneous Output | Output filtering; category labeling; human-in-the-loop for sensitive domains |
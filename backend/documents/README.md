# Agriculture Documents

Place your PDF files here for ingestion into the knowledge base.

## Recommended Document Types:

- Agriculture best practices guides
- Crop cultivation manuals
- Fertilizer usage guides
- Pest and disease control handbooks
- Irrigation techniques
- Soil management guides
- Government agriculture schemes documentation

## How to Add Documents:

1. Copy your PDF files to this folder
2. Run the ingestion script:
   ```bash
   cd backend
   python scripts/ingest_pdfs.py
   ```

## Sample Documents to Get Started:

You can download free agriculture PDFs from:
- Indian Council of Agricultural Research (ICAR) publications
- State agriculture department websites
- Krishi Vigyan Kendra (KVK) resources
- MANAGE (National Institute of Agricultural Extension Management)

The system will automatically extract text, chunk it, and create embeddings for semantic search.

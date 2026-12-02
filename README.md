# Knowledge Desk — Enterprise RAG Assistant

A document retrieval prototype for fictional internal company policies, designed to surface relevant passages with traceable sources.

## What the project demonstrates

- Text, Markdown and PDF ingestion with document chunking
- TF-IDF vectors and cosine-similarity retrieval
- Source references and an interactive Streamlit interface
- Optional external LLM integration for answer generation

## Technology

Python · TF-IDF · information retrieval · Streamlit · optional LLM API

## Quick start

```bash
cd enterprise-rag-assistant
python demo.py "Obergrenze Hotelübernachtungen"
python -m unittest discover -s tests -v
# Optional interface:
python -m pip install -r requirements.txt
streamlit run app.py
```

## Project status and limitations

The default demo retrieves passages without an LLM or API key. The optional external generation mode has not been live-tested. This is lexical retrieval, not a semantic embedding system; it is not production-ready. Sample policies are fictional.

## Learning roadmap

Compare lexical retrieval with semantic embeddings on an independently labeled evaluation set.

This is an AI-assisted portfolio learning project. Planned extensions are not presented as completed personal contributions. See the [contribution notes](enterprise-rag-assistant/PORTFOLIO_NOTES.md) and [full technical documentation](enterprise-rag-assistant/README.md) for details.

## Explore the source

- [Project files](enterprise-rag-assistant/)
- [Technical README](enterprise-rag-assistant/README.md)
- [Automated tests](enterprise-rag-assistant/tests/)

[GitHub portfolio](https://github.com/LevinMo)

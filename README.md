# Smart Librarian – AI cu RAG + Tool

## Descriere
Un chatbot AI care recomandă cărți în funcție de interesele utilizatorului.
Folosește:
- **ChromaDB** pentru vector store
- **SentenceTransformers** pentru embeddings (offline, fără OpenAI key)
- **Tool `get_summary_by_title`** pentru rezumat complet

## Instalare
1. Creează și activează un virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows

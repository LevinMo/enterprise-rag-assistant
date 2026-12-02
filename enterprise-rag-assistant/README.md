# Knowledge Desk | Enterprise RAG Assistant

Ein dokumentenbasierter Assistent für fiktive interne Unternehmensrichtlinien. Er durchsucht Text-, Markdown- und PDF-Dateien und liefert Quellen bis auf Seiten-/Abschnittsebene. Die Standarddemo läuft lokal ohne API-Key. Sie verwendet **TF-IDF-Sparse-Vektoren und Kosinusähnlichkeit** (keine semantischen Embeddings oder externe Vektordatenbank). Ein optionaler LLM-Modus ergänzt die Generierung und bildet damit eine einfache RAG-Architektur.

## Start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate; macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Ohne Abhängigkeiten: `python demo.py "Obergrenze Hotelübernachtungen"` (mit PDF-Dateien wird pypdf benötigt). Weitere freigegebene Dokumente können in `documents/` abgelegt werden; App anschließend neu starten. Gescannten PDFs fehlt ggf. die Textebene; OCR ist nicht implementiert.

## Optionaler LLM-Modus
Setze `LLM_ENDPOINT` (vollständige OpenAI-kompatible Chat-Completions-URL), `LLM_MODEL` und `LLM_API_KEY` als Umgebungsvariablen und aktiviere den Modus in der Oberfläche. Keine Zugangsdaten einchecken. Frage und Treffer werden an den Anbieter übertragen; nur fiktive oder freigegebene Inhalte verwenden. Der externe Modus ist eine Integration, nicht live getestet. Kosten und Datenverarbeitung hängen vom Anbieter ab.

```mermaid
flowchart LR
 A[Documents] --> B[Chunking] --> C[TF-IDF index]
 Q[Question] --> D[Cosine retrieval]
 C --> D --> E[Relevant passages and citations]
 E --> F[Optional LLM generation]
```
## Qualität und Grenzen
`python -m unittest discover -s tests -v` prüft Retrieval, Quellen und leere Treffer. Die Ähnlichkeit ist kein Konfidenzwert. Wortbasierte Suche kann Synonyme übersehen; eine LLM-Antwort kann trotz Quellen unzutreffend sein. Quellen-ID-Prüfung validiert nicht die inhaltliche Aussage. Keine produktive Zugriffskontrolle oder Prompt-Injection-Garantie. Alle Beispielrichtlinien sind erfunden.

## Eigene Erweiterung und Interview
Ersetze TF-IDF durch lokale Embeddings, evaluiere Recall@k anhand eines eigenen Fragekatalogs, ergänze einen Vergleich beider Verfahren. Erkläre Chunk-Größe, Retrieval vs. Generierung und warum ein System ohne passende Quelle lieber keine Antwort geben sollte. Siehe PORTFOLIO_NOTES.md für eigene Beiträge.

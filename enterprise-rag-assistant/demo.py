from pathlib import Path
from rag import Index, load_documents, answer
import sys
q=' '.join(sys.argv[1:]) or 'Wie hoch ist die Obergrenze für Hotelübernachtungen?'
result,refs=answer(Index(load_documents(Path(__file__).parent/'documents')),q)
print(result)
for r in refs: print(f'[{r["id"]}] {r["source"]} | {r["score"]}')

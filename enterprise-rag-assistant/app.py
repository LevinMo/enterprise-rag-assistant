import streamlit as st
from pathlib import Path
from rag import Index, load_documents, answer
st.set_page_config(page_title='Knowledge Desk',page_icon='📚',layout='wide')
st.title('Knowledge Desk · Enterprise Document Assistant')
st.caption('Portfolio-Demo mit fiktiven Richtlinien · lokale Suche mit Quellen')
folder=Path(__file__).parent/'documents'
@st.cache_resource
def get_index(): return Index(load_documents(folder))
index=get_index()
with st.sidebar:
    st.header('Wissensbasis')
    for name in sorted(p.name for p in folder.iterdir()): st.write(name)
    st.metric('Indexierte Abschnitte',len(index.chunks))
    use_llm=st.checkbox('Externe LLM-Generierung aktivieren',value=False)
    st.warning('LLM-Modus sendet Frage und ausgewählte Dokumentauszüge an den konfigurierten Anbieter. Nur freigegebene Daten verwenden.')
q=st.text_input('Deine Frage',placeholder='Wie hoch ist die Obergrenze für Hotelübernachtungen?')
if st.button('Antwort suchen',type='primary') and q.strip():
    try:
        result,refs=answer(index,q,use_llm)
        st.subheader('Antwort' if use_llm else 'Relevante Dokumentauszüge')
        st.write(result)
        for r in refs:
            with st.expander(f'[{r["id"]}] {r["source"]} · Ähnlichkeit {r["score"]:.2f}'):
                st.write(r['text'])
    except Exception as e:
        st.error(f'Anfrage fehlgeschlagen ({type(e).__name__}). Konfiguration prüfen.')

import streamlit as st
from agentic_rag_client import agentic_rag_answer
st.set_page_config(page_title='Agentic RAG (from reference)', layout='wide')
st.title('Agentic RAG — JSON → End-to-End Code')
query=st.text_input('Query', value='Provide the JSON structure for layouts in studio.json and generate a responsive Streamlit app with header, nav links, base section for \'Complimentary Flight Delay\', and footer.')
if st.button('Run'):
    with st.spinner('Running...'):
        res=agentic_rag_answer(query)
    st.subheader('Plan'); st.code(res['plan'])
    st.subheader('Generated Code'); st.code(res['code'], language='python')
    st.subheader('Retrieved Context'); st.code(res['context'])

import streamlit as st
from backend.audio_transcriber import transcribe_audio
from backend.call_chunker import chunk_transcript
from backend.call_vectorstore import build_vectorstore, get_context
from backend.sentiment_chain import analyze_sentiment
from backend.qa_scoring_chain import score_call
import tempfile

st.set_page_config(page_title="CallSage - AI Call Analyzer", layout="wide")
st.title("📞 CallSage — Customer Call Intelligence")

uploaded_file=st.file_uploader("Upload an audio file (mp3,wav)", type=["mp3", "wav"])
process=st.button("Process Call")

if uploaded_file and process:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(tmp.read())
        tmp_path=tmp.name

    st.subheader("🎧 Transcribing Audio")
    with st.spinner("Transcribing..."):
        transcription=transcribe_audio(tmp_path)
    st.text_area("Transcription", transcription, height=300)

    metedata={"source": uploaded_file.name}
    docs=chunk_transcript(transcription, metedata)
    build_vectorstore(docs)

    st.subheader("📊 Sentiment Analysis")
    with st.spinner("Analyzing sentiment..."):
        sentiment=analyze_sentiment(transcription)
    st.write(f"**Sentiment:** {sentiment}")

    st.subheader("📝 QA Scorecard")
    with st.spinner("Calculating QA score..."):
        qa_score=score_call(transcription)
    st.write(f"**QA Score:** {qa_score}")

    st.subheader("📂 Contextual Insights")
    user_query = st.text_input("Ask a question about this call")
    if user_query:
        context = get_context(user_query)
        st.write("\n---\n**Relevant Context:**\n")
        for i, c in enumerate(context):
            st.markdown(f"**Chunk {i+1}:**\n> {c}")
    
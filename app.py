import streamlit as st
from recommender import AnimeRecommender

st.set_page_config(page_title="Anime Recommender", layout="wide")

@st.cache_resource
def load_recommender():
    return AnimeRecommender()

recommender = load_recommender()

st.title("🎌 Anime Recommender System")

query = st.text_input(
    "Describe what kind of anime you want",
    placeholder="Light-hearted school anime with comedy"
)

if query:
    with st.spinner("Finding recommendations..."):
        result = recommender.recommend(query)
        st.markdown("### 🎯 Recommendations")
        st.write(result)

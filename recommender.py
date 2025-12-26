from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from config import GROQ_API_KEY, MODEL_NAME

prompt = PromptTemplate(
    template="""
    You are an expert Anime recommender. Please recommend 3 best Anime movies
    based on user preference. For each movie you recommend, please give the following details.
    1. Title 
    2. Short summary of the movie plot
    3. How and why it matches the user preference.
    context:
    {context}

    Question:
    {question}

    """,

    input_variables=["context", "question"]

)

class AnimeRecommender:
    def __init__(self, persist_directory="chroma_db"):
        embeddings=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        vectore_store=Chroma(persist_directory=persist_directory, embedding_function=embeddings)
        llm=ChatGroq(api_key=GROQ_API_KEY, model_name=MODEL_NAME, temperature=0)
        self.qa=RetrievalQA.from_chain_type(
            llm=llm,
            retriever=vectore_store.as_retriever(),
            chain_type_kwargs={"prompt": prompt}
        )

    def recommend(self, query : str) -> str:
        return self.qa.run(query)
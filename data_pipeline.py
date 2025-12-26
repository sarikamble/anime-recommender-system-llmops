import pandas as pd
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings
from utils import logger


def build_vector_store(
    input_csv="data/anime_with_synopsis.csv",
    processed_csv="data/processed.csv",
    persist_dir="chroma_db"
):
    logger.info("Loading and processing data")

    df = pd.read_csv(input_csv).dropna()
    df["combined_info"] = (
        "Title: " + df["Name"] +
        " Overview: " + df["synopsis"] +
        " Genres: " + df["Genres"]
    )
    df[["combined_info"]].to_csv(processed_csv, index=False)

    loader = CSVLoader(file_path=processed_csv)
    docs = loader.load()

    splitter = CharacterTextSplitter(chunk_size=1000)
    texts = splitter.split_documents(docs)

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    db = Chroma.from_documents(
        texts,
        embeddings,
        persist_directory=persist_dir
    )
    db.persist()

    logger.info("Vector store built successfully")

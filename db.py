import os
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# 論文PDFが格納されているフォルダ
PDFS_PATH = "./papers/"
# ベクトルデータベースの保存先
DB_PATH = "./faiss_db"

def build_database():
    print("データベースの構築を開始します...")

    # フォルダ内のPDFを全て読み込む
    documents = []
    for file in os.listdir(PDFS_PATH):
        if file.endswith('.pdf'):
            pdf_path = os.path.join(PDFS_PATH, file)
            loader = PyPDFLoader(pdf_path)
            documents.extend(loader.load())
    print(f"PDFの読み込みが完了しました。合計{len(documents)}ページです。")

    # テキストをチャンクに分割
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    texts = text_splitter.split_documents(documents)
    print(f"テキストの分割が完了しました。合計{len(texts)}チャンクです。")

    # Embeddingモデルの準備 (オープンソースモデルを使用)
    # 日本語に対応したモデルを指定します
    embeddings = HuggingFaceEmbeddings(model_name="intfloat/multilingual-e5-large")

    # FAISSベクトルデータベースの構築と保存
    db = FAISS.from_documents(texts, embeddings)
    db.save_local(DB_PATH)
    print(f"データベースの構築が完了し、'{DB_PATH}'に保存されました。")


if __name__ == "__main__":
    build_database()
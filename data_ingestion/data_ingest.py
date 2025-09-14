from langchain_astradb import AstraDBVectorStore
from dotenv import load_dotenv
import os
import pandas as pd
from data_transform import data_converter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
load_dotenv()
GROQ_API_KEY=os.getenv("GROQ_API_KEY")
ASTRA_DB_API_ENDPOINT=os.getenv("ASTRA_DB_API_ENDPOINT")
ASTRA_DB_KEYSPACE=os.getenv("ASTRA_DB_KEYSPACE")
ASTRA_DB_APPLICATION_TOKEN=os.getenv("ASTRA_DB_APPLICATION_TOKEN")

os.environ["GROQ_API_KEY"]=GROQ_API_KEY
GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")
os.environ["GOOGLE_API_KEY"]=GOOGLE_API_KEY
os.environ["ASTRA_DB_API_ENDPOINT"]=ASTRA_DB_API_ENDPOINT
os.environ["ASTRA_DB_KEYSPACE"]=ASTRA_DB_KEYSPACE
os.environ["ASTRA_DB_APPLICATION_TOKEN"]=ASTRA_DB_APPLICATION_TOKEN


class ingest_data:
    def __init__(self):
        self.embeddings=GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
        self.data_converter=data_converter()
    def data_ingestion(self,status):
        vstore=AstraDBVectorStore(
            embedding=self.embeddings,
            collection_name="customer_support",
            api_endpoint=ASTRA_DB_API_ENDPOINT,
            token=ASTRA_DB_APPLICATION_TOKEN,
            namespace=ASTRA_DB_KEYSPACE
            
        )
        storage=status
        if storage == None:
            docs=self.data_converter.data_transform()
            insertes_id=vstore.add_documents(docs)
            print(insertes_id)
        else:
            return vstore
        return vstore,insertes_id
            
ingest=ingest_data()
vstore=ingest.data_ingestion(status=1)
result=vstore.similarity_search("what is low budget headphone")
for res in result:
    print(res)
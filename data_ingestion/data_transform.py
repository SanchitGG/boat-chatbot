import pandas as pd
import langchain_core
from langchain_core.documents import Document


class data_converter:
    def __init__(self):
        self.data=pd.read_csv(r".\data\flipkart_product_review.csv")
        print(self.data.head())
    def data_transform(self):
        required_colums=list(self.data.columns[1:])
        product_list=[]
        #print(required_colums)
        for _,row in self.data.iterrows():
            object={
                "product_name": row['product_title'],
                "product_rating": row['rating'],
                "product_summary": row['summary'],
                "product_review": row['review']
            }
            product_list.append(object)
            
            
        documents = []
        for entry in product_list:
            metadata = {
                "product_name": entry["product_name"],
                "product_rating": entry["product_rating"],
                "product_summary": entry["product_summary"]
            }
            doc = Document(page_content=entry["product_review"], metadata=metadata)
            documents.append(doc)

        print(f"Transformed {len(documents)} documents.")
        print(documents[0])
        return documents
            

data=data_converter()
data.data_transform()

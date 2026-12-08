from sentence_transformers import SentenceTransformer
import chromadb
def save_to_db(DataPoints_docs,BranchInfo_docs,StudentInfo_docs,AdministrationFaculty_docs,FeeStructure_docs,SalaryInfo_docs,collections_des):
    client = chromadb.PersistentClient(path='chroma_db')
    collection1 = client.create_collection(name = 'University_DataPoints')
    collection2 = client.create_collection(name = 'University_BranchInfo')
    collection3 = client.create_collection(name = 'University_StudentInfo')
    collection4 = client.create_collection(name = 'University_AdministrationFaculty')
    collection5 = client.create_collection(name = 'University_FeeStructure')
    collection6 = client.create_collection(name = 'University_SalaryInfo')
    save_to_collection(collection1,DataPoints_docs)
    save_to_collection(collection2,BranchInfo_docs)
    save_to_collection(collection3,StudentInfo_docs)
    save_to_collection(collection4,AdministrationFaculty_docs)
    save_to_collection(collection5,FeeStructure_docs)
    save_to_collection(collection6,SalaryInfo_docs)
    collection_embedding = client.create_collection(name='Collection_Description')
    for i,collection_des in enumerate(collections_des):
        collection_embedding.add(
            ids = [f'doc-{i}'],
            documents=[collection_des[f'collection{i+1} description']],
            embeddings=[collection_des['Embedding']]
        )
    return collection1,collection2,collection3,collection4,collection5,collection6,collections_des

def save_to_collection(collection,docs):
    for i,doc in enumerate(docs):
        collection.add(
            ids = [f'doc-{i}'],
            documents=[doc['Text']],
            metadatas=[doc['Metadata']],
            embeddings=[doc['Embedding']]
        )
    return collection

def embedding(collections_des,DataPoints_docs,BranchInfo_docs,StudentInfo_docs,AdministrationFaculty_docs,FeeStructure_docs,SalaryInfo_docs):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    for i,collection_des in enumerate(collections_des):
            collection_des['Embedding'] = model.encode(collection_des[f'collection{i+1} description'])
    for doc in DataPoints_docs:
        doc['Embedding'] = model.encode(doc['Text'])
    for doc in BranchInfo_docs:
        doc['Embedding'] = model.encode(doc['Text'])
    for doc in StudentInfo_docs:
        doc['Embedding'] = model.encode(doc['Text'])
    for doc in AdministrationFaculty_docs:
        doc['Embedding'] = model.encode(doc['Text'])
    for doc in FeeStructure_docs:
        doc['Embedding'] = model.encode(doc['Text'])
    for doc in SalaryInfo_docs:
        doc['Embedding'] = model.encode(doc['Text'])
    return DataPoints_docs,BranchInfo_docs,StudentInfo_docs,AdministrationFaculty_docs,FeeStructure_docs,SalaryInfo_docs,collections_des   


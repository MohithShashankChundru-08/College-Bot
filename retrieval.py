import re
import chromadb
from sentence_transformers import SentenceTransformer
#loads the collection from Vector db
def loading_collection():
    client = chromadb.PersistentClient(path='chroma_db')
    collection = client.get_collection(name='Collection_Description')
    return client,collection
# loads the modal
def load_embedding_model():
    model = SentenceTransformer('all-MiniLM-L6-v2')
    return model
#similarity search
def content_generation(indexes,collection_map,ids,question_embedding,client):
    for i in indexes:
        collection_name = collection_map[ids[i]]
        final_collection = client.get_collection(name=collection_name)
        result2 = final_collection.query(query_embeddings=[question_embedding],n_results=10)
        dist=result2['distances'][0]
        count = 0
        for i in dist:
            if i<=1.08:
                count+=1
        if count == 0:
             count = 1
        result3 = final_collection.query(query_embeddings=[question_embedding],n_results=count)
        doc = result3['documents'][0][0]
        meta = result3['metadatas'][0][0]
        
    return doc,meta
#takes the question and returns column name and the matched value of that column
def group_by_column(question,patterns,keywords):
    for column, pattern in patterns.items():
        m = re.search(pattern, question, re.I if column == "Branch name" else 0)
        if m:
            return column,m.group()
    for column, word in keywords.items():
        if word in question.lower():
            return column,word
    return None,None
# returns the exact matching result
def exact_match(question,column_name,value,model,collection_map,client,collection):
    question_embedding = model.encode(question)
    result1 = collection.query(query_embeddings=[question_embedding],n_results=6)
    distances = result1['distances'][0]
    indexes = []
    ids = result1['ids'][0]
    for i in range(6):
        if distances[i]<=1.2:
            indexes.append(i)
    if not indexes:
        indexes.append(0)
    for i in indexes:
        collection_name = collection_map[ids[i]]
        final_collection = client.get_collection(name=collection_name)
    if column_name == None and value == None:
        return None
    result = final_collection.get(where={f'{column_name}': f'{value}'})
    return result

patterns = {
        "Branch Name":            r"Computer Science Engineering|Artificial Intelligence|Data Science|Cyber Security|Information Technology|Electronics and Communication|Electrical Engineering|Mechanical Engineering|Civil Engineering|Biotechnology|Chemical Engineering|Aerospace Engineering",
        "Branch Code":            r"\b(CSE|AI|DS|CS|IT|ECE|EEE|ME|CE|BT|CH|AE)\b",
        "Student ID":             r"\bSTU\d{6}\b",
        "University Roll Number": r"\bVITAP\d{8}\b",
        "Admission Number":       r"\bADM\d{5}\b",
        "Employee ID":            r"\bEMP\d{5}\b",
        "Reporting Manager":      r"\bEMP\d{3}\b",
        "Academic Year":          r"\b202[0-4]\b",
    }

keywords = {
        "HOD Name":      "hod",
        "Subject":       "subject",
        "Designation":   "designation",
        "First Name":    "first name",
        "Last Name":     "last name",
        "Employee Name": "employee name",
    }

# model = load_embedding_model()
# collection_map={
#                 'doc-0':'University_DataPoints',
#                 'doc-1':'University_BranchInfo',
#                 'doc-2':'University_StudentInfo',
#                 'doc-3':'University_AdministrationFaculty',
#                 'doc-4':'University_FeeStructure',
#                 'doc-5':'University_SalaryInfo'
#                 }
# client,collection = loading_collection()






# while True:
#         question  = input('Enter here: ')
#         if question in ['exit']:
#             break
#         column_name,value = group_by_column(question,patterns,keywords)
#         result = exact_match(question,column_name,value,model,collection_map,client,collection)
#         document = result['documents']
#         metadata = result['metadatas']
#         # print(result)
#         try:
#             print(document[0])
#             print(metadata[0])
#         except:
#             continue
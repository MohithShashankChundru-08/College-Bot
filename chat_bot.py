import chromadb
import string
import analytical as an
import retrieval as re
from sentence_transformers import SentenceTransformer
import pandas as pd
import json
import math
from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()
Secret_Key = os.getenv('MY_KEY')
branch_map={'CSE':'Computer Science Engineering',
            'AI':'Artificial Intelligence',
            'DS':'Data Science',
            'CS':'Cyber Security',
            'IT':'Information Technology',
            'ECE':'Electronics and Communication',
            'EEE':'Electrical Engineering',
            'ME':'Mechanical Engineering',
            'CE':'Civil Engineering',
            'BT':'Biotechnology',
            'CH':'Chemical Engineering',
            'AE':'Aerospace Engineering'
            }

def loading_collection():
    client = chromadb.PersistentClient(path='chroma_db')
    collection = client.get_collection(name='Collection_Description')
    return client,collection


def normalize_question(question_byuser,branch_map):
    question_list = question_byuser.split()
    updated_question=[]
    for i in question_list:
            clean_word = i.strip(string.punctuation)
            if clean_word in ['CSE','AI','DS','CS','IT','ECE','EEE','ME','CE','BT','CH','AE']:
                    updated_question.append(branch_map[clean_word])
            else:
                    updated_question.append(i)
    question = ' '.join(updated_question)
    return question

def route_question(question):
    rules = """
You are a question classifier for a university data system.
Classify the given question into exactly one of these four categories:
1. retrieval
- The question asks for a specific fact that already exists in a single record.
- No calculation, No counting, No averaging, or NO aggregation is needed.
- Examples: Who is the HOD of CSE? What is the email of a faculty? What is the CGPA of student STU000123? what is the fee for CSE in 2024?
2. analytical
- The question requires calculation, counting, averaging, summing, or aggregation over multiple records.
- It does not ask for details of one specific named person.
- keywords:  "how many", "number of", "count of", "total number", "how much", "average", "avg", "mean","highest", "lowest", "maximum", "minimum", "max", "min","total", "sum of"
- Examples: How many students have CGPA above 8? What is the highest package of ECE? What is the average package of CSE? Which branch has the highest average package? What is the total number of students in the university?
3. hybrid
- The question needs both lookup of specific records and calculation on those records.
- It combines a filter (branch, company, batch, etc.) with an analytical operation.
- Examples: Which branch has the highest package and who is its HOD?
4. none
- The question is not related to the university data at all.
- Examples: Who won IPL in 2025? What is the capital of India?
Rules:
- Return only one word: retrieval, analytical, hybrid, or none
- Do not explain
- Do not add any extra text
"""

    prompt = f"""
Classify the following question:
Question: {question}
Category:
"""
    api = genai.Client(api_key=Secret_Key)
    result = api.models.generate_content(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        temperature=0,
    ),
    contents=(rules,prompt)
    )
    return result.text

#gives a structure to document and metadata.
def structure_data(data,meta):
    dict = {}
    lines = data.strip().splitlines()
    for line in lines:
        if ':' in line:
            key,value = line.split(':',1)
            dict[key.strip()] = value.strip()
    for key in dict:
        meta.pop(key, None)
    cleanned_data = '|'.join(f'{i}:{j}' for i,j in dict.items())
    cleanned_meta = '|'.join(f'{i}:{j}' for i,j in meta.items())
    return cleanned_data,cleanned_meta

def prompt_generation(route,model,question,client,collection,all_sheets):
    collection_map={
            'doc-0':'University_DataPoints',
            'doc-1':'University_BranchInfo',
            'doc-2':'University_StudentInfo',
            'doc-3':'University_AdministrationFaculty',
            'doc-4':'University_FeeStructure',
            'doc-5':'University_SalaryInfo'
            }
    if route == 'retrieval':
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
        patterns = re.patterns
        keywords = re.keywords
        column_name,value = re.group_by_column(question,patterns,keywords)
        response = re.exact_match(question,column_name,value,model,collection_map,client,collection)
        try:
            if response['documents']:
                documents = response['documents'][0]
                metadatas_dict = response['metadatas'][0]
                cleanned_documents, cleanned_metadatas = structure_data(documents, metadatas_dict)
                all_context = f'''
Document: {cleanned_documents}
Metadata: {cleanned_metadatas}
'''
        except TypeError:
            print('the system selected wrong method, try adding analytical at the end of the question like (analytical)')
                    
        if not response['documents'] or (response['documents'] and not cleanned_documents):
            doc,meta = re.content_generation(indexes,collection_map,ids,question_embedding,client)
            cleanned_docu, cleanned_meta = structure_data(doc, meta)
            all_context = f'''
Document: {cleanned_docu}
Metadata: {cleanned_meta}
'''
        
        rules = """You answer questions using ONLY the provided Context.
1. Never invent or assume information not present in Context.
2. Each RECORD in Context is a separate source — never mix values across records.
3. If records span multiple academic years, state the year next to each value.
4. For a breakdown question, list every relevant field found in Context — don't collapse to one number.
5. Ignore any part of Context not relevant to the Question.
6. If the needed information is missing, reply exactly: "I could not find that information in the provided university data."
7. Answer in 1-3 sentences. No preamble, no "Based on the context...".
"""

        prompt = f"""Context: {all_context}
Question: {question}
Answer:
"""
        return prompt,rules
    elif route == 'analytical':
        details_json = an.create_analysis_plan(question)
        details_json = json.loads(details_json)
        if details_json.get('condition'):
             if details_json['condition']['value'] in branch_map.keys():
                 details_json['condition']['value'] = branch_map[details_json['condition']['value']]
        print('new details_json:',details_json)
        status,details = an.validate_plan(details_json,all_sheets)
        result = an.execute_analysis(status,details,all_sheets)
        operation = details['operation']
        if math.isnan(result):
            answer = 'No matching records found.'
            return answer
        if operation == 'count':
            answer = f"There are {result} with the requested condition."
        elif operation == 'average':
            answer = f"The average value is {result}."
        elif operation == 'max':
            answer = f"The maximum value is {result}."
        elif operation == 'min':
            answer = f"The minimum value is {result}."
        elif operation == 'sum':
            answer = f"The total value is {result}."
        else:
            answer = f"No record found"
        return answer
    elif route == 'hybrid':
        details_json = an.create_analysis_plan(question)
        status,details = an.validate_plan(details_json,all_sheets)
        analytical = an.execute_analysis(status,details,all_sheets)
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
        patterns = re.patterns
        keywords = re.keywords
        column_name,value = re.group_by_column(question,patterns,keywords)
        response = re.exact_match(question,column_name,value,model,collection_map,client,collection)
        if response['documents']:
            documents = response['documents'][0]
            metadatas_dict = response['metadatas'][0]
            cleanned_documents, cleanned_metadatas = structure_data(documents, metadatas_dict)
            retrieval = f'''
Document: {cleanned_documents}
Metadata: {cleanned_metadatas}
'''
        if not response['documents'] or (response['documents'] and not cleanned_documents):
            doc,meta = re.content_generation(indexes,collection_map,ids,question_embedding,client)
            cleanned_docu, cleanned_meta = structure_data(doc, meta)
            retrieval = f'''
Document: {cleanned_docu}
Metadata: {cleanned_meta}
'''
        
        rules = """You answer questions using the Retrieved records and Computed value together.
1. Never invent or assume information not present in the inputs.
2. Each RECORD in Retrieved records is a separate source — never mix values across records.
3. If records span multiple academic years, state the year next to each value.
4. For a breakdown question, list every relevant field found — don't collapse to one number.
5. Ignore any part of the inputs not relevant to the Question.
6. If the needed information is missing, reply exactly: "I could not find that information in the provided university data."
7. Use the Computed value exactly as given — never recalculate or modify it.
8. Never mention "model", "computed", or "calculated" — state it as direct fact. If it's a package or salary figure, append "lakhs" (or "LPA" if annual).
9. Answer in 1-3 sentences. No preamble.
"""

        prompt = f"""Retrieved records: {retrieval}
Computed value: {analytical}
Question: {question}
Answer:
"""
        return prompt,rules
    elif route == 'none':
        answer = "The given question is not related to the university data." 
        return answer

def run_chatbot(question,model,client,collection,all_sheets):
        route = route_question(question)
        print('router:',route)
        if route in ['retrieval','hybrid']:
                prompt,rules = prompt_generation(route,model,question,client,collection,all_sheets)
                api = genai.Client(api_key= Secret_Key)
                result = api.models.generate_content(
                    model="gemini-3.5-flash",
                    config=types.GenerateContentConfig(
                        temperature=0,
                    ),
                    contents=(rules,prompt)
                )
                return result.text
        elif route in ['analytical','none']:
              answer = prompt_generation(route,model,question,client,collection,all_sheets)
              return answer

def load_embedding_model():
    model = SentenceTransformer('all-MiniLM-L6-v2')
    return model

if __name__ =='__main__':
      model = load_embedding_model()
      client,collection = loading_collection()
      file = r'C:\Users\admin\Documents\CollegeBot\data\datapoints.xlsx'
      all_sheets = pd.read_excel(file,sheet_name=None)
      while True:
            question = input('Enter here: ')
            if question.lower() in ['exit']:
                break
            result = run_chatbot(question,model,client,collection,all_sheets)
            print(result)
import unicodedata
from bs4 import BeautifulSoup
from datetime import datetime
import pandas as pd
def preprocess(text):
    text = BeautifulSoup(text,'html.parser').get_text()
    text = unicodedata.normalize('NFKC',text)
    return text

def chunking(text,chunk_size=300,overlap=50):
    chunks = []
    size = chunk_size - overlap
    for i in range(0,len(text),size):
        chunks.append(text[i:i+chunk_size])

    return chunks

def sanitize_metadata(metadata):
    sanitized = {}
    for key, value in metadata.items():
        if pd.isna(value):
            sanitized[key] = ""
        elif isinstance(value, (pd.Timestamp, datetime)):
            sanitized[key] = str(value)
        else:
            sanitized[key] = value
    return sanitized

def process(text, metadata,docs):
    text = preprocess(text)
    docs.append({
            'Text':text,
            'Metadata':metadata
        })
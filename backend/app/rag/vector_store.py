import chromadb

client = chromadb.PersistentClient(path="db")

collection = client.get_or_create_collection("oncology_reports")

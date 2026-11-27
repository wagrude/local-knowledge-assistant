import ollama

response = ollama.embed(
    model="nomic-embed-text",
    input="Operating systems manage processes and memory."
)

embedding = response["embeddings"][0]

print("Embedding generated successfully!")
print("Dimensions:", len(embedding))
print("First 5 values:", embedding[:5])

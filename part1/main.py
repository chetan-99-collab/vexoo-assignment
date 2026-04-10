from .ingestion import DocumentIngestion
import os

if __name__ == "__main__":
    # Correct absolute path handling
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(base_dir, "data", "sample.txt")

    with open(file_path, "r", encoding="utf-8") as f:
        doc = f.read()

    system = DocumentIngestion()
    system.ingest(doc)

    print("✅ Document processed successfully!\n")

    while True:
        query = input("Enter your query (or 'exit'): ")

        if query.lower() == "exit":
            break

        result = system.query(query)

        print("\n🔍 Best Matches:\n")
        print(result)
        print("\n" + "="*50 + "\n")
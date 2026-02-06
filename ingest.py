import os
from app.services.knowledge_base import KnowledgeBase
from dotenv import load_dotenv

# Load your API key from the .env file
load_dotenv()

def run_ingestion():
    # 1. Initialize the Knowledge Base
    kb = KnowledgeBase()

    # 2. Define our subject folders
    base_dir = "knowledge_base"
    math_folder = os.path.join(base_dir, "math")
    bio_folder = os.path.join(base_dir, "biology")

    # 3. Ensure the folders exist so the code doesn't crash
    for folder in [math_folder, bio_folder]:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"📁 Created folder: {folder}")

    print("\n🚀 Starting KICD Content Ingestion...")

    # 4. Process Mathematics (Your current focus)
    print("--- Processing Mathematics ---")
    kb.ingest_notes(math_folder, "math")

    # 5. Process Biology (This will just skip if the folder is empty)
    print("\n--- Processing Biology ---")
    kb.ingest_notes(bio_folder, "biology")

    print("\n🎉 StudySpark Knowledge Update Complete!")
    print("You can now run 'uvicorn main:app --reload' to start chatting with your notes.")

if __name__ == "__main__":
    run_ingestion()
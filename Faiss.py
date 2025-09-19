"""
Library Builder for the Document Query Tool

This script processes PDF files from a source folder, chunks their content,
creates vector embeddings, and builds a FAISS index for efficient searching.
The output is a knowledge base (or 'library') that the main chat application
can use to answer questions.
"""

import json
import time
from pathlib import Path
from typing import List, Dict, Any
import re

# --- Third-party Libraries ---
import fitz  # PyMuPDF
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from langchain.text_splitter import RecursiveCharacterTextSplitter


class Settings:
    """Holds all configurable settings for the library builder."""
    SOURCE_DIRECTORY: Path = Path("source_documents")  # Folder containing PDFs
    OUTPUT_DIRECTORY: Path = Path("knowledge_bases")    # Where to save the libraries
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 150
    EMBEDDING_MODEL_NAME: str = 'all-MiniLM-L6-v2'


class LibraryBuilder:
    """Encapsulates the logic for building a document library."""

    def __init__(self, settings: Settings):
        self.settings = settings
        self.embedding_model = SentenceTransformer(self.settings.EMBEDDING_MODEL_NAME)
        # Ensure the output directory exists
        self.settings.OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)

    def _find_pdf_files(self) -> List[Path]:
        """Finds all PDF files in the source directory."""
        return list(self.settings.SOURCE_DIRECTORY.glob("*.pdf"))

    def _extract_text_from_pdf(self, pdf_path: Path) -> str:
        """Extracts all text content from a single PDF file."""
        try:
            with fitz.open(pdf_path) as doc:
                return "".join(page.get_text() for page in doc)
        except Exception as e:
            print(f"  -> ⚠️  Could not extract text from {pdf_path.name}: {e}")
            return ""

    def _chunk_text(self, text: str) -> List[str]:
        """Splits a long text into smaller, manageable chunks."""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.settings.CHUNK_SIZE,
            chunk_overlap=self.settings.CHUNK_OVERLAP,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        return text_splitter.split_text(text)

    def build(self, library_name: str):
        """Main method to build a complete document library."""
        print("-" * 50)
        print(f"Starting library build: '{library_name}'")
        
        pdf_files = self._find_pdf_files()
        if not pdf_files:
            print(f"❌ No PDF files found in '{self.settings.SOURCE_DIRECTORY}'. Please add your documents and try again.")
            return

        print(f"Found {len(pdf_files)} PDF files. Processing...")

        all_chunks_with_metadata = []
        for pdf_path in pdf_files:
            print(f"  -> Processing '{pdf_path.name}'...")
            document_text = self._extract_text_from_pdf(pdf_path)
            if not document_text:
                continue
            
            chunks = self._chunk_text(document_text)
            for chunk in chunks:
                all_chunks_with_metadata.append({'source': pdf_path.name, 'content': chunk})
        
        if not all_chunks_with_metadata:
            print("❌ No text could be extracted from any PDFs. Library build failed.")
            return

        print(f"\nTotal text chunks created: {len(all_chunks_with_metadata)}")

        # Isolate just the content for embedding
        all_content = [item['content'] for item in all_chunks_with_metadata]

        print(f"Embedding all text chunks using '{self.settings.EMBEDDING_MODEL_NAME}'...")
        start_time = time.time()
        all_embeddings = self.embedding_model.encode(
            all_content, convert_to_numpy=True, show_progress_bar=True
        )
        end_time = time.time()
        print(f"Embedding completed in {end_time - start_time:.2f} seconds.")

        # Build and save the FAISS index
        embedding_dimension = all_embeddings.shape[1]
        index = faiss.IndexFlatL2(embedding_dimension)
        index.add(np.array(all_embeddings).astype('float32'))
        
        index_path = self.settings.OUTPUT_DIRECTORY / f"{library_name}_faiss.bin"
        faiss.write_index(index, str(index_path))
        
        # Save the associated metadata
        docs_path = self.settings.OUTPUT_DIRECTORY / f"{library_name}_docs.json"
        with open(docs_path, 'w', encoding='utf-8') as f:
            json.dump(all_chunks_with_metadata, f, indent=4)
        
        print("\n" + "=" * 50)
        print("✅ Success! Your document library has been built.")
        print(f"   Library Name: {library_name}")
        print(f"   Index File -> {index_path}")
        print(f"   Docs File  -> {docs_path}")
        print("=" * 50)


def main():
    """Main execution function."""
    if not Settings.SOURCE_DIRECTORY.is_dir():
        print(f"Error: The source directory '{Settings.SOURCE_DIRECTORY}' was not found.")
        print("Please create it and add your PDF files.")
        return

    settings = Settings()
    builder = LibraryBuilder(settings)
    
    library_name = input("Please enter a name for your new document library: ").strip()
    if not library_name:
        print("Error: Library name cannot be empty.")
        return
        
    # Sanitize the name to be filesystem-friendly
    sanitized_name = re.sub(r'[\s\\/*?:"<>|]', "_", library_name).lower()

    builder.build(sanitized_name)


if __name__ == "__main__":
    main()
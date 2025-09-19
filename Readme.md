# Local Knowledge Bot

A simple yet powerful tool to chat with your PDF documents locally. This application runs entirely on your machine, ensuring your data remains private. It uses a local Large Language Model (LLM) combined with a vector index to provide answers based on the content of your documents.

### ✨ Features

-   **100% Local & Private:** Your documents and conversations never leave your computer.
-   **Document-Aware Answers:** The model uses Retrieval-Augmented Generation (RAG) to base its answers on the actual content of your PDFs.
-   **Simple Setup:** Easily create new "knowledge bases" from a folder of PDFs.
-   **Conversation History:** Remembers past questions for each knowledge base to save time.

### ⚙️ How It Works

The project follows a standard RAG pipeline:
1.  **Build Library:** The `Ask_llama with RAG.py` script extracts text from your PDFs, splits it into manageable chunks, and uses an embedding model to convert them into vectors.
2.  **Index:** These vectors are stored in a FAISS index for efficient similarity searching.
3.  **Chat:** When you ask a question in the `Ask_llama with RAG.py`, it finds the most relevant chunks from the index, combines them with your question into an "augmented prompt," and feeds it to the local LLM to generate a context-aware answer.

### 🚀 Getting Started

#### Prerequisites

-   Python 3.8+
-   A local LLM in GGUF or a similar format compatible with `transformers`. This project was tested with a Llama-family model.

#### Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/PrayashLimbu/GEN.git](https://github.com/PrayashLimbu/GEN.git)
    cd local-knowledge-bot
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Model Path:**
    Open `src/app.py` and update the `LOCAL_LLM_PATH` variable to point to the directory of your downloaded language model.

### 📖 Usage

1.  **Add Documents:**
    Place all the PDF files you want to query into the `source_documents/` folder.

2.  **Build Your Knowledge Base:**
    Run the `build_library.py` script from the **root directory** of the project. This will process the PDFs in `source_documents/` and create your index files in the `knowledge_bases/` folder.

    ```bash
    python src/build_library.py
    ```
    Follow the prompts to name your new knowledge base.

3.  **Start Chatting:**
    Run the main application from the **root directory**.

    ```bash
    python src/app.py
    ```
    When prompted, enter the name of the knowledge base you just created and start asking questions!

---
*This project is for educational and personal use. Performance may vary based on your local hardware and the chosen language model.*
## Acknowledgments, Licenses, and Citations

This project is an integration of several powerful open-source technologies and third-party documents. While the original code in this repository is licensed under the MIT License (see `LICENSE` file), the components it utilizes are subject to their own licenses and copyrights.

### Core Technologies

* **Language Model:** The core generative capabilities are powered by **Llama 3**, developed by Meta. The use of this model is subject to the [Llama 3 Community License Agreement](https://llama.meta.com/llama3/license/).
* **Core Libraries:** This project is built upon the excellent work of the open-source community. Key libraries include:
    * **Hugging Face Transformers, Sentence-Transformers:** Licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0).
    * **FAISS (Facebook AI Similarity Search):** Licensed under the [MIT License](https://github.com/facebookresearch/faiss/blob/main/LICENSE).
    * **LangChain:** Licensed under the [MIT License](https://github.com/langchain-ai/langchain/blob/master/LICENSE).
    * **PyMuPDF:** Licensed under the [GNU AFFERO GENERAL PUBLIC LICENSE](https://github.com/pymupdf/PyMuPDF/blob/master/LICENSE).

### Content and Datasets

The knowledge bases used for demonstration in this project were built from publicly available documents. These documents are the intellectual property of their respective authors and publishers and are used here for the purpose of personal research and demonstration of this tool's capabilities. **These documents are not distributed with this project.**

The documents include, but are not limited to:

* **Bitcoin:** Nakamoto, S. (2008). *Bitcoin: A Peer-to-Peer Electronic Cash System*. [bitcoin.pdf](https://bitcoin.org/bitcoin.pdf)
* **Ethereum:** Buterin, V. (2014). *Ethereum: A Next-Generation Smart Contract and Decentralized Application Platform*. [Ethereum Whitepaper](https://ethereum.org/en/whitepaper/)
* **Solana:** Yakovenko, A. (2017). *Solana: A new architecture for a high performance blockchain*. [solana-whitepaper.pdf](https://solana.com/solana-whitepaper.pdf)
* **Messari Crypto Theses:** Reports for 2020, 2021, and 2022 by Messari, Inc. Copyright © Messari, Inc.
* **Chainalysis Crypto Crime Report:** *The 2024 Crypto Crime Report* by Chainalysis, Inc. Copyright © Chainalysis, Inc.
* **EU Regulation (MiCA):** *Regulation (EU) 2023/1114 on markets in crypto-assets (MiCA)*. © European Union, [http://data.europa.eu/eli/reg/2023/1114/oj](http://data.europa.eu/eli/reg/2023/1114/oj)
* **DLT Framework:** *Framework for “Investment Contract” Analysis of Digital Assets*. U.S. Securities and Exchange Commission.
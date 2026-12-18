# AI Retail Business Intelligence

An end-to-end retail analytics project that combines data analysis, machine learning, and Generative AI to turn retail transaction data into actionable business insights.

## Project Overview

This project analyzes retail transaction data to understand sales performance, customer behavior, product performance, and business trends. It also includes a machine learning forecasting component and a Gemini-powered AI assistant that answers business questions using analytics and Retrieval-Augmented Generation (RAG).

## Key Features

- **Data Cleaning:** Handles duplicate records, missing values, and data preparation.
- **Exploratory Data Analysis:** Analyzes sales trends, revenue, products, and countries.
- **SQL Analysis:** Uses SQLite to perform business-focused queries.
- **Customer Segmentation:** Applies RFM analysis to identify customer groups.
- **Machine Learning:** Builds and evaluates sales forecasting models.
- **Generative AI Assistant:** Uses Google Gemini to answer retail business questions.
- **Advanced RAG:** Uses LangChain and ChromaDB for document retrieval and contextual responses.
- **RAG Evaluation:** Includes retrieval, answer quality, faithfulness, context relevance, and robustness evaluations.
- **Visualizations:** Presents sales trends, customer segments, and model predictions.

## Technology Stack

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Database:** SQLite
- **Generative AI:** Google Gemini API
- **RAG:** LangChain, ChromaDB
- **Environment Management:** python-dotenv

## Dataset

The project uses the Online Retail transaction dataset.

- Data coverage: December 2010 – December 2011
- Transactions analyzed: 530,104
- Unique products: 3,922
- Customers with available customer IDs: 4,338
- Total revenue: 10,666,684.54

The original dataset and generated database files are not included in this repository. They can be added locally when setting up the project.

## Project Structure

```text
AI_Retail_Business_Intelligence/
│
├── data/
│   └── processed/
│       ├── rag_documents.json
│       └── rag_documents.txt
│
├── reports/
│   ├── eda_summary.md
│   ├── ml_model_comparison.md
│   └── sql_analysis_summary.md
│
├── src/
│   ├── genai/
│   │   ├── create_vector_store.py
│   │   ├── prepare_rag_documents.py
│   │   ├── retail_ai_assistant.py
│   │   ├── retail_analytics.py
│   │   ├── search_rag.py
│   │   └── evaluation scripts
│   │
│   ├── ml/
│   │   ├── create_ml_features.py
│   │   ├── prepare_sales_data.py
│   │   ├── train_sales_model.py
│   │   └── prediction and visualization scripts
│   │
│   ├── clean_data.py
│   ├── eda.py
│   ├── load_data.py
│   ├── load_to_sqlite.py
│   ├── sql_analysis.py
│   └── verify_database.py
│
├── visualizations/
├── requirements.txt
├── .gitignore
├── check_chroma.py
└── check_document_ids.py
```

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Subhasree78/AI-Retail-Business-Intelligence
   cd AI_Retail_Business_Intelligence
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

5. Obtain the original dataset and place it in the required local data directory before running the data-processing pipeline.

## Evaluation

The project includes a collection of evaluation scripts for testing RAG retrieval, answer quality, faithfulness, context relevance, query variations, and retrieval robustness.

The evaluation results are based on curated test cases and are intended to assess the current implementation.

## Future Improvements

- Develop an interactive Streamlit dashboard.
- Improve the AI assistant and business insight capabilities.
- Add further testing and deployment support.

---

**Author:** Subhasree Sahu  

# 🧠 Entity Extraction from SEBI Order PDF

This project extracts **Organisation**, **Person Name**, and **PAN** entities from a SEBI order PDF and identifies the relation `PAN_Of` using **Python** and optionally an **open-source LLM (Mistral 7B via Ollama)**.

It was developed as part of the **IntelliSQR AI Assignment** for Data Science & BI.

---

## 📂 Project Structure

entity_extraction/
├─ data/ # input PDF files (ignored in git)
├─ outputs/ # generated CSVs (ignored in git)
├─ src/
│ ├─ pdf_utils.py # PDF text extraction helper
│ ├─ extract_entities.py # main script for PAN & Entity extraction
│ └─ validate_with_llm.py # optional LLM-based validation
├─ requirements.txt # dependencies
├─ README.md
└─ .gitignore

yaml
Copy code

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/entity_extraction.git
cd entity_extraction
2️⃣ Create and activate a virtual environment
Windows:

bash
Copy code
python -m venv venv
venv\Scripts\activate
Mac/Linux:

bash
Copy code
python3 -m venv venv
source venv/bin/activate
3️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
🚀 How to Run
▶️ Step 1: Extract PAN–Entity pairs
Place your SEBI PDF (e.g. PDF for Python LLM (1).pdf) inside the data/ folder,
then run:

bash
Copy code
python src/extract_entities.py
Output:

Raw entity–PAN mappings in outputs/extracted.csv

Cleaned version in outputs/extracted_clean.csv

🤖 Optional: Validate Results using LLM (Ollama + Mistral)
You can optionally verify extracted mappings using a local LLM.

Install Ollama
Download Ollama

Pull the model:

bash
Copy code
ollama pull mistral
Run validation
bash
Copy code
python src/validate_with_llm.py
Output:

outputs/extracted_validated.csv → only entries validated by the model.

🧾 Example Output
PAN	Relation	Entity
AAACM9185B	PAN_Of	Maheshwari Financial Services Pvt. Ltd.
AAECA1487G	PAN_Of	Autolite Agencies Pvt. Ltd.
AAACT5163G	PAN_Of	Toor Finance Company Ltd.

🧰 Tools & Libraries
Python 3.10+

pdfplumber

pandas

transformers

Ollama (for LLM validation)

🏁 Summary
✅ Extracts all PAN–Entity pairs from SEBI PDFs
✅ Cleans and standardizes entity names
✅ Optionally validates results using a local LLM
✅ Outputs ready-to-analyze CSVs

✨ Author
Harshit Nishad
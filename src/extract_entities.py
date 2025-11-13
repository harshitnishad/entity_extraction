import re
import pandas as pd
from pdf_utils import extract_text_from_pdf

# Regex patterns
PAN_REGEX = re.compile(r'\b[A-Z]{5}[0-9]{4}[A-Z]\b')

# This pattern captures names or organisations before a PAN
# Example line: "MAHESHWARI FINANCIAL SERVICES PVT. LTD.  AAACM9185B"
NAME_BEFORE_PAN_REGEX = re.compile(r'([A-Z\s&.,()/-]{3,100})\s+([A-Z]{5}[0-9]{4}[A-Z])')

def extract_entities_from_text(text: str):
    """
    Extract (Entity, PAN) pairs from text using regex.
    Returns list of dicts with keys: PAN, Relation, Entity
    """
    results = []
    for match in NAME_BEFORE_PAN_REGEX.findall(text):
        entity_raw, pan = match
        # Clean up entity name
        entity = " ".join(entity_raw.split())
        entity = entity.strip(" ,.-")
        # Store as relation
        results.append({
            "PAN": pan,
            "Relation": "PAN_Of",
            "Entity": entity.title()
        })
    return results

def clean_entity_name(name: str) -> str:
    """
    Clean up organisation/person name formatting.
    """
    name = name.strip(" ,.-:;")
    name = re.sub(r'\s+', ' ', name)          # collapse multiple spaces
    name = re.sub(r'[^A-Za-z0-9&().,\s/-]', '', name)  # remove unwanted symbols
    # Keep proper title casing, but preserve uppercase abbreviations like "PVT", "LTD"
    name = ' '.join(
        word.upper() if word.isupper() else word.title()
        for word in name.split()
    )
    return name


def main():
    pdf_path = "data/PDF for Python LLM (1).pdf"

    print("[INFO] Extracting text from PDF...")
    pages = extract_text_from_pdf(pdf_path)
    all_text = "\n".join(pages)

    print("[INFO] Extracting entity–PAN pairs...")
    data = extract_entities_from_text(all_text)
    print(f"[INFO] Found {len(data)} potential mappings before cleaning.")

    # Clean and filter data
    cleaned = []
    seen = set()
    for item in data:
        entity = clean_entity_name(item["Entity"])
        if entity and item["PAN"] not in seen:
            seen.add(item["PAN"])
            cleaned.append({
                "PAN": item["PAN"],
                "Relation": "PAN_Of",
                "Entity": entity
            })

    print(f"[INFO] Retained {len(cleaned)} unique, cleaned mappings.")
    print("[INFO] Example cleaned entries:")
    for item in cleaned[:5]:
        print(f"  {item['PAN']} -> {item['Entity']}")

    # Save clean CSV
    df = pd.DataFrame(cleaned)
    df.to_csv("outputs/extracted_clean.csv", index=False)
    print("[INFO] Cleaned data saved to outputs/extracted_clean.csv")


if __name__ == "__main__":
    main()

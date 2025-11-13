import subprocess
import pandas as pd

def query_llm(prompt: str) -> str:
    """Call local Ollama model and return trimmed text (handles UTF-8 output)."""
    result = subprocess.run(
        ["ollama", "run", "mistral", prompt],
        capture_output=True, text=True, encoding="utf-8", errors="ignore"
    )
    return result.stdout.strip()

def validate_row(entity, pan):
    prompt = (
        f"Check if this looks like a valid mapping of a PAN to an entity name.\n"
        f"Entity: {entity}\nPAN: {pan}\n"
        f"Answer with 'Yes' if it looks like a genuine entity (person or company name) "
        f"associated with a PAN format, otherwise answer 'No'."
    )
    answer = query_llm(prompt).strip().lower()
    # Be more lenient: count 'yes', 'true', or 'valid' as positives
    return any(word in answer for word in ["yes", "true", "valid"])


def main():
    df = pd.read_csv("outputs/extracted_clean.csv")
    print(f"[INFO] Validating {len(df)} rows with LLM…")
    df["Valid"] = df.apply(lambda r: validate_row(r["Entity"], r["PAN"]), axis=1)
    df_valid = df[df["Valid"]]
    df_valid.to_csv("outputs/extracted_validated.csv", index=False)
    print(f"[INFO] {len(df_valid)} rows marked valid. "
          f"Saved to outputs/extracted_validated.csv")

if __name__ == "__main__":
    main()

import io
import re
import pandas as pd
from llm.gemini_handler import GeminiHandler


class AugmentationService:
    """
    Reads a CSV file, sends sample rows to Gemini,
    and generates additional realistic rows.
    """

    def __init__(self):
        self.llm = GeminiHandler()

    def _load_prompt(self) -> str:
        with open("prompts/data_augmentation_prompt.txt", "r", encoding="utf-8") as f:
            return f.read()

    def augment(self, input_csv: str, output_csv: str, num_rows: int = 20) -> pd.DataFrame:
        """
        Read input CSV, ask Gemini to generate num_rows extra rows,
        merge and save to output_csv. Returns the augmented DataFrame.
        """
        df_original = pd.read_csv(input_csv)
        sample_text = df_original.head(10).to_csv(index=False)

        base_prompt = self._load_prompt()
        full_prompt = (
            f"{base_prompt}\n\n"
            f"Here are sample rows from the dataset (CSV format):\n{sample_text}\n\n"
            f"Generate exactly {num_rows} additional realistic rows in the same CSV format. "
            f"Output ONLY the CSV rows without a header line."
        )

        raw = self.llm.generate(full_prompt)

        # Strip markdown code fences
        cleaned = re.sub(r"```(?:csv|python)?", "", raw, flags=re.IGNORECASE).replace("```", "").strip()

        # Parse generated rows
        try:
            df_generated = pd.read_csv(io.StringIO(cleaned), names=df_original.columns)
            df_augmented = pd.concat([df_original, df_generated], ignore_index=True)
        except Exception:
            # If parsing fails, return original data
            df_augmented = df_original

        df_augmented.to_csv(output_csv, index=False)
        return df_augmented

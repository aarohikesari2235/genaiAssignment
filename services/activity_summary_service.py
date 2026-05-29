import json
from llm.gemini_handler import GeminiHandler


class ActivitySummaryService:
    """
    Programmatically interacts with the Gemini LLM to:
      - Accept user activity logs
      - Send a well-structured prompt
      - Return a structured JSON summary

    Uses GeminiHandler as the single LLM entry point so that
    API config, model name, and retry logic stay in one place.
    """

    def __init__(self):
        # ── 1. Initialise via the shared LLM handler ──────────────────────────
        self.llm = GeminiHandler()

    def _load_prompt_template(self) -> str:
        """Load the structured prompt from the prompts directory."""
        with open("prompts/activity_summary_prompt.txt", "r", encoding="utf-8") as f:
            return f.read()

    def _build_prompt(self, activity_logs: list[dict]) -> str:
        """
        ── 2. Build a well-structured prompt ────────────────────────────────
        Loads the base prompt from activity_summary_prompt.txt and appends the logs.
        """
        logs_text = json.dumps(activity_logs, indent=2)
        base_prompt = self._load_prompt_template()
        return f"{base_prompt}\n\nUser Activity Logs:\n{logs_text}\n\nOutput:"

    def summarize(self, activity_logs: list[dict]) -> dict:
        """
        Main entry point:
          - Builds a structured prompt from the activity logs
          - Sends it to Gemini via GeminiHandler
          - Parses and returns the structured JSON response
        """
        # ── 3. Build the prompt ───────────────────────────────────────────────
        prompt = self._build_prompt(activity_logs)

        # ── 4. Call the Gemini API (via shared handler) ───────────────────────
        raw_response = self.llm.generate(prompt)

        # ── 5. Parse and return structured JSON output ────────────────────────
        # Strip markdown code fences if Gemini wraps its response in them
        cleaned = raw_response.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("```")[1]
            if cleaned.startswith("json"):
                cleaned = cleaned[4:]
        cleaned = cleaned.strip()

        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            # Fallback: return raw text so the caller can handle it gracefully
            return {"raw_response": raw_response, "error": "Could not parse JSON."}

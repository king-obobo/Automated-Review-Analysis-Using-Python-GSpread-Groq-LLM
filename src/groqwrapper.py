import json
import re
from groq import Groq
import time
import unicodedata


class GroqWrapper:
    
    # ====== Class Variables =======
    SYSTEM_PROMPT = {
        "role": "system",
        "content":"""
        You are a sentiment analysis model. For the given text, return a JSON object with:
        "sentiment": one of ["positive", "negative", or "neutral"]
        "summary": a one-sentence summary of the text.
        
        No explanations. 
        Output ONLY VALID JSON.
        """ }
    
    MODEL = "openai/gpt-oss-20b"
    # =======Ends Here=========
    
    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)    
        
        
    def sentence_case_normalize(self, t):
        sentences = re.split(r'(?<=[.!?])\s+', t)
        sentences = [s.capitalize() for s in sentences if s]
        return " ".join(sentences)


    def preprocess_review(self, text):
        if not isinstance(text, str) or text.strip() == "":
            return ""

        # normalize unicode
        text = unicodedata.normalize("NFKC", text)

        # collapse whitespace & newlines
        text = re.sub(r"\s+", " ", text).strip()

        # collapse repeated punctuation
        text = re.sub(r"([!?.,])\1+", r"\1", text)

        # sentence capitalization
        text = self.sentence_case_normalize(text)

        # trim to max length
        if len(text) > 600:
            text = text[:600].rsplit(" ", 1)[0]

        return text
    

    def safe_json_parse(self, text: str):
        """
        Strict JSON parser. 
        Returns None if parsing fails.
        """
        try:
            return json.loads(text)
        except:
            return None
    
    
    def get_groq_output(self, messages: list, model: str):

        response = self.client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.0,
            max_tokens=150
        )

        raw_output = response.choices[0].message.content.strip()
        return raw_output


    def analyzer(self, text, model = None, max_retries=4):
        SYSTEM_PROMPT = GroqWrapper.SYSTEM_PROMPT

        # If a model is not provided, use the default
        if not model:
            model = GroqWrapper.MODEL
            
        if not text or not text.strip():
            return "neutral", "No content provided."

        messages = [
            SYSTEM_PROMPT,
            {"role": "user", "content": f"Text: {text}"}
        ]
        

        for attempt in range(1, max_retries + 1):
            try:
                raw_output = self.get_groq_output(messages=messages, model=model)

                # Parsing in the output
                parsed = self.safe_json_parse(raw_output)

                if parsed and "sentiment" in parsed and "summary" in parsed:
                    return parsed["sentiment"], parsed["summary"]

                print(f"Invalid JSON attempt {attempt}: {raw_output}")

            except Exception as e:
                print(f"API Error on attempt {attempt}: {e}")

            # exponential backoff
            time.sleep(2 ** attempt)

        # If all retries fails, return error classification
        return "error", "Model failed to return valid JSON."

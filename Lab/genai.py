# genai.py
# Simple English-to-Hindi translation using Hugging Face pipeline
# Requires a compatible transformers version that supports the translation pipeline.

from transformers import pipeline

translator = pipeline(
    "translation",
    model="Helsinki-NLP/opus-mt-en-hi",
    tokenizer="Helsinki-NLP/opus-mt-en-hi"
)

english_text = "Hello! How are you today?"
result = translator(english_text, max_length=128)

print("English:", english_text)
print("Hindi:", result[0]["translation_text"])

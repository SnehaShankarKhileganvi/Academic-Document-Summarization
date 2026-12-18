
import re

def preprocess_text(text):
    text = re.sub(r'\s+', ' ', text)

    text = re.sub(r'[^\w\s.,;:!?()-]', '', text)

    text = text.strip()

    return text
sample_text = """
    Deep Learning     is an important field!!!
    It uses AI @#$ techniques.
"""

cleaned_text = preprocess_text(sample_text)

print("Original Text:")
print(sample_text)

print("\nPreprocessed Text:")
print(cleaned_text)
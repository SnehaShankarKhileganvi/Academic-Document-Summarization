
from transformers import pipeline
from pdf_reader import extract_text_from_pdf
from preprocessing import preprocess_text

print("Loading DistilBART Transformer model...")

summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6",
    device=-1
)

print("DistilBART model loaded successfully!")


def generate_summary(text):

    tokenizer = summarizer.tokenizer

    tokens = tokenizer.encode(
        text,
        add_special_tokens=False
    )

    chunk_size = 800
    chunks = []

    for i in range(0, len(tokens), chunk_size):

        chunk_tokens = tokens[i:i + chunk_size]

        chunk_text = tokenizer.decode(
            chunk_tokens,
            skip_special_tokens=True
        )

        chunks.append(chunk_text)

    summaries = []

    for i, chunk in enumerate(chunks):

        print(f"Summarizing chunk {i + 1} of {len(chunks)}...")

        result = summarizer(
            chunk,
            max_length=130,
            min_length=30,
            do_sample=False
        )

        summaries.append(result[0]["summary_text"])

    return " ".join(summaries)


if __name__ == "__main__":

    pdf_path = "dataset/sample.pdf"

    print("\nExtracting PDF text...")

    extracted_text = extract_text_from_pdf(pdf_path)
    extracted_text = preprocess_text(extracted_text)

    print("PDF text extracted successfully!")

    print("\nGenerating Summary...")

    summary = generate_summary(extracted_text)

    print("\nGenerated Summary:")
    print(summary)

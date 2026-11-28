
import os
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# STEP 1: Get the current folder
folder_path = os.path.dirname(os.path.abspath(__file__))

# STEP 2: Locate the PDF
pdf_path = os.path.join(folder_path, "my_document.pdf")

# STEP 3: Read the PDF
reader = PdfReader(pdf_path)

text = ""

for page_number, page in enumerate(reader.pages, start=1):
    page_text = page.extract_text()

    if page_text:
        text += page_text + "\n"

# STEP 4: Check extracted text
if not text.strip():
    raise ValueError("No text found in the PDF!")

print("PDF text extracted successfully!")

# STEP 5: Create text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50,
    separators=["\n\n", "\n", " ", ""]
)

# STEP 6: Split the text
chunks = text_splitter.split_text(text)

# STEP 7: Display chunks
print("\nTOTAL CHUNKS:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\n--- CHUNK {i} ---")
    print(chunk)

# STEP 8: Save chunks into a text file
output_path = os.path.join(folder_path, "pdf_chunks.txt")

with open(output_path, "w", encoding="utf-8") as file:
    for i, chunk in enumerate(chunks, start=1):
        file.write(f"\n--- CHUNK {i} ---\n")
        file.write(chunk)
        file.write("\n")

print("\nCHUNKING COMPLETED!")
print("Chunks saved at:", output_path)

import csv
import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

# Configuration
INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.csv"
MESSAGE_PROMPT_PL = """Jesteś ekspertem od SEO. Masz za zadanie wypozycjonować strony produktu sklepu internetowego MommysSoap.pl. Sklep oferuje najwyższej jakości kosmetyki naturalne. Zaproponuj słowo kluczowe, meta title, meta description i H1 dla podstrony '{page_name}'. Tekst na stronie: {page_content}"""
MESSAGE_PROMPT_EN = """You are a SEO expert. Your task is to optimize positioning of a product page in the MommysSoap.pl online shop. This shop offers highest quality natural cosmetics. Propose a keyword, meta title, meta description and H1 for page '{page_name}'. Page content: {page_content}"""
LLM_MODEL = "gpt-4o-2024-08-06"

class SEOContent(BaseModel):
    keyword: str
    meta_title: str
    meta_description: str
    h1: str


def main():
    # Load environment variables from .env.local
    load_dotenv(".env.local")

    # Initialize OpenAI client
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY not found in .env.local")
        return

    client = OpenAI(api_key=api_key)

    # Create/overwrite output.csv at the start
    # Use utf-8-sig (UTF-8 with BOM) so Excel recognizes the encoding properly
    with open(OUTPUT_FILENAME, "w", newline="", encoding="utf-8-sig") as outfile:
        writer = csv.writer(outfile, delimiter=";")
        # Write header row
        writer.writerow(["keyword", "meta_title", "meta_description", "h1"])

    # Read input CSV and process each line
    # Try different encodings to handle various file formats
    encodings = ["utf-8", "utf-8-sig", "latin-1", "cp1252", "iso-8859-1"]
    infile = None

    for encoding in encodings:
        try:
            infile = open(INPUT_FILENAME, "r", encoding=encoding)
            # Test if we can read the file
            infile.read()
            infile.seek(0)
            print(f"Successfully opened {INPUT_FILENAME} with {encoding} encoding")
            break
        except (UnicodeDecodeError, UnicodeError):
            if infile:
                infile.close()
            continue
        except FileNotFoundError:
            print(f"Error: {INPUT_FILENAME} not found")
            return

    if not infile:
        print(f"Error: Could not decode {INPUT_FILENAME} with any supported encoding")
        return

    try:
        with infile:
            csv_reader = csv.reader(infile, delimiter=";")

            with open(OUTPUT_FILENAME, "a", newline="", encoding="utf-8") as outfile:
                csv_writer = csv.writer(outfile, delimiter=";")

                for row_num, row in enumerate(csv_reader, 1):
                    # Skip empty rows
                    if not row or len(row) < 2:
                        print(f"Skipping empty line {row_num}")
                        continue

                    # Skip rows where both columns are empty
                    if not row[0].strip() and not row[1].strip():
                        print(f"Skipping empty line {row_num}")
                        continue

                    page_name = row[0].strip()
                    page_content = row[1].strip()
                    sentence = MESSAGE_PROMPT_PL.format(
                        page_name=page_name, page_content=page_content
                    )
                    # sentence = row[0].strip()
                    print(f"Processing line {row_num} for page: {page_name}...")

                    try:
                        # Send to OpenAI Responses API with structured output
                        response = client.responses.parse(
                            model=LLM_MODEL,
                            input=sentence,
                            text_format=SEOContent,
                        )

                        # Get the structured response directly from output_parsed
                        seo_content = response.output_parsed
                        print(f"Response - Keyword: {seo_content.keyword}")

                        # Write output as a single row with all fields
                        csv_writer.writerow(
                            [
                                seo_content.keyword,
                                seo_content.meta_title,
                                seo_content.meta_description,
                                seo_content.h1,
                            ]
                        )

                    except Exception as e:
                        print(f"API Error on line {row_num}: {str(e)}")
                        # Write error row
                        csv_writer.writerow([f"ERROR: {str(e)}", "", "", ""])

        print(f"\nProcessing complete. Output written to {OUTPUT_FILENAME}")

    except Exception as e:
        print(f"Error during processing: {str(e)}")


if __name__ == "__main__":
    main()

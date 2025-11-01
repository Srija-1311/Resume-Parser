# main.py
from extractor import extract_text
from lexer import simple_tokenize
from parser import parse_tokens
import json, sys

def parse_file(path):
    # Step 1: Extract plain text from the resume
    text = extract_text(path)
    
    # Step 2: Tokenize the text (Lexical Analysis)
    tokens = list(simple_tokenize(text))
    
    # Step 3: Parse tokens to extract structured information (Syntax Analysis)
    result = parse_tokens(tokens)
    
    return result

if __name__ == '__main__':
    # Demo: if no argument is provided, default to sample_resume.txt
    path = sys.argv[1] if len(sys.argv) > 1 else 'sample_resume.txt'
    res = parse_file(path)
    
    # Step 4: Output the structured result as formatted JSON
    print(json.dumps(res, indent=2))
    with open("parsed_resume.json", "w") as f:
        json.dump(res, f, indent=2)
    print("\nParsed data saved to parsed_resume.json")


import argparse
import json 
from pathlib import Path 

def main(args):
    input_path = Path(args.input_path)
    # Default: same name and folder as the input, with .md instead of .jsonl
    output_path = Path(args.output_path) if args.output_path else input_path.with_suffix(".md")

    # Read all records first, so the prompt template can be written at the top 
    records = []
    with open(input_path, "r", encoding = "utf-8") as f_in:
        for line in f_in:
            line = line.strip()
            if line:
                records.append(json.loads(line))

    if not records:
        raise ValueError(f"No records found in {input_path}")

    # Recover the prompt template: put the placeholder back where the persona was inserted
    first = records[0]
    prompte_template = first["user_prompt"].replace(first["input_persona"], "{persona}")

    with open(output_path, "w", encoding="utf-8") as f_out:
        f_out.write('# Prompt template\n\n')
        f_out.write(f"```text\n{prompte_template}\n```\n\n")
        f_out.write("---\n\n")

        for i, record in enumerate(records, start=1):
            f_out.write(f'## {i}. {record['input_persona']}\n\n')
            f_out.write(f"{record['synthesized_text']}\n\n")
            f_out.write("---\n\n")

    print(f"Wrote readable version to: {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert a synthesis output .jsonl file into a readable Markdown file.")
    parser.add_argument("input_path", type=str, help="Path to the .jsonl file created by openai_synthesize.py")
    parser.add_argument("--output_path", type=str, default=None, help="Path to the Markdown file (default: same name as the input, with .md)")
    args = parser.parse_args()
    main(args)
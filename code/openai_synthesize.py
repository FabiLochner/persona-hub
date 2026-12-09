import argparse
import json
from openai import OpenAI
from prompt_templates import instruction_template, knowledge_template, npc_template, math_template, perspective_template
from datasets import load_dataset
from tqdm import tqdm
import os
from dotenv import load_dotenv
from pathlib import Path

# load env file
load_dotenv()

# set LLM system prompt and api key
system_prompt = '''You are a helpful assistant.'''
client = OpenAI(api_key = os.getenv("openai_api_key"))   

# set path to customas personas for own use case
own_persona_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "data", "own-persona.jsonl"
)


def get_response(user_prompt):
    completion = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.7,
        messages=[
            {"role": "system", "content":  f"{system_prompt}"},
            {"role": "user", "content": f"{user_prompt}"}
        ]
    )
    return completion.choices[0].message.content

def load_own_personas(path=own_persona_path):
    """ Load personas from own local jsonl file (one JSON object per line with a 'persona' key)"""
    personas = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            record = json.loads(line)
            personas.append(record["persona"] if isinstance(record, dict) else str(record))
    return personas

def main(args):
    # Load the appropriate template
    if args.template == "instruction":
        template = instruction_template
    elif args.template == "knowledge":
        template = knowledge_template
    elif args.template == "npc":
        template = npc_template
    elif args.template == "math":
        template = math_template
    elif args.template == "perspective":
        template = perspective_template
    else:
        raise ValueError("Invalid template type. Choose from 'instruction', 'knowledge', 'npc', or 'math'.")

    # Load the personas
    if args.template == "perspective":
        # use own personas instead of the PersonaHub dataset
        personas = load_own_personas()
        if args.sample_size > 0:
            personas = personas[:args.sample_size]
        print(f"Total number of input personas: {len(personas)}")

    else:
        persona_dataset = load_dataset("proj-persona/PersonaHub", data_files="persona.jsonl")['train']
        if args.sample_size > 0:
            persona_dataset = persona_dataset[:args.sample_size]
        print(f"Total number of input personas: {len(persona_dataset['persona'])}")

        with open(args.output_path, "w") as out:
            for persona in tqdm(persona_dataset['persona']):
                persona = persona.strip()
                user_prompt = template.format(persona=persona)
                gpt4o_out_text = get_response(user_prompt)
                o = {"user_prompt": user_prompt, "input persona": persona, "synthesized text": gpt4o_out_text}
                out.write(json.dumps(o, ensure_ascii=False) + '\n')

        print(f"Outputted the results to: {args.output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Synthesize text using a specified model and template.")
    parser.add_argument('--sample_size', type=int, default=0, help='Number of samples to process from the dataset; Set it to 0 if you want to use the full set of 200k personas.')
    parser.add_argument(
        '--template', 
        type=str, 
        required=True, 
        choices=['instruction', 'knowledge', 'npc', 'math', 'perspective'], 
        help=(
            "Prompt templates. Choose from 'instruction', 'knowledge', 'math', 'npc' or 'perspective'. "
            "You can also add more customized templates in prompt_templates.py"
        )
    )
    parser.add_argument('--output_path', type=str, required=True, help='Path to the output file.')

    args = parser.parse_args()
    main(args)

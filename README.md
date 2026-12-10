# [Scaling Synthetic Data Creation with 1,000,000,000 Personas](https://arxiv.org/pdf/2406.20094)


## Table of Contents

1. [Project Description](#project-description)
2. [Project Structure](#project-structure)
3. [Installation and Usage](#installation-and-usage)
4. [Future Work](#future-work)
5. [Disclaimer](#disclaimer)

## Project Description

This is a fork of the [persona-hub](https://github.com/tencent-ailab/persona-hub) repository, a novel persona-driven data synthesis methodology that leverages various perspectives within a large language model (LLM) to create diverse synthetic data. 


## Project Structure 

```
persona-hub/
│
├── docs/                           # documentation like images etc.
│
├── code/           
│   └── jsonl_to_markdown.py          # converting LLM jsonl output to readable markdown 
│   └── openai_synthesize.py          # persona-based data synthesis with OpenAI API
│   └── prompt_templates.py           # the 4 original and 1 added (perspective_template) prompt templates
│   └── vllm_synthesize.py            # persona-based data synthesis with vllm 
│
├── data/                             # synthesized data from original repo and added own-persona data
│   └── instruction.jsonl             # synthesized user instructions for LLMs (n = 50,000)
│   └── knowledge.jsonl               # synthesized knowledge-rich texts (n = 10,000)
│   └── math.jsonl                    # synthesized math problems (n = 50,000)
│   └── npc.jsonl                     # synthesized npcs for games (n = 10,000)
│   └── own-persona.jsonl             # manually created own personas for our use case (elderly care home) (n = 6)
│   └── persona.jsonl                 # originally synthesized personas by persona-hub (n = 200,000)
│   └── reasoning.jsonl               # synthesized reasoning/logical problems (n = 50,000)
│   └── tool.jsonl                    # synthesized tool/function development (n = 5,000)
│
├── results/                          # new folder with own LLM synthesis results for our use case 
│   └── gpt4o_perspective_synthesis_output.jsonl  # synthesized text (.jsonl) with first version of perspective_template and own-persona.jsonl
│   └── gpt4o_perspective_synthesis_output.md  # synthesized text (.md) with first version of perspective_template and own-persona.jsonl
│
├── .gitignore
│
├── demo_openai_synthesize.sh         #  try the openAI demo to synthesize data with PERSONA HUB
├── demo_vllm_synthesize.sh           #  try the vllm demo to synthesize data with PERSONA HUB
│
├── README.md
│ 
└── requirements.txt                  
```

## Installation and Usage 

For installation, pip install the listed dependencies in the requirements.txt file, preferably in a virtual environment.

For usage, make sure you have configured an openai_api_key for the API-based data synthesis or installed the vllm for the vllm-based data synthesis.

One can try the demo to synthesize data with PERSONA HUB by simply running:

```bash
# ensure that you have installed datasets and openai (pip install datasets openai) and configured the openai_api_key before running
bash demo_openai_synthesize.sh # using gpt4o to synthesize data with PERSONA HUB
```

or

```bash
# ensure that you have installed datasets, transformers and vllm (pip install datasets transformers vllm) before running
bash demo_vllm_synthesize.sh # using open-sourced models to synthesize data with PERSONA HUB
```

Note that the data synthesis prompt templates we provide are for reference only. You can customize your desired prompts in `code/prompt_templates.py`.


## Future Work 

So far, the initial/preliminary personas (data/own-persona.jsonl) for our use case (elderly care home) have been created manually and only a preliminary version of the perspective-based prompt template (code/prompt_templates.py) was used to synthesize LLM texts (results/gpt4o_perspective_synthesis_output.jsonl). 

Future work: 

- Synthesize LLM text based on ontology 
- Synthesize LLM text with personas derived from ontology
- Try different perspective-based prompt templates 
- Use other existing persona generation approaches with varying LLM involvement:

<div align="center">
<img src="./docs/persona-generation-approaches.png" width="90%">
</div>

Source: [Li et al (2026): LLM Generated Persona is a Promise with a Catch, Figure 3](https://proceedings.neurips.cc/paper_files/paper/2025/file/5fc150b75e8b509735564de16bc3527b-Paper-Position_Paper_Track.pdf)


## Disclaimer

From the original [persona-hub](https://github.com/tencent-ailab/persona-hub) repository:

> PERSONA HUB can facilitate synthetic data creation at a billion-scale to simulate diverse inputs (i.e., use cases) from a wide variety of real-world users. If this data is used as input to query a target LLM to obtain its outputs at scale, there is a high risk that the LLM's knowledge, intelligence and capabilities will be dumped and easily replicated, thereby challenging the leading position of the most powerful LLMs. It is crucial to avoid misuse and ensure ethical and responsible application to prevent privacy violations and other ethical concerns.

> The released data is all generated by public available models (GPT-4, Llama-3 and Qwen), and is intended for research purposes only. Users also must comply with the respective license agreements and usage policies of these models when using the synthesized data. The data may contain inaccuracies, unsafe content, or biases, for which we cannot be held responsible. Please evaluate its accuracy and suitability before use. Tencent and its licensors provide the data AS-IS, without warranty of any kind, express or implied. The views and opinions expressed in the data do not necessarily reflect those of Tencent.



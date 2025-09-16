# KATALYST Core

It comprises all the algorithms needed to generate parametric CAD models, execute them, iterate on them, evaluate them and manage a dataset of designs.

It is mostly powered by the Cadquery programmatic CAD Python library and by Openrouter's LLMs API endpoints. There is also some RAGging going on with the `sentence-transformers` Python library.


## Architecture

```mermaid
graph TD
    A[User Input] --> B[Agent]
    B --> C[CAD Generation]
    C --> D[Program Executor]
    D --> E[CAD Output]
    
    F[Documents/Images] --> G[Docs to Description]
    G --> B

    subgraph CAD Generation
        H[Examples RAG] --> I[LLM]
        I --> J[Code Generation]
        K[Dataset] --> H
    end

    subgraph Program Executor
        L[Code Validation] --> M[STL Export]
        M --> N[Result Storage]
    end

    subgraph Docs to Description
        O[Image Processing] --> P[Multimodal LLM]
        Q[PDF/STL Processing] --> P
    end
```

## Key Components

- **Agent**: Orchestrates the generation and iteration of CAD models
- **CAD Generation**: 
  - Uses RAG to find similar examples from dataset
  - Leverages LLMs (via OpenRouter) for code generation
  - Handles iterative refinement through natural language
- **Program Executor**:
  - Validates generated CAD code
  - Executes code safely
  - Exports results to STL format
- **Docs to Description**: 
  - Processes multiple input types (images, PDFs, STL files)
  - Converts inputs to detailed prompts using multimodal LLMs

## Installation
I went through the requirements.txt and manually installed each package into my venv. the conda installation process didn't work for me, but try it out and let me know if it works.

```bash
conda env create -f environment.yml
conda activate katalyst-core
pip install -r requirements.txt
pip install -r requirements-dev.txt # if for development
pip install -e .
```

Download [the latest dataset](https://api.katalyst-labs.com/dataset/download) and put it under `storage/dataset` as to have:

```
- storage/dataset/
    - dataset.csv
    - steps.csv
    - files/
        - ...
```

## Usage example

Via the `run_agent` script:

```bash
python katalyst-core/scripts/run_agent.py
```

Via code:

```py
from katalyst_core.algorithms.cad_generation.agent import Agent
from katalyst_core.programs.storage import program_dir_path

PRECISION = 1
# precision goes from 0 (most inexpensive, dumbest) to 6 (most expensive, most refined)
# 0 is cheap but can at best do slight edits of what's in the dataset, otherwise it fails often (around 2cts of tokens)
# 1 can do basic designs (around 10cts of tokens).
# 2 is like 1 but with more details (around 15cts of tokens)
# 3+ are increasingly overkill, pretty unstable, but may give surprisingly good results (around 20cts to 1$ of tokens)

prompt = input("Enter a prompt for the agent: ")
agent = Agent.initialize(prompt)
program_id = agent.generate_initial(precision=PRECISION)
while True:
    if program_id is None:
        print("It failed")
        break
    else:
        result_dir = program_dir_path(program_id)
        print(f"Result located under: {result_dir}")

    message = input("Enter an edit request for the agent: ")
    program_id = agent.generate_iteration(message)
```

For more examples, see the [examples directory](./examples/).

## Advanced Features

- **Multimodal Input**: Process images, PDFs, and STL files to generate CAD models
- **RAG-based Example Retrieval**: Uses semantic search to find relevant examples
- **Iterative Refinement**: Natural language editing of generated models
- **Code Validation**: Ensures generated code is safe and valid
- **Result Storage**: Manages generated models and iteration history

## Goals

- Grow the Cadquery dataset to make the approach more effective (we can scale the quality of the approach with more data via RAG or fine-tuning)
- Update with new LLMs, if useful and as cheap as before
- Make prompting increasingly simpler/cheaper if performance can be conserved


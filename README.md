\# AI Prompt Router



\## Overview

AI Prompt Router is a Python-based system that intelligently routes user requests to specialized AI personas.  

Instead of using a single large prompt, the system first detects the \*\*user's intent\*\* and then forwards the request to an appropriate expert prompt.



This approach improves response quality, efficiency, and clarity.



---



\## How It Works



The system follows a \*\*two-step architecture\*\*:



1\. \*\*Intent Classification\*\*

&nbsp;  - A lightweight LLM call analyzes the user message.

&nbsp;  - It returns a JSON response containing:

&nbsp;  ```json

&nbsp;  {

&nbsp;    "intent": "code | data | writing | career | unclear",

&nbsp;    "confidence": 0.0

&nbsp;  }

````



2\. \*\*Prompt Routing\*\*



&nbsp;  \* Based on the detected intent, the system selects a specialized prompt.

&nbsp;  \* A second LLM call generates the final response using that persona.



---



\## Architecture



```

User Message

&nbsp;        │

&nbsp;     ▼

Intent Classifier (LLM)

&nbsp;     │

&nbsp;     ▼

Intent Label

(code / data / writing / career / unclear)

&nbsp;     │

&nbsp;     ▼

Prompt Router

&nbsp;     │

&nbsp;     ▼

Expert Persona Prompt

&nbsp;     │

&nbsp;     ▼

LLM Response

&nbsp;     │

&nbsp;     ▼

Final Answer

```



---



\## Expert Personas



The system includes four specialized prompts:



\### Code Expert



Provides production-quality code solutions with best practices and error handling.



\### Data Analyst



Interprets data, explains statistical concepts, and suggests visualizations.



\### Writing Coach



Analyzes writing quality and provides feedback on clarity, grammar, and tone.



\### Career Advisor



Offers actionable advice about career development, resumes, and job preparation.



---



\## Project Structure



```

ai\_prompt\_router/

│

├── main.py              # CLI interface

├── classifier.py        # Intent classification

├── router.py            # Prompt routing and response generation

├── prompts.py           # Expert system prompts

├── logger.py            # JSONL logging

├── route\_log.jsonl      # Request logs

├── .env                 # API key (ignored by git)

├── .gitignore

└── README.md

```



---



\## Installation



\### 1. Clone the repository



```bash

git clone <your-repo-url>

cd ai\_prompt\_router

```



\### 2. Create virtual environment



```bash

python -m venv venv

venv\\Scripts\\activate

```



\### 3. Install dependencies



```bash

pip install openai python-dotenv

```



\### 4. Add API Key



Create a `.env` file:



```

OPENAI\_API\_KEY=your\_api\_key\_here

```



---



\## Running the Application



Run the CLI:



```bash

python main.py

```



Example:



```

You: how do i sort a list in python?



Detected intent: code (0.92)

AI: <response>

```



---



\## Logging



All requests are logged in \*\*route\_log.jsonl\*\*.



Each entry contains:



```json

{

&nbsp; "intent": "data",

&nbsp; "confidence": 0.93,

&nbsp; "user\_message": "what is the average of 12,45,23",

&nbsp; "final\_response": "..."

}

```



This helps track system behavior and debugging.



---



\## Example Test Inputs



```

how do i sort a list of objects in python?

explain this sql query for me

This paragraph sounds awkward, can you help me fix it?

I'm preparing for a job interview, any tips?

what's the average of these numbers: 12, 45, 23, 67, 34

Help me make this better

I need help with my resume

hey

Can you write me a poem about clouds?

Rewrite this sentence to be more professional

I'm not sure what to do with my career

what is a pivot table

fxi thsi bug pls: for i in range(10) print(i)

How do I structure a cover letter?

My boss says my writing is too verbose

```



---



\## Key Features



\* Intent-based prompt routing

\* Multiple expert AI personas

\* Structured JSON classification

\* Robust error handling

\* JSONL request logging

\* CLI interface for testing



---



\## Technologies Used



\* Python

\* OpenAI API

\* Prompt Engineering

\* JSON parsing

\* Command Line Interface (CLI)



---



\## Future Improvements



\* Confidence threshold for uncertain classifications

\* Manual intent override (e.g., `@code fix this bug`)

\* Web interface using Flask or FastAPI

\* Support for more expert personas



---



\## Author

Neeraja Palla


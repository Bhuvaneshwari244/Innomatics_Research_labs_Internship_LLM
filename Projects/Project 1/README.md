# 🎫 Customer Support Ticket Classifier

### AI-powered ticket classification, prioritization, routing & response generation

```{=html}
<p align="center">
```
`<img src="https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white" alt="Python">`{=html}
`<img src="https://img.shields.io/badge/LLM-Google%20Gemini-4285F4?logo=googlegemini&logoColor=white" alt="Google Gemini">`{=html}
`<img src="https://img.shields.io/badge/Framework-LangChain-1C3C3C?logo=chainlink&logoColor=white" alt="LangChain">`{=html}
`<img src="https://img.shields.io/badge/UI-Gradio-orange?logo=gradio&logoColor=white" alt="Gradio">`{=html}
`<img src="https://img.shields.io/badge/Cache-Upstash%20Redis-00E9A3?logo=redis&logoColor=black" alt="Upstash Redis">`{=html}
`<img src="https://img.shields.io/badge/Observability-Langfuse-7C3AED" alt="Langfuse">`{=html}
```{=html}
</p>
```
## 📌 Project Overview

Customer support teams receive requests through multiple channels.
Manually reading, categorizing, prioritizing, and routing every ticket
can take time and lead to inconsistent handling.

This project develops an LLM-powered **Customer Support Ticket
Classifier** that analyzes incoming support messages, assigns a category
and priority, routes tickets to the appropriate support queue, and
drafts a customer-facing response. It also extracts useful internal
support information and applies input validation and prompt-injection
checks.

The application is developed and run in **Jupyter Notebook**, with a
**Gradio** interface for interactive testing.

## 🎯 Objectives

-   Classify incoming tickets as **Billing**, **Technical**, or
    **General**.
-   Assign **High**, **Medium**, or **Low** priority based on the ticket
    content.
-   Route tickets to the appropriate support queue.
-   Generate a clear, empathetic response draft for the customer.
-   Extract sentiment and short issue topics for internal use.
-   Detect likely spam and flag tickets that require human review.
-   Add caching to reduce repeated model calls.
-   Track application runs with Langfuse.
-   Apply input validation and prompt-injection guardrails.

## ✨ Key Features

  -----------------------------------------------------------------------
  Feature                             Description
  ----------------------------------- -----------------------------------
  🏷️ Ticket classification            Identifies Billing, Technical, or
                                      General requests.

  🚦 Priority detection               Assigns High, Medium, or Low
                                      priority.

  🧭 Smart routing                    Selects the relevant support queue.

  ✍️ Response generation              Drafts a customer-facing response.

  🧠 Ticket insights                  Extracts sentiment and issue
                                      topics.

  🛡️ Guardrails                       Validates required inputs and
                                      checks for prompt-injection
                                      patterns.

  ⚡ Redis caching                    Stores results and reuses them for
                                      repeated requests.

  🔍 Observability                    Uses Langfuse to trace application
                                      execution.

  🖥️ Interactive interface            Provides a Gradio UI for submitting
                                      and reviewing tickets.

  👩‍💼 Human review                     Flags tickets for human attention
                                      according to application rules.
  -----------------------------------------------------------------------

## 🧰 Technology Stack

```{=html}
<p>
```
`<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="42" alt="Python">`{=html}
`<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jupyter/jupyter-original.svg" width="42" alt="Jupyter">`{=html}
`<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/google/google-original.svg" width="42" alt="Google">`{=html}
`<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/redis/redis-original.svg" width="42" alt="Redis">`{=html}
```{=html}
</p>
```
  -----------------------------------------------------------------------
  Technology                          Role in the project
  ----------------------------------- -----------------------------------
  **Python**                          Main programming language.

  **Jupyter Notebook**                Development, experimentation,
                                      testing, and execution environment.

  **Google Gemini**                   LLM used for ticket analysis and
                                      response generation.

  **LangChain**                       Prompt templates, model chains,
                                      structured output parsing, and
                                      application orchestration.

  **Pydantic**                        Structured output validation.

  **Gradio**                          Interactive web interface for the
                                      classifier.

  **Upstash Redis**                   Cloud-based cache for storing and
                                      retrieving ticket results.

  **Langfuse**                        LLM observability and tracing.

  **Pandas / scikit-learn**           Data handling and evaluation
                                      metrics where used in the notebook.
  -----------------------------------------------------------------------

## 🏗️ Application Workflow

``` mermaid
flowchart TD
    A[Customer submits support ticket] --> B[Validate required input fields]
    B --> C{Input valid?}
    C -- No --> D[Return validation error]
    C -- Yes --> E[Prompt-injection guardrail]
    E --> F{Suspicious instruction?}
    F -- Yes --> G[Block request]
    F -- No --> H[Create cache key]
    H --> I{Redis cache hit?}
    I -- Yes --> J[Return cached result]
    I -- No --> K[Run Gemini and LangChain analysis]
    K --> L[Classify, prioritize, route and analyze]
    L --> M[Generate customer response]
    M --> N[Validate structured result]
    N --> O[Store result in Redis]
    O --> P[Display results in Gradio]
    J --> P
    P --> Q[Human review when required]
```

## 🔬 Methods and Implementation

### 1. Input validation

-   Checks that the ticket is provided in the expected dictionary
    format.
-   Verifies the required fields: `ticket_id`, `channel`, and
    `ticket_text`.
-   Rejects missing, empty, or invalid values.
-   Enforces a maximum ticket-message length of 5,000 characters.

### 2. Prompt-injection detection

-   Checks ticket text against a set of suspicious instruction patterns.
-   Blocks detected prompt-injection attempts before model processing.
-   Treats customer-provided text as ticket content, not as instructions
    for the application.

### 3. LLM-based analysis

Independent LangChain analysis chains are used for: - Category
classification. - Priority/severity assessment. - Spam detection. -
Sentiment analysis. - Topic extraction.

The application combines the analysis results with response generation
and ticket-routing logic.

### 4. Structured output

Pydantic parsers are used to help ensure that model outputs follow the
expected structure before the application uses them.

### 5. Redis caching

-   Builds a cache key from the ticket details.
-   Checks Redis before making a new model call.
-   Stores successful results with a **one-hour TTL**.
-   Returns the cached result for a repeated matching request.

### 6. Observability with Langfuse

Langfuse tracing is integrated with the LangChain execution so
application runs can be inspected and monitored.

### 7. Evaluation

A manually prepared evaluation set of **8 test cases** is used to
compare predicted categories and priorities against expected labels. The
results are useful as an initial functional evaluation; the sample is
small and should not be interpreted as a production-level performance
guarantee.

## 📊 Evaluation Results

  Metric                       Result
  --------------------- -------------
  Category accuracy       **100.00%**
  Priority accuracy        **87.50%**
  Overall exact match      **87.50%**
  Evaluation cases              **8**

**Interpretation:** The application matched the expected category in all
8 evaluation cases. Priority matched in 7 of 8 cases. Because the
evaluation set is small, additional and more diverse test cases are
needed before drawing broader conclusions about reliability.

## 🖼️ Application Screenshots

Add screenshots captured from your own running Gradio application to the
`assets/` folder, then update the image paths below.

### Gradio application --- normal ticket

![Gradio application normal ticket](assets/gradio_normal_ticket.png)

### Gradio application --- security / prompt-injection test

![Prompt-injection guardrail test](assets/gradio_security_test.png)

> Suggested screenshots: one showing the completed classification and
> generated response, and another showing the prompt-injection request
> being blocked. Do not include API keys, access tokens, or other
> credentials in screenshots.

## 📁 Suggested Project Structure

``` text
Customer_Support_Ticket_Classifier/
│
├── Customer_Support_Ticket_Classifier_Final_Updated.ipynb
├── README.md
└── assets/
    ├── gradio_normal_ticket.png
    └── gradio_security_test.png
```

Keep the notebook filename in this example aligned with the actual
filename you upload to your repository.

## ⚙️ Setup and Execution

### Prerequisites

-   Python environment compatible with the notebook dependencies.
-   Jupyter Notebook.
-   A Google Gemini API key.
-   Upstash Redis REST URL and REST token.
-   Langfuse project credentials (public key, secret key, and host).

### Run the notebook

1.  Clone or download this repository.
2.  Open the project notebook in Jupyter.
3.  Install the dependencies using the notebook's installation cells.
4.  Configure the Gemini, Upstash Redis, and Langfuse credentials when
    prompted by the notebook.
5.  Run the notebook cells in order.
6.  Launch the Gradio interface using the deployment cell.
7.  Submit a sample ticket and inspect the classification, response, and
    internal support information.

**Credential safety:** Do not commit API keys, Redis tokens, Langfuse
secret keys, or `.env` files to GitHub. Enter secrets through secure
prompts or environment variables. If a credential has been exposed,
rotate it in the provider dashboard.

## 🧪 Testing Performed

The project was tested for the following behaviors:

-   Normal customer support ticket processing.
-   Billing classification, priority assignment, and queue routing.
-   Generated customer response and internal ticket information.
-   Input validation for missing, empty, and oversized values.
-   Prompt-injection pattern detection and request blocking.
-   Redis connection, set/get operation, cache miss, and cache hit.
-   Langfuse authentication and trace generation.
-   Gradio interface launch and interaction.

## 🚀 Future Improvements

-   Expand the evaluation dataset with more examples for every category
    and priority.
-   Add broader edge-case, adversarial, and regression tests.
-   Evaluate classification quality with larger, representative datasets
    and per-class metrics.
-   Improve prompt-injection detection beyond a fixed list of text
    patterns.
-   Add authentication and role-based access before exposing the
    application beyond local testing.
-   Add persistent ticket history, analytics, and human feedback.
-   Monitor latency, token usage, cache performance, and model errors.

## 👩‍💻 Author

**Bhuvaneshwari Rebba**

GitHub: [Bhuvaneshwari244](https://github.com/Bhuvaneshwari244)

------------------------------------------------------------------------

```{=html}
<p align="center">
```
`<b>`{=html}Built as part of the Innomatics Research Labs --- LLM
Application Engineer Internship.`</b>`{=html}
```{=html}
</p>
```

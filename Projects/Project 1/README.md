# 🎫 Customer Support Ticket Classifier
### AI-Powered Ticket Classification, Prioritization, Routing & Response Generation

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Google Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-4285F4?logo=googlegemini)
![LangChain](https://img.shields.io/badge/Framework-LangChain-green?logo=chainlink)
![Gradio](https://img.shields.io/badge/UI-Gradio-orange?logo=gradio)
![Upstash Redis](https://img.shields.io/badge/Cache-Upstash%20Redis-red?logo=redis)
![Langfuse](https://img.shields.io/badge/Observability-Langfuse-purple)
![Jupyter](https://img.shields.io/badge/Environment-Jupyter-orange?logo=jupyter)

---


Deployment: ## 🌐 Live Application Deployment

The Customer Support Ticket Classifier is deployed using **Gradio** and can be accessed through the public link below.

🚀 **[Launch Customer Support Ticket Classifier](https://2a698d9e37e2f937dd.gradio.live/)**

The live application allows users to:
- Submit customer support tickets.
- Classify tickets into appropriate categories.
- Identify ticket priority and routing queue.
- Generate customer response drafts.
- View internal support information.

> **Note:** This is a temporary Gradio public sharing URL. The application must remain running in the hosting Jupyter session for the link to work.
> 

## 📌 Project Overview

Customer support teams receive numerous requests through different channels. Manually reading, categorizing, prioritizing, and routing every ticket can be time-consuming and may lead to inconsistent handling.

The **Customer Support Ticket Classifier** is an AI-powered application that uses Large Language Models (LLMs) to automate customer support ticket processing.

The application analyzes incoming customer messages, classifies tickets, assigns priority, routes them to the appropriate support team, and generates customer response drafts.

It also extracts internal support information, applies security guardrails, and uses caching and observability to improve application efficiency and monitoring.

## 🎯 Project Objectives

- Automate customer support ticket classification.
- Identify ticket categories: Billing, Technical, and General.
- Assign ticket priorities: High, Medium, and Low.
- Route tickets to appropriate support teams.
- Generate relevant and empathetic customer responses.
- Extract sentiment and important issue topics.
- Identify spam and tickets requiring human review.
- Implement caching to reduce repeated LLM calls.
- Monitor application execution using Langfuse.
- Protect the application using input validation and prompt-injection detection.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🏷️ Ticket Classification | Classifies tickets into Billing, Technical, or General. |
| 🚦 Priority Detection | Assigns High, Medium, or Low priority. |
| 🧭 Smart Routing | Routes tickets to the appropriate support queue. |
| ✍️ Response Generation | Generates customer-facing response drafts. |
| 🧠 Sentiment Analysis | Identifies customer sentiment. |
| 🔎 Topic Extraction | Extracts important ticket topics. |
| 🚫 Spam Detection | Identifies potentially irrelevant promotional content. |
| 🛡️ Security Guardrails | Validates input and detects prompt-injection patterns. |
| ⚡ Redis Caching | Stores and retrieves previous results. |
| 📊 Observability | Tracks LLM execution using Langfuse. |
| 🖥️ Interactive Interface | Provides a Gradio-based application. |
| 👩‍💼 Human Review | Flags tickets requiring human attention. |

## 🧰 Technologies Used

### Programming Language & Development Environment

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter&logoColor=white)

- **Python:** Main programming language.
- **Jupyter Notebook:** Development, implementation, and testing environment.

### Large Language Model & Framework

![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?logo=googlegemini&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green?logo=chainlink&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-Data%20Validation-E92063)

- **Google Gemini:** LLM used for ticket analysis and response generation.
- **LangChain:** Prompt templates, model chains, structured output parsing, and orchestration.
- **Pydantic:** Structured output validation.

### User Interface

![Gradio](https://img.shields.io/badge/Gradio-Interactive%20UI-orange?logo=gradio&logoColor=white)

- **Gradio:** Interactive web interface for submitting and classifying support tickets.

### Caching & Observability

![Redis](https://img.shields.io/badge/Upstash-Redis-red?logo=redis&logoColor=white)
![Langfuse](https://img.shields.io/badge/Langfuse-LLM%20Observability-purple)

- **Upstash Redis:** Cloud-based caching for storing and retrieving classification results.
- **Langfuse:** LLM observability, execution tracing, and monitoring.

### Data Handling & Evaluation

![Pandas](https://img.shields.io/badge/Pandas-Data%20Handling-150458?logo=pandas)
![Scikit Learn](https://img.shields.io/badge/Scikit--learn-Evaluation-F7931E?logo=scikitlearn)

- **Pandas:** Evaluation result handling.
- **Scikit-learn:** Classification evaluation metrics.

## 🏗️ Application Workflow

```mermaid
flowchart TD
    A["Customer submits support ticket"] --> B["Input Validation"]
    B --> C{"Valid Input?"}
    C -->|No| D["Return Validation Error"]
    C -->|Yes| E["Prompt Injection Detection"]
    E --> F{"Suspicious Input?"}
    F -->|Yes| G["Block Request"]
    F -->|No| H["Check Redis Cache"]
    H --> I{"Cache Hit?"}
    I -->|Yes| J["Return Cached Result"]
    I -->|No| K["Gemini + LangChain Processing"]
    K --> L["Ticket Classification"]
    L --> M["Priority & Queue Assignment"]
    M --> N["Sentiment & Topic Analysis"]
    N --> O["Response Generation"]
    O --> P["Validate Structured Output"]
    P --> Q["Store Result in Redis"]
    Q --> R["Display Results in Gradio"]
    J --> R
    R --> S["Human Review When Required"]
```

## ⚙️ Methods and Implementation

### 1. LLM-Based Ticket Classification

Uses independent analysis chains to identify:

- Ticket category.
- Ticket priority.
- Spam status.
- Customer sentiment.
- Important ticket topics.

### 2. Prompt Engineering

Uses structured prompts to guide the LLM in:

- Identifying the correct ticket category.
- Assigning priority based on the issue.
- Detecting spam.
- Extracting customer sentiment.
- Generating relevant customer responses.

### 3. Structured Output Parsing

Uses Pydantic output parsers to validate the structure of model responses and maintain consistent application outputs.

### 4. Input Validation

Validates:

- Required ticket fields.
- Empty and missing values.
- Input data types.
- Maximum ticket message length of 5,000 characters.

### 5. Prompt Injection Detection

Implements pattern-based detection to identify suspicious instructions, such as attempts to reveal system prompts or override application instructions.

Detected prompt-injection requests are blocked before model processing.

### 6. Redis Caching

Implements Upstash Redis to improve efficiency.

- Checks whether a ticket result already exists in the cache.
- Calls Gemini when a cache miss occurs.
- Stores the result for subsequent requests.
- Uses a one-hour cache expiration time.
- Returns cached results for repeated matching requests.

### 7. LLM Observability

Integrates Langfuse with LangChain to trace and inspect model execution and application runs.

### 8. Interactive Deployment

Uses Gradio to provide a user-friendly interface for submitting tickets and displaying classification results, generated responses, and internal support information.

## 📊 Evaluation Results

The application was evaluated using a manually prepared dataset containing **8 test cases**.

| Evaluation Metric | Result |
|---|---:|
| Category Accuracy | 100% |
| Priority Accuracy | 87.50% |
| Overall Exact Match | 87.50% |
| Total Evaluation Cases | 8 |

### Evaluation Observations

- All 8 test cases received the expected ticket category.
- 7 out of 8 test cases received the expected priority.
- Overall exact match was 87.50%.
- Additional evaluation data is required to assess performance across a wider range of customer support scenarios.

*Note: These results represent a small functional evaluation dataset and should not be interpreted as production-level performance guarantees.*

## 🛡️ Security & Reliability

The application incorporates:

- Input validation.
- Prompt-injection detection.
- Structured output validation.
- Redis-based caching.
- Human review flags.
- Langfuse execution tracing.

## 🧪 Testing Performed

The following application scenarios were tested:

- Normal customer support ticket processing.
- Billing-related ticket classification.
- Technical issue classification.
- Priority assignment and support queue routing.
- Customer response generation.
- Sentiment and topic extraction.
- Input validation.
- Prompt-injection detection and blocking.
- Redis connection and set/get operations.
- Redis cache miss and cache hit.
- Langfuse authentication and tracing.
- Gradio application launch and interaction.

## 🖥️ Application Screenshots

### Gradio Application

![Customer Support Ticket Classifier - Gradio Application](assets/gradio_normal_ticket.png)

### Security Guardrail Testing

![Prompt Injection Security Test](assets/gradio_security_test.png)

## 📁 Project Structure

```text
Project 1/
│
├── Customer_Support_Ticket_Classifier_Final_Updated.ipynb
│
├── README.md
│
└── assets/
    ├── gradio_normal_ticket.png
    └── gradio_security_test.png
```

*Update the notebook filename above if your uploaded notebook uses a different name.*

## 🚀 Installation & Execution

### Prerequisites

- Python
- Jupyter Notebook
- Google Gemini API key
- Upstash Redis REST URL and token
- Langfuse project credentials

### Steps to Run

1. Clone the repository.
2. Navigate to the Project 1 directory.
3. Open the Jupyter Notebook.
4. Install the required dependencies.
5. Configure Gemini, Upstash Redis, and Langfuse credentials.
6. Execute the notebook cells in sequence.
7. Launch the Gradio application.
8. Submit customer support tickets and inspect the results.

### Environment Variables

The application uses environment variables for API credentials and service configuration.

**Important:** Never upload API keys, Redis tokens, Langfuse secret keys, or other credentials to GitHub.


## 🌐 Live Application Deployment

The Customer Support Ticket Classifier is deployed using **Gradio** and can be accessed through the public link below.

🚀 **[Launch Customer Support Ticket Classifier](https://2a698d9e37e2f937dd.gradio.live/)**

The live application allows users to:
- Submit customer support tickets.
- Classify tickets into appropriate categories.
- Identify ticket priority and routing queue.
- Generate customer response drafts.
- View internal support information.

> **Note:** This is a temporary Gradio public sharing URL. The application must remain running in the hosting Jupyter session for the link to work.

## 🔮 Future Improvements

- Expand the evaluation dataset.
- Improve classification performance using more diverse test cases.
- Add advanced prompt-injection protection.
- Introduce persistent ticket history.
- Add user authentication and role-based access.
- Implement human feedback and correction mechanisms.
- Monitor model latency, token usage, and application performance.

## 👩‍💻 Author

**Bhuvaneshwari Rebba**

GitHub: [Bhuvaneshwari244](https://github.com/Bhuvaneshwari244)

---

### 🎓 Internship Project

Developed as part of the **Innomatics Research Labs – LLM Application Engineer Internship**.

---

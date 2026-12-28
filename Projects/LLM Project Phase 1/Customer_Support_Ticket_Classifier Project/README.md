# 🎫 Customer Support Ticket Classifier
## LLM-Powered Customer Support Automation | Innomatics Research Labs – Internship Project 1

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?logo=python" />
  <img src="https://img.shields.io/badge/LLM-Google%20Gemini-orange?logo=google" />
  <img src="https://img.shields.io/badge/Framework-LangChain-green" />
  <img src="https://img.shields.io/badge/Testing-8%2F8%20Passed-brightgreen" />
  <img src="https://img.shields.io/badge/Project-Completed-success" />
</p>

---

## 📌 Project Overview

Customer support teams receive a large number of customer tickets related to billing issues, technical problems, account access, product malfunctions, and general inquiries.

Manually reviewing, categorizing, prioritizing, and routing these tickets can be time-consuming and may result in inconsistent handling.

This project develops an **LLM-powered Customer Support Ticket Classifier** using Google Gemini and LangChain.

The application analyzes customer ticket text, identifies its category and priority, detects spam, determines sentiment, extracts relevant topics, assigns an appropriate support queue, and generates a professional response draft.

The application also creates a separate internal support-ticket record to assist support agents.

## 🎯 Project Objectives

- Automatically classify customer support tickets into Billing, Technical, and General categories.
- Assign ticket priority based on the urgency expressed in the message.
- Identify positive, neutral, and negative customer sentiment.
- Detect unsolicited promotional messages and irrelevant spam.
- Extract important topics from customer messages.
- Route tickets to appropriate support teams.
- Generate contextual and professional response drafts.
- Create structured internal support records.
- Validate the application using realistic test scenarios.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini | Large Language Model |
| LangChain | LLM application development and chain orchestration |
| Pydantic | Structured output validation |
| ChatPromptTemplate | Prompt engineering |
| RunnableParallel | Parallel execution of independent analysis tasks |
| RunnableBranch | Conditional routing and response selection |
| Pandas | Scenario testing and result analysis |
| Jupyter Notebook | Development and experimentation |
| Google AI Studio | Gemini API key configuration |

## 🏗️ Application Architecture

The application follows an 11-stage workflow.

### End-to-End Workflow

1. **Problem Understanding** – Define the customer support ticket classification problem.
2. **Install Required Libraries** – Install LangChain, Gemini integration, Pydantic, Pandas, and supporting libraries.
3. **Configure Gemini LLM** – Initialize the Gemini model and verify the API connection.
4. **Prompts and Output Parsers** – Define structured schemas and parsers for consistent results.
5. **Build Independent Analysis Chains** – Create five separate analysis chains.
6. **Parallel Execution** – Execute independent analysis tasks using RunnableParallel.
7. **Reply Generation Chains** – Generate responses based on priority and sentiment.
8. **Conditional Routing** – Select the appropriate support queue using RunnableBranch.
9. **Support Ticket Creation** – Build a separate internal support-ticket record.
10. **Complete Application Integration** – Combine the analysis, routing, and response-generation components.
11. **Scenario-Based Testing** – Validate the application using eight realistic test cases.

### 🔄 Application Flow

```text
             Customer Ticket
                    |
                    v
           Ticket Text Input
                    |
                    v
          Google Gemini + LangChain
                    |
                    v
       Independent Analysis Chains
                    |
       +------------+------------+
       |            |            |
       v            v            v
    Category     Sentiment    Priority
       |            |            |
       +------------+------------+
                    |
          +---------+---------+
          |                   |
          v                   v
      Spam Detection      Topic Extraction
          |                   |
          +---------+---------+
                    |
                    v
             Parallel Analysis
                    |
                    v
          Analysis Normalization
                    |
                    v
          Conditional Routing
                    |
          +---------+----------+
          |         |          |
          v         v          v
        Billing  Technical   General
        Support   Support    Support
          |
          v
      Response Generation
          |
          v
    Structured Final Output
          |
          +----------------------+
          |                      |
          v                      v
    Customer Response       Internal Ticket
        Draft                  Record
```

## 🧠 Five Independent Analysis Chains

The application uses five independent chains to analyze different aspects of a customer ticket.

| Analysis Chain | Responsibility |
|---|---|
| Category Classification | Identifies Billing, Technical, or General |
| Sentiment Analysis | Identifies Positive, Neutral, or Negative sentiment |
| Priority Classification | Assigns High, Medium, or Low priority |
| Spam Detection | Identifies unsolicited promotional or irrelevant spam |
| Topic Extraction | Extracts up to four relevant topics |

These chains are executed in parallel using LangChain's `RunnableParallel`.

## ⚙️ Priority Classification

The application determines ticket urgency using three priority levels.

| Priority | Description |
|---|---|
| High | Urgent impact, duplicate or incorrect charges requiring urgent attention, loss of essential access, or serious security concerns |
| Medium | Clear customer issues requiring support without stated immediate severe impact |
| Low | General questions, vague messages, or non-urgent requests |

The classification is based only on the information supplied in the ticket.

## 📬 Conditional Routing

The application assigns tickets to support queues using conditional routing.

| Condition | Routing Queue |
|---|---|
| Spam detected | Spam Review |
| Billing category | Billing Support |
| Technical category | Technical Support |
| Other High-priority tickets | Priority Support |
| Remaining tickets | General Support |

Billing and Technical tickets are routed to their specialist teams even when they have High priority.

## ✉️ Intelligent Response Generation

The application generates customer response drafts using separate response chains.

- **High-priority response:** Calm and empathetic response acknowledging urgent concerns.
- **Negative sentiment response:** Professional response acknowledging the customer's issue.
- **Neutral response:** Concise response requesting clarification when necessary.
- **Positive response:** Friendly acknowledgment of customer feedback.
- **Spam handling:** No public response is generated; the ticket is directed to spam review.

### Responsible Response Generation

The application follows important safeguards:

- Uses only the supplied ticket information.
- Does not invent customer or account details.
- Does not claim that an issue has already been resolved.
- Does not guarantee refunds, fixes, or timelines.
- Generates drafts for human review before sending.

## 📦 Final Output Structure

The customer-facing application returns exactly four fields:

```json
{
    "category": "Billing",
    "priority": "High",
    "routing_queue": "Billing Support",
    "response_draft": "I understand your concern about being charged twice for your subscription. The appropriate team should review it promptly."
}
```

### Internal Support Ticket Record

A separate internal record contains additional operational information:

- Ticket ID
- Communication channel
- Category
- Priority
- Routing queue
- Sentiment
- Extracted topics
- Spam detection result
- Human review requirement
- Ticket status

This internal record is kept separate from the four-field customer-facing output.

## 🧪 Scenario-Based Testing

The application was tested using eight realistic customer support scenarios.

| Test Case | Scenario | Expected Category | Result |
|---|---|---|---|
| 01 | Duplicate subscription charge | Billing | ✅ Passed |
| 02 | Password reset instructions | General | ✅ Passed |
| 03 | Vague customer complaint | General | ✅ Passed |
| 04 | Mobile application crash | Technical | ✅ Passed |
| 05 | Account access problem | Technical | ✅ Passed |
| 06 | Promotional spam message | General | ✅ Passed |
| 07 | Positive customer feedback | General | ✅ Passed |
| 08 | Suspected hacked account | Technical | ✅ Passed |

### Testing Summary

| Metric | Result |
|---|---:|
| Total test scenarios | 8 |
| Passed | 8 |
| Needs review | 0 |
| Overall test pass rate | 100% |

**Note:** The pass rate represents the eight defined scenario assertions in this notebook. It is not a measure of accuracy on a large independent dataset.

## 🚀 Installation and Execution

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Navigate to the Project Directory

```bash
cd Customer-Support-Ticket-Classifier
```

### 3. Install Required Libraries

```bash
pip install -U langchain langchain-google-genai grandalf pydantic pandas
```

### 4. Configure the Gemini API Key

1. Visit [Google AI Studio](https://aistudio.google.com/).
2. Create your Gemini API key.
3. Run the notebook's Gemini configuration cell.
4. Enter your API key when prompted.

The notebook uses `getpass` to request the API key securely rather than hardcoding it in the source code.

**Important:** Never upload your API key to GitHub.

### 5. Run the Jupyter Notebook

Open the notebook:

```bash
jupyter notebook
```

Run the cells sequentially from top to bottom.

The application initializes the Gemini model, creates the analysis chains, integrates the routing and response-generation components, and executes the scenario tests.

## 💡 Example Application

**Input Ticket:**

"The payment page shows an error whenever I try to complete my purchase."

**Generated Output:**

```json
{
    "category": "Technical",
    "priority": "Medium",
    "routing_queue": "Technical Support",
    "response_draft": "Thank you for reaching out. We understand that you are experiencing an error on the payment page. Could you please share the specific error message displayed?"
}
```

The application also generates an internal support record with the ticket analysis and review status.

*The exact response wording may vary between Gemini model runs.*

## 📁 Project Structure

```text
Customer-Support-Ticket-Classifier/
│
├── Customer_Support_Ticket_Classifier.ipynb
│
└── README.md
```

## ⚠️ Limitations and Future Enhancements

### Current Limitations

- Classification depends on the accuracy of the LLM's interpretation.
- Generated response drafts require approval by a human support agent.
- The application does not connect to actual customer accounts or payment systems.
- No live ticketing database or external support platform is integrated.
- Model outputs may vary between runs.
- API usage is subject to Gemini rate limits and quota availability.

### Future Enhancements

- Integrate with a live customer support ticketing system.
- Store ticket records in a database.
- Develop a web-based interface using Streamlit or Gradio.
- Add authentication and role-based access control.
- Implement ticket tracking and status management.
- Add monitoring, logging, and performance evaluation.
- Expand the scenario test suite and evaluate classification quality on a larger labeled dataset.

## 🎓 Key Learnings

Through this project, I gained practical experience in:

- Building LLM-powered applications using Google Gemini.
- Prompt engineering for structured classification tasks.
- Creating independent LangChain chains.
- Executing parallel tasks using RunnableParallel.
- Implementing conditional logic using RunnableBranch.
- Validating structured outputs using Pydantic.
- Generating context-aware response drafts.
- Integrating multiple LLM components into one application.
- Testing and evaluating LLM-based workflows.
- Applying responsible AI practices in customer support automation.

## 🏁 Conclusion

The Customer Support Ticket Classifier demonstrates how Large Language Models can be integrated into customer support workflows to automate ticket analysis, prioritization, routing, and response drafting.

By combining Google Gemini, LangChain, structured output parsing, parallel execution, and conditional routing, the application provides a modular approach to handling customer support messages.

The project successfully implements the core application workflow and passes all eight defined scenario tests.

This project represents practical experience in designing and developing LLM-based applications as part of the **LLM Application Engineer Internship at Innomatics Research Labs**.

---

## 👩‍💻 Author

**Your Name:** [Your Name]  
**Program:** LLM Application Engineer Internship  
**Organization:** Innomatics Research Labs  
**Project:** Project 1 – Customer Support Ticket Classifier

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.

#Python #GenerativeAI #LLM #GoogleGemini #LangChain #PromptEngineering #NLP #AIApplications #InnomaticsResearchLabs

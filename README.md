# 🏡 AI Real Estate Sales Agent with Tool Calling

An AI-powered Real Estate Sales Assistant built using **Python, FastAPI, LangChain, and Large Language Models (LLMs)**. The application automates property sales conversations by interacting with potential customers, understanding their requirements, retrieving property information, collecting customer details, and supporting business operations through an intelligent tool-calling architecture.

The project demonstrates how to build an AI agent that goes beyond simple chatbot interactions by integrating external tools, maintaining conversation history, and generating structured responses that can be stored in a database.

---

## 🚀 Project Overview

The AI Real Estate Sales Agent acts as a virtual property sales representative for **ABN Real Estate**.

It interacts with potential property buyers through natural language conversations and helps them find suitable residential properties based on their preferences, budget, and preferred locations.

Instead of relying entirely on predefined responses, the AI agent dynamically decides when to invoke specific tools to retrieve information or perform actions.

The application supports multiple LLM providers, allowing developers to switch between OpenAI and Anthropic models.

### Key Objectives

- Automate real estate customer interactions.
- Provide accurate property information using tool calling.
- Understand customer requirements through conversational AI.
- Extract and maintain customer information.
- Maintain conversation history using MySQL.
- Generate structured JSON responses for backend processing.
- Create an extensible architecture for integrating additional business tools.

---

## ✨ Key Features

### 1. AI-Powered Conversational Assistant
- Natural language conversations with potential property buyers.
- Supports English and Telugu conversations.
- Understands customer questions and property requirements.
- Maintains conversational context using previously stored messages.
- Provides personalised property recommendations based on customer preferences.

### 2. LLM Integration
Supports multiple Large Language Model providers through LangChain.

- OpenAI integration.
- Anthropic Claude integration.
- Configurable LLM provider and model.
- Centralised LLM client management.

### 3. Tool Calling Architecture

The application follows a modular tool-calling approach, allowing the AI agent to invoke specific tools depending on the user's requirements.

Examples of tool capabilities include:

| Tool | Responsibility |
|---|---|
| Property Details Tool | Retrieves property information from the property data source. |
| Email Tool | Sends property information and relevant details to customers through email. |
| CRM Tool | Supports customer information management and lead processing. |

The AI agent determines when a tool is required and uses the returned information to generate an appropriate response.

### 4. Property Information Management

The assistant can retrieve residential property information, including:

- Property name and ID.
- Property location.
- Property type.
- Property price.
- Number of bedrooms and bathrooms.
- Built-up area.
- Property amenities.
- Other relevant property specifications.

Example properties:

| Property ID | Property Name | Location | Price |
|---|---|---|---|
| ABN001 | ABN Sky Heights | Madhapur | ₹1.25 Crore |
| ABN002 | ABN Green Residency | Nallagandla | Based on property data |
| ABN003 | ABN Lake View | Kokapet | Based on property data |

### 5. Customer Information Extraction

The AI agent extracts important customer information from conversations.

Customer details include:

- Name
- Phone number
- Email address
- Budget
- Preferred location

The extracted information is returned in a structured JSON format, making it easier to integrate with databases and CRM systems.

### 6. Conversation History Management

MySQL is used to maintain customer conversation history.

The application retrieves previous conversations and supplies the relevant context to the LLM for subsequent interactions.

This enables:

- Context-aware conversations.
- Continuity between customer messages.
- Customer conversation tracking.
- Persistent conversation storage.

### 7. Structured JSON Responses

The application returns structured JSON responses instead of plain-text LLM outputs.

Example:

```json
{
    "ai_response": "We have a property available in Madhapur. Would you like to know more about it?",
    "customer_details": {
        "name": null,
        "phone_number": null,
        "email": null,
        "budget": null,
        "preferred_location": "Madhapur"
    }
}
```

This approach makes it easier for frontend applications and backend services to process AI-generated responses.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| AI Framework | LangChain |
| LLM Providers | OpenAI, Anthropic |
| Database | MySQL |
| Database Connectivity | PyMySQL |
| Configuration Management | Python Dotenv, Pydantic |
| API Server | Uvicorn |
| Response Format | JSON |
| Architecture | AI Agent with Tool Calling |

---

## 🏗️ Project Architecture

The application follows a modular architecture that separates API handling, business logic, LLM management, prompts, database models, and external tools.

### Project Structure

```text
AI_sales_agent_with_tool_calling/
│
├── config/
│   └── Configuration and application settings
│
├── controllers/
│   └── API endpoints and request handling
│
├── models/
│   └── Data models and database-related models
│
├── prompts/
│   └── AI system prompts and agent instructions
│
├── services/
│   └── Core AI agent and business logic
│
├── tools/
│   └── Custom tools for AI agent execution
│
├── app.py
│   └── FastAPI application entry point
│
├── requirements.txt
│   └── Python dependencies
│
├── .gitignore
│
└── README.md
```

---

## 🔄 How It Works

The application follows a conversational AI workflow.

**Step 1: Customer Interaction**

The customer sends a message to the AI Real Estate Assistant through the API.

**Step 2: Conversation History Retrieval**

The application retrieves the customer's previous conversation history from MySQL.

**Step 3: LLM Processing**

The conversation history, current message, and system instructions are supplied to the configured LLM.

**Step 4: Tool Selection**

Based on the customer's requirements, the AI agent determines whether an external tool needs to be invoked.

For example:
- Property-related questions → Property Details Tool.
- Email requests → Email Tool.
- Customer lead management → CRM Tool.

**Step 5: Tool Execution**

The selected tool executes the required operation and returns the result to the AI agent.

**Step 6: Response Generation**

The AI agent generates a natural language response and extracts available customer information.

**Step 7: Database Storage**

The conversation and structured customer information can be stored for future interactions.

**Step 8: API Response**

The application returns the final structured JSON response to the client.

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have installed:

- Python
- MySQL Server
- Git
- OpenAI API Key and/or Anthropic API Key

### 1. Clone the Repository

```bash
git clone https://github.com/akhilbontha/AI_sales_agent_with_tool_calling.git
```

Navigate to the project directory:

```bash
cd AI_sales_agent_with_tool_calling
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment.

**Linux / macOS:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your API credentials and database configuration.

Example:

```env
# LLM Configuration
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key

DEFAULT_LLM_PROVIDER=openai
OPEN_AI_DEFAULT_MODEL=your_openai_model
ANTHROPIC_DEFAULT_MODEL=your_anthropic_model

# MySQL Database Configuration
DB_HOST=localhost
DB_USER=your_database_user
DB_PORT=3306
DB_PASSWORD=your_database_password
DB_NAME=your_database_name
```

Make sure the environment variable names match the configuration used in your application.

**Important:** Never upload your `.env` file or API credentials to GitHub.

### 5. Run the Application

Start the FastAPI application using Uvicorn:

```bash
uvicorn app:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 📡 API Integration

The application exposes REST API endpoints through FastAPI.

The main chat functionality allows clients to send customer messages and receive AI-generated responses.

Example chat request:

```json
{
    "message": "I am looking for a 3 BHK apartment in Madhapur with a budget of 1.5 crore."
}
```

Example response:

```json
{
    "ai_response": "We have ABN Sky Heights available in Madhapur...",
    "customer_details": {
        "name": null,
        "phone_number": null,
        "email": null,
        "budget": "1.5 Crore",
        "preferred_location": "Madhapur"
    }
}
```

The exact request and response schemas depend on the API implementation.

---

## 🧠 Important AI Engineering Concepts Demonstrated

This project provides practical experience with several important AI engineering concepts:

- Building AI agents using LangChain.
- Implementing LLM tool calling.
- Integrating multiple LLM providers.
- Designing reusable custom tools.
- Prompt engineering and system instructions.
- Managing conversational context.
- Implementing persistent chat history.
- Extracting structured information from natural language.
- Generating database-friendly JSON responses.
- Integrating AI applications with REST APIs.
- Separating AI orchestration from business logic.

---

## 🔮 Future Enhancements

Potential improvements planned for the application include:

- WhatsApp integration for customer communication.
- Advanced property recommendation engine.
- Vector database integration for semantic property search.
- Retrieval-Augmented Generation (RAG).
- Automated lead qualification and scoring.
- CRM dashboard for managing customer enquiries.
- Multi-agent architecture for specialised real estate operations.
- Docker-based deployment.
- Cloud deployment using Microsoft Azure or AWS.
- Authentication and role-based access control.

---

## 👨‍💻 Author

**Akhil Bontha**

AI Engineer | Data Engineer | Python Developer

Interested in building AI-powered applications, intelligent automation systems, LLM integrations, and scalable backend solutions.

- GitHub: https://github.com/akhilbontha
- Project Repository: https://github.com/akhilbontha/AI_sales_agent_with_tool_calling

---

## 📄 License

This project is developed for learning, experimentation, and demonstrating practical AI agent development using modern LLM technologies.

Add an appropriate open-source license before permitting external reuse or distribution.
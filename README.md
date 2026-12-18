# ai-devops-assistant
AI-powered DevOps Assistant using Python, LLMs and MCP


# AI DevOps Assistant

An AI-powered DevOps assistant built with Python, OpenAI and the Model Context Protocol (MCP). It uses an AI agent to understand DevOps queries and execute monitoring tools for system health, Docker and Kubernetes.

## Features

### 1. System Monitoring
- CPU usage monitoring
- Memory usage monitoring
- Disk usage monitoring
- System information and health analysis
- Application logging and error handling

### 2. Docker Monitoring
- Check Docker availability and status
- List all containers
- List running containers
- Handle Docker command errors

### 3. Kubernetes Monitoring
- Check Kubernetes cluster status
- List pods
- List nodes
- List deployments

### 4. AI Agent
- Understand natural-language DevOps queries
- Select relevant MCP tools automatically
- Execute selected tools
- Interpret tool results and provide responses
- Handle unknown tools and execution errors

### 5. MCP Integration
The project uses MCP to expose monitoring capabilities as tools.

**11 registered MCP tools:**

| Category | Tools |
|---|---|
| System | `system_health`, `cpu_usage`, `memory_usage`, `disk_usage` |
| Docker | `docker_status`, `all_containers`, `running_containers` |
| Kubernetes | `kubernetes_status`, `all_pods`, `all_nodes`, `all_deployments` |

## Architecture

```mermaid
flowchart TD
    A[User] --> B[CLI - main.py]
    B --> C[AI Agent]
    C --> D[OpenAI API]
    C --> E[MCP Client]
    E --> F[MCP Server]
    F --> G[System Monitoring]
    F --> H[Docker Monitoring]
    F --> I[Kubernetes Monitoring]
    G --> J[Tool Results]
    H --> J
    I --> J
    J --> E
    E --> C
    C --> K[AI Response]
    K --> A
```

## Tech Stack

- Python
- OpenAI API
- Model Context Protocol (MCP)
- Docker
- Kubernetes
- psutil
- pytest
- python-dotenv

## Project Structure

```text
ai-devops-assistant/
├── app/
│   ├── main.py
│   ├── ai/
│   │   ├── llm.py
│   │   ├── mcp_client.py
│   │   └── agent.py
│   ├── mcp_server/
│   │   ├── server.py
│   │   └── test_connection.py
│   └── tools/
│       ├── system_tools.py
│       ├── docker_tools.py
│       └── kubernetes_tools.py
├── tests/
│   ├── test_system_tools.py
│   ├── test_docker_tools.py
│   ├── test_kubernetes_tools.py
│   ├── test_agent.py
│   └── test_main.py
├── docs/
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Mp82003/ai-devops-assistant.git
cd ai-devops-assistant
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

Never commit your API key or `.env` file to GitHub.

## Run the Application

Start the interactive CLI:

```bash
python -m app.main
```

Example queries:

```text
Check my system health
Show running Docker containers
Check Kubernetes pods
Why is my CPU usage high?
```

The CLI asks for confirmation before the first OpenAI API request. API usage may incur charges.

## Run Tests

Run the complete test suite:

```bash
python -m pytest -v
```

The project currently has **27 automated tests passing**, covering system monitoring, Docker, Kubernetes, AI agent behavior and CLI functionality.

The AI agent and CLI tests use mocks to avoid unnecessary API calls.

## Security and Reliability

- API keys are stored in environment variables.
- `.env` and virtual environment files are excluded through `.gitignore`.
- Monitoring tools use predefined commands rather than arbitrary user-provided shell commands.
- Error handling and logging are implemented.
- Automated tests verify important application behavior.

## Future Improvements

- Add more DevOps monitoring capabilities.
- Improve Kubernetes troubleshooting and diagnostics.
- Add Prometheus and Grafana integration.
- Introduce a web-based dashboard.
- Expand AI-powered incident analysis.
- Add more automated integration tests.

## Author

**Muskan Patel**

GitHub: [Mp82003](https://github.com/Mp82003)

Project: [AI DevOps Assistant](https://github.com/Mp82003/ai-devops-assistant)

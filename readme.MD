# Configurable Decision Platform

A backend system that processes workflow requests, evaluates configurable business rules, executes workflow stages, and produces explainable decisions.

This platform is designed to simulate real-world enterprise decision systems used in loan approval, vendor onboarding, and claim processing.

---

## Overview

Many business processes require automated decision workflows where incoming requests are evaluated against predefined rules.  
This project implements a *configurable decision engine* capable of:

- Accepting structured workflow requests
- Evaluating configurable rules
- Executing workflow decisions
- Handling duplicate requests safely
- Maintaining decision audit logs
- Handling dependency failures with retry mechanisms

The system is designed to be *generic and extensible*, allowing new workflows to be added via configuration without modifying application code.

---

## System Features

- REST API built with *FastAPI*
- Configurable workflows using *JSON configuration*
- Dynamic *rule evaluation engine*
- Workflow decision engine
- Idempotency support for duplicate requests
- Audit logging for decision transparency
- External dependency simulation
- Retry mechanism for failure handling
- Clear decision explanations

---

## Architecture

The system follows a modular architecture with clearly separated components.


Client
↓
FastAPI API Layer
↓
Configuration Loader
↓
Rule Engine
↓
Workflow Engine
↓
Idempotency Manager
↓
Audit Logger


Each component performs a specific responsibility to maintain modularity and extensibility.

---

## Project Structure


decision-system
│
├── app
│ ├── main.py
│ ├── rule_engine.py
│ ├── workflow_engine.py
│ └── config_loader.py
│
├── config
│ └── workflows.json
│
├── tests
│
├── images
│
├── requirements.txt
├── README.md
└── architecture.md


---

## Installation

Clone the repository


git clone https://github.com/YOUR_USERNAME/decision-workflow-system.git

cd decision-workflow-system


Install dependencies


pip install -r requirements.txt


Start the server


uvicorn app.main:app --reload


Server will start at


http://127.0.0.1:8000


---

## API Documentation

Interactive API documentation is available via Swagger.


http://127.0.0.1:8000/docs


### Example Request

POST /process_request


{
"request_id": "101",
"workflow": "loan_approval",
"salary": 60000,
"credit_score": 720
}


### Example Response


{
"decision": "approved",
"rule_trace": [
{
"rule": "salary_check",
"input": 60000,
"result": "pass"
},
{
"rule": "credit_score_check",
"input": 720,
"result": "pass"
}
]
}


---

## Configurable Workflows

Workflows are defined in configuration files.


config/workflows.json


Example rule definition:


{
"name": "salary_check",
"field": "salary",
"operator": ">",
"value": 50000
}


This allows rule changes without modifying the application code.

---

## Idempotency Handling

Each request contains a unique *request_id*.

If the system receives a request with an already processed request_id, it returns the previously generated decision instead of processing the request again.

This ensures safe retry behaviour and prevents duplicate operations.

---

## Audit Logging

The system records a full audit trail for every processed request.

Each audit log contains:

- request_id
- rules evaluated
- rule results
- final decision

This makes the decision process transparent and explainable.

---

## Failure Handling

The system simulates external dependency failures.

If an external dependency fails:

1. The system retries the operation up to *three times*
2. If retries fail, the request is marked as *manual_review*

This behaviour mimics real-world resilient workflow systems.

---

## Possible Improvements

Future enhancements may include:

- Replace in-memory storage with *PostgreSQL*
- Use *Redis* for idempotency management
- Introduce *Kafka or RabbitMQ* for asynchronous workflows
- Implement distributed workflow orchestration
- Add authentication and role-based access control

---
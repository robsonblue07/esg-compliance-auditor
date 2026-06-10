# Enterprise Multi-Agent Compliance & ESG Auditor 🚀

## Overview
An autonomous, state-driven Multi-Agent System designed to evaluate corporate sustainability reports and vendor contracts against strict ESG (Environmental, Social, and Governance) compliance frameworks. 

Built for enterprise production environments, this architecture bridges the gap between raw Large Language Models and secure corporate workflows by prioritizing strict data extraction, deterministic risk evaluation, and mandatory **Human-in-the-Loop (HITL)** interventions for critical policy violations.

## Core Architecture & Engineering Principles

Unlike standard "black-box" LLM wrappers, this system utilizes a highly controlled **LangGraph** state machine:

1. **Strict Data Extraction (Zero Hallucination):** Utilizes `gpt-4o` combined with `Pydantic` to enforce a rigid JSON schema. The LLM is forced to extract specific environmental, social, and governance metrics. If a metric is missing, it cannot hallucinate a value; it must flag it or fail predictably.
2. **Deterministic Risk Evaluation:** The extracted data is passed to a pure Python deterministic node. Business rules and compliance thresholds (e.g., minimum waste recycling percentages, zero child labor verification) are evaluated using hardcoded logic, ensuring maximum security and reliability.
3. **Conditional Routing & Human-in-the-Loop (HITL):** The graph features an intelligent routing edge. If the deterministic evaluation yields a `HIGH` or `CRITICAL` risk level, the automated approval flow is instantly halted, and the state is routed to a human reviewer for manual auditing.

## Tech Stack
* **Orchestration:** LangGraph (StateGraph, Conditional Edges)
* **LLM Foundation:** OpenAI API (`gpt-4o`)
* **Structured Output Validation:** Pydantic / LangChain Core
* **Language:** Python 3.10+

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/robsonblue07/esg-compliance-auditor.git](https://github.com/robsonblue07/esg-compliance-auditor.git)
   cd esg-compliance-auditor
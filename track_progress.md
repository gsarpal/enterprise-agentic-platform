**SCOPE**

Business Problem
        ↓
Canonical Business Object (high level only)
        ↓
Data Ingestion
        ↓
Validation
        ↓
Knowledge Layer
        ↓
Embeddings
        ↓
RAG
        ↓
Planning
        ↓
Agent
        ↓
Tools
        ↓
Human-in-the-loop
        ↓
Observability


| Priority | Pattern           | Importance                        |
| -------- | ----------------- | --------------------------------- |
| ⭐⭐⭐⭐⭐    | ReAct             | Foundation of almost every agent  |
| ⭐⭐⭐⭐⭐    | Plan-and-Execute  | Enterprise workflow decomposition |
| ⭐⭐⭐⭐⭐    | Supervisor-Worker | Multi-agent orchestration         |
| ⭐⭐⭐⭐⭐    | Human-in-the-Loop | Enterprise governance             |
| ⭐⭐⭐⭐     | Reflection        | Quality improvement               |
| ⭐⭐⭐⭐     | RAG / GraphRAG    | Enterprise knowledge              |
| ⭐⭐⭐⭐     | Event-Driven      | Scalable architecture             |
| ⭐⭐⭐      | Swarm             | Specialized use cases             |
| ⭐⭐⭐      | Tree of Thoughts  | Advanced reasoning                |
| ⭐⭐       | Blackboard        | Niche distributed AI              |


Enterprise AI Agentic architecture

                        USERS / ENTERPRISE APPLICATIONS
                                      │
                                      ▼
                            API Gateway / FastAPI
                                      │
                                      ▼
                        ORCHESTRATION LAYER
 ┌─────────────────────────────────────────────────────────────┐
 │                                                             │
 │ Goal Management                                             │
 │ Context Engineering                                         │
 │ Planner                                                     │
 │ Task Decomposition                                          │
 │ Workflow Orchestration                                      │
 │ Human-in-the-Loop                                           │
 │                                                             │
 └─────────────────────────────────────────────────────────────┘
                                      │
             ┌────────────────────────┼─────────────────────────┐
             ▼                        ▼                         ▼
      Enrollment Agent        Resolution Agent         Validation Agent
             │                        │                         │
             └──────────────┬─────────┴──────────────┬──────────┘
                            ▼
                  AGENT EXECUTION LAYER
          (ReAct / Reflection / Tool Calling)
                            │
        ┌───────────────────┼────────────────────┐
        ▼                   ▼                    ▼
     Memory            Knowledge           Tool Manager
                            │
          ┌─────────────────┼────────────────────────────┐
          ▼                 ▼                            ▼
      PostgreSQL       pgvector                 Enterprise APIs
                            │
          ┌─────────────────┼────────────────────────────┐
          ▼                 ▼                            ▼
       SQL Data        Vector Search             REST / SAP / CRM

# Cost-Aware Agent Router — Database ERD

**Version:** 1.0  
**Database:** MySQL 8.4  
**ORM:** SQLAlchemy 2.1

```mermaid
erDiagram
    USERS ||--o{ RESEARCH_TASKS : creates
    RESEARCH_TASKS ||--o{ TASK_STEPS : contains
    TASK_STEPS ||--o{ MODEL_ATTEMPTS : records

    USERS {
        UUID id PK
        string email UK
        int free_tasks_used
        datetime created_at
        datetime updated_at
    }

    RESEARCH_TASKS {
        UUID id PK
        UUID user_id FK
        text input_prompt
        string status
        datetime created_at
        datetime started_at
        datetime completed_at
        datetime updated_at
    }

    TASK_STEPS {
        UUID id PK
        UUID task_id FK
        int step_number
        text description
        string status
        string selected_model
        datetime created_at
        datetime started_at
        datetime completed_at
    }

    MODEL_ATTEMPTS {
        UUID id PK
        UUID step_id FK
        int attempt_number
        string provider
        string model_name
        string model_tier
        string status
        int input_tokens
        int output_tokens
        int latency_ms
        text error_message
        datetime started_at
        datetime completed_at
    }
```

# Database schema

```mermaid
erDiagram
    users ||--o{ companies : owns
    users ||--o{ applications : owns
    users ||--o{ email_messages : receives
    companies ||--o{ applications : "applied at"
    companies ||--o{ contacts : has
    applications ||--o{ application_events : "status history"
    applications ||--o{ reminders : has
    applications ||--o{ email_messages : "linked to"

    users { int id PK  string email UK  string hashed_password  string inbound_alias UK }
    companies { int id PK  int user_id FK  string name  string website  string location }
    applications { int id PK  int user_id FK  int company_id FK  string position_title  enum status  enum contract_type  date applied_on  date deadline  int board_position }
    application_events { int id PK  int application_id FK  enum from_status  enum to_status  string source  datetime created_at }
    contacts { int id PK  int company_id FK  string name  string role  string email }
    reminders { int id PK  int application_id FK  datetime due_at  string message  datetime sent_at }
    email_messages { int id PK  int user_id FK  int application_id FK  string message_id UK  string subject  text body_text  enum detected_status  float confidence }
```

## Design decisions
- **Status history in its own table** (`application_events`): gives a timeline, funnel analytics (applied -> interview -> offer) and an audit trail for automatic email updates (`source = email`).
- **`board_position`** keeps Kanban ordering stable after drag-and-drop.
- **Every row is scoped by `user_id`** (directly or through its parent): every query must filter by the current user.
- **Raw emails stored** so the parser can be improved and re-run (`detected_status`, `confidence`).
- **Reminders** are picked by a scheduler: `due_at <= now() AND sent_at IS NULL`.
- Deleting a company with applications is blocked (`RESTRICT`); deleting a user cascades.

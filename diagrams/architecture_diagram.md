flowchart TD
    A[Medical Staff / IT User] --> B[Streamlit Web Dashboard]

    B --> C[Create New Ticket]
    B --> D[Update Ticket Status]
    B --> E[Add Comment]
    B --> F[View Analytics Dashboard]

    C --> G[Python Application Logic]
    D --> G
    E --> G
    F --> G

    G --> H[PostgreSQL Database]

    H --> I[tickets table]
    H --> J[ticket_comments table]
    H --> K[ticket_history table]
    H --> L[employees table]
    H --> M[departments table]
    H --> N[systems table]
    H --> O[it_staff table]

    I --> P[Dashboard Metrics and Charts]
    J --> P
    K --> P
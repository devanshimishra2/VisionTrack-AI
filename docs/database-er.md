# Database ER Diagram

```mermaid
erDiagram
  USERS ||--o{ CAMERAS : owns
  USERS ||--o{ REPORTS : creates
  ROLES ||--o{ USERS : grants
  CAMERAS ||--o{ VIDEOS : records
  VIDEOS ||--o{ FRAMES : contains
  FRAMES ||--o{ DETECTIONS : emits
  ENTITIES ||--o{ DETECTIONS : aggregates
  ENTITIES ||--o{ TRACKING_HISTORY : moves
  CAMERAS ||--o{ ALERTS : triggers
  USERS ||--o{ ALERTS : receives
  VIDEOS ||--o{ REPORTS : summarizes
```

# AI Pipeline

```mermaid
flowchart TD
  A[Video Frame / Stream Chunk] --> B[YOLOv11 Detection]
  B --> C[ByteTrack / DeepSORT]
  C --> D[Entity Association]
  D --> E[FastReID / OSNet]
  D --> F[Optional Face Detection]
  D --> G[License Plate OCR]
  E --> H[Cross-Camera Timeline]
  F --> H
  G --> H
  H --> I[Alerts / Heatmaps / Reports]
```

from datetime import datetime


def build_investigation_summary(title: str, findings: list[str]) -> dict:
    return {
        "title": title,
        "summary": "\n".join(findings),
        "generated_at": datetime.utcnow().isoformat(),
        "format": "pdf",
    }

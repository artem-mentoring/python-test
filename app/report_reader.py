from __future__ import annotations

import json
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from app.config import RESULTS_DIR
from app.reporting import report_signature_status


class ReportReaderApp:
    def __init__(self) -> None:
        self.console = Console()

    def run(self) -> None:
        reports = sorted(RESULTS_DIR.glob("*.json"), reverse=True)
        if not reports:
            self.console.print("No saved reports found.")
            return

        self.console.print(Panel(f"Found {len(reports)} saved reports in {RESULTS_DIR}", title="Assessment Reports"))
        for report_path in reports[:10]:
            self.render_report_summary(report_path)

    def render_report_summary(self, report_path: Path) -> None:
        payload = json.loads(report_path.read_text(encoding="utf-8"))
        session = payload["session"]
        result = payload["result"]
        session_id = session.get("session_id", "legacy-report")
        signature_status = report_signature_status(payload)
        table = Table.grid(padding=(0, 1))
        table.add_row(f"Session ID: {session_id}")
        table.add_row(f"Signature status: {signature_status}")
        table.add_row(f"Student: {session['student_name']}")
        table.add_row(f"Language: {session['language']}")
        table.add_row(f"Started: {session['started_at']}")
        table.add_row(f"Questions: {session['total_answered']}")
        table.add_row(f"Correct: {session['total_correct']}")
        table.add_row(f"Mistakes: {session['total_incorrect']}")
        table.add_row(f"Estimated level: {result['estimated_level']}")
        table.add_row(f"JSON: {report_path}")
        table.add_row(f"CSV: {report_path.with_suffix('.csv')}")
        self.console.print(Panel(table, title=report_path.name))


def main() -> None:
    ReportReaderApp().run()


if __name__ == "__main__":
    main()

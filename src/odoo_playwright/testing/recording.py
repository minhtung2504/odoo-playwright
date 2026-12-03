"""Per-test business flow, prepared data, screenshots and cleanup evidence."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path


class FlowRecorder:
    def __init__(self, directory, test_id, token):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.test_id = test_id
        self.token = token
        self.events = []
        self.add("start", test_id, token=token)

    def add(self, kind, text, **data):
        self.events.append({"time": datetime.now(timezone.utc).isoformat(),
                            "kind": kind, "text": text, **data})
        self.flush()

    def flush(self):
        payload = {"test": self.test_id, "token": self.token, "events": self.events}
        (self.directory / "flow.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        lines = ["# " + self.test_id, "", "Test data: " + self.token, ""]
        for index, event in enumerate(self.events, 1):
            lines.extend([f"## {index}. [{event['kind']}] {event['text']}", "", event["time"], ""])
            details = {k:v for k,v in event.items() if k not in ("time","kind","text","screenshot")}
            if details:
                lines.extend(["```json", json.dumps(details, ensure_ascii=False, indent=2), "```", ""])
            if event.get("screenshot"):
                lines.extend(["![Bước test](" + event["screenshot"] + ")", ""])
        (self.directory / "flow.md").write_text("\n".join(lines), encoding="utf-8")

    async def capture(self, ui, text, **data):
        name = f"step-{len(self.events):02d}.png"
        await ui.page.screenshot(path=str(self.directory / name), mask=[ui.page.locator("input[type=password]")])
        self.add("step", text, screenshot=name, **data)

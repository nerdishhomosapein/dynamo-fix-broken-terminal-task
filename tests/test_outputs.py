"""Verify /app/report.json against ground truth recomputed from the input log.

The expected values are derived independently from /app/access.log at verify
time, so the checks test the real outcome (not merely that a file exists) and
stay correct if the log is ever changed.
"""

import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")

_REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS|TRACE) (\S+) ')


def _expected():
    paths, ips, total = Counter(), set(), 0
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = _REQUEST_RE.search(line)
        if m:
            paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def _load_report():
    assert REPORT_PATH.exists(), f"{REPORT_PATH} not found"
    text = REPORT_PATH.read_text()
    assert text.strip(), f"{REPORT_PATH} is empty"
    data = json.loads(text)  # fails the test if not valid JSON
    assert isinstance(data, dict), "report.json must be a JSON object"
    return data


def test_report_is_valid_json_object():
    """Criterion 1: The file /app/report.json exists and contains a single
    valid JSON object."""
    _load_report()


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines in
    /app/access.log."""
    data = _load_report()
    assert data.get("total_requests") == _expected()["total_requests"]


def test_unique_ips():
    """Criterion 3: unique_ips equals the count of distinct client IP addresses
    in the log."""
    data = _load_report()
    assert data.get("unique_ips") == _expected()["unique_ips"]


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path in the
    log."""
    data = _load_report()
    assert data.get("top_path") == _expected()["top_path"]

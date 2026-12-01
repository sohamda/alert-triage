import pytest

from alert_triage.parse import LogEvent, parse_log_line


def test_parses_three_fields_with_unknown_service():
    event = parse_log_line(
        "2026-11-21T02:00:04Z | ERROR | nightly export failed: disk quota exceeded"
    )
    assert event == LogEvent(
        timestamp="2026-11-21T02:00:04Z",
        level="ERROR",
        service="unknown",
        message="nightly export failed: disk quota exceeded",
    )


@pytest.mark.parametrize("line", ["", "timestamp", "timestamp | ERROR"])
def test_rejects_fewer_than_three_fields(line):
    with pytest.raises(ValueError):
        parse_log_line(line)


def test_parses_four_fields():
    event = parse_log_line("2026-11-20T08:14:03Z | ERROR | billing-api | upstream timed out")
    assert event == LogEvent(
        timestamp="2026-11-20T08:14:03Z",
        level="ERROR",
        service="billing-api",
        message="upstream timed out",
    )


def test_message_may_contain_the_separator():
    event = parse_log_line("2026-11-20T08:14:03Z | INFO | api | a | b")
    assert event.message == "a | b"

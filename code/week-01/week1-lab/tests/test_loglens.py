from week1 import loglens

GOOD = "2026-01-07T09:00:00Z ERROR llm user=u0001 latency_ms=250 msg=timeout after 30s"
SAMPLE = [
    GOOD,
    "2026-01-07T09:00:01Z INFO planner user=u0002 latency_ms=100 msg=ok",
    "#### corrupted line",
    "2026-01-07T09:00:02Z INFO planner user=u0001 latency_ms=300 msg=ok",
]


def test_parse_line_keeps_spaces_in_the_message():
    record = loglens.parse_line(GOOD + "\n")
    assert record["msg"] == "timeout after 30s"
    assert record["latency_ms"] == 250


def test_parse_line_rejects_a_non_numeric_latency():
    assert loglens.parse_line(GOOD.replace("latency_ms=250", "latency_ms=fast")) is None


def test_percentile_uses_nearest_rank():
    assert loglens.percentile([50, 15, 40, 20, 35], 30) == 20
    assert loglens.percentile([50, 15, 40, 20, 35], 100) == 50


def test_main_summarises_a_small_log(tmp_path, capsys):
    log = tmp_path / "app.log"
    log.write_text("\n".join(SAMPLE) + "\n", encoding="utf-8")

    code = loglens.main([str(log), "--top", "1"])

    out = capsys.readouterr().out
    assert code == loglens.EXIT_OK
    assert "records        : 3" in out
    assert "malformed      : 1" in out
    assert "distinct users : 2" in out
    assert "     1  timeout after 30s" in out


def test_main_reports_an_unreadable_file(tmp_path, capsys):
    code = loglens.main([str(tmp_path / "missing.log")])

    captured = capsys.readouterr()
    assert code == loglens.EXIT_READ_ERROR
    assert captured.out == ""
    assert "cannot read" in captured.err

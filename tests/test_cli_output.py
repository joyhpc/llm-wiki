import io
import sys

import click
import pytest

from llm_wiki.cli import cli


@pytest.mark.parametrize("encoding, prefix", [("gbk", "[OK]"), ("utf-8", "✓")])
def test_init_uses_terminal_encoding(tmp_path, monkeypatch, encoding, prefix):
    monkeypatch.chdir(tmp_path)
    data = io.BytesIO()
    stream = io.TextIOWrapper(data, encoding=encoding)
    monkeypatch.setattr(sys, "stdout", stream)
    cli.main(["init"], standalone_mode=False)
    stream.flush()
    assert data.getvalue().decode(encoding).strip() == f"{prefix} Wiki 和 Personal 目录结构已初始化"
    assert stream.encoding == encoding


def test_invalid_target_keeps_error_on_stderr(monkeypatch):
    data = io.BytesIO()
    stream = io.TextIOWrapper(data, encoding="gbk")
    monkeypatch.setattr(sys, "stderr", stream)
    with pytest.raises(click.Abort):
        cli.main(["ingest", "wrong🙂", "example.md"], standalone_mode=False)
    stream.flush()
    assert "错误: target" in data.getvalue().decode("gbk")

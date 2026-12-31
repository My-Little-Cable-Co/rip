from unittest.mock import patch

import pytest

from rip.rip import Rip


def handbrake_args():
    with patch("rip.rip.subprocess.run") as run:
        Rip().handbrake("/disc", "2", "3-5", "Movie title.m4v")
    run.assert_called_once()
    assert run.call_args.kwargs == {"text": True}
    return run.call_args.args[0]


def test_default_handbrake_options(monkeypatch):
    monkeypatch.delenv("RIP_HANDBRAKE_OPTIONS", raising=False)
    assert handbrake_args() == [
        "HandBrakeCLI", "--preset", "Fast 480p30", "--decomb", "--markers",
        "--encoder", "x264", "--title", "2", "--chapters", "3-5",
        "-i", "/disc", "-o", "Movie title.m4v",
    ]


def test_custom_handbrake_options(monkeypatch):
    monkeypatch.setenv("RIP_HANDBRAKE_OPTIONS", '--preset "My preset" --grayscale --encoder x265')
    assert handbrake_args() == [
        "HandBrakeCLI", "--preset", "My preset", "--grayscale", "--encoder", "x265",
        "--title", "2", "--chapters", "3-5", "-i", "/disc", "-o", "Movie title.m4v",
    ]


def test_invalid_quoting_does_not_start_handbrake(monkeypatch):
    monkeypatch.setenv("RIP_HANDBRAKE_OPTIONS", '--preset "unfinished')
    with patch("rip.rip.subprocess.run") as run, pytest.raises(ValueError):
        Rip().handbrake("/disc", "2", "3-5", "movie.m4v")
    run.assert_not_called()

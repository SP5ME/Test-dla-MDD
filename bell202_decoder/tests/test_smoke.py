"""Smoke tests for Bell 202 decoder."""

import pytest

from bell202.config import DecoderConfig
from bell202.nrzi import decode_nrzi
from bell202.pipeline import run_file_decoder
from bell202.types import DecoderResult, ToneDecision


def test_imports() -> None:
    """Test that all core modules can be imported."""
    # If this test passes, all imports succeeded
    assert True


def test_config_creation() -> None:
    """Test that DecoderConfig can be instantiated."""
    config = DecoderConfig()
    assert config.baud_rate == 1200
    assert config.mark_freq == 1200
    assert config.space_freq == 2200
    assert config.window_size == 256
    assert config.hop_size == 128


def test_tone_decision_creation() -> None:
    """Test that ToneDecision dataclass works."""
    decision = ToneDecision(
        sample_index=0,
        time_s=0.0,
        energy_mark=0.5,
        energy_space=0.3,
        dominant_tone="MARK",
    )
    assert decision.dominant_tone == "MARK"
    assert decision.energy_mark == 0.5


def test_decoder_result_creation() -> None:
    """Test that DecoderResult dataclass works."""
    result = DecoderResult(
        source_path="test.wav",
        sample_rate=8000,
        samples_count=1000,
        tone_trace_count=10,
        symbol_count=5,
        bit_count=0,
        bits=[],
    )
    assert result.sample_rate == 8000
    assert result.bit_count == 0


def test_nrzi_decode_basic() -> None:
    """Test basic NRZI decoding."""
    # [1, 1, 0, 0, 1] -> [no-change, change, no-change, change]
    # -> [1, 0, 1, 0]
    states = [1, 1, 0, 0, 1]
    bits = decode_nrzi(states)
    assert bits == [1, 0, 1, 0]


def test_nrzi_decode_empty() -> None:
    """Test NRZI decoding with empty input."""
    bits = decode_nrzi([])
    assert bits == []


def test_nrzi_decode_single() -> None:
    """Test NRZI decoding with single state (no bits)."""
    bits = decode_nrzi([1])
    assert bits == []


def test_nrzi_decode_all_same() -> None:
    """Test NRZI decoding with all same states (all 1s)."""
    states = [1, 1, 1, 1, 1]
    bits = decode_nrzi(states)
    assert bits == [1, 1, 1, 1]


def test_nrzi_decode_alternating() -> None:
    """Test NRZI decoding with alternating states."""
    states = [0, 1, 0, 1, 0]
    bits = decode_nrzi(states)
    assert bits == [0, 0, 0, 0]

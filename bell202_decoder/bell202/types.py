"""Data types for Bell 202 decoder pipeline."""

from dataclasses import dataclass, field


@dataclass
class ToneDecision:
    """Single tone detection decision.
    
    Attributes:
        sample_index: Sample position in the signal.
        time_s: Time in seconds.
        energy_mark: Energy detected at mark frequency (1200 Hz).
        energy_space: Energy detected at space frequency (2200 Hz).
        dominant_tone: Detected tone type ('MARK', 'SPACE', or 'UNKNOWN').
    """
    sample_index: int
    time_s: float
    energy_mark: float
    energy_space: float
    dominant_tone: str


@dataclass
class DecoderResult:
    """Final result of WAV file decoding.
    
    Attributes:
        source_path: Path to the input WAV file.
        sample_rate: Sample rate in Hz.
        samples_count: Total number of audio samples.
        tone_trace_count: Number of tone decisions generated.
        symbol_count: Number of symbols recovered.
        bit_count: Number of bits decoded.
        bits: List of decoded bits (0 and 1).
    """
    source_path: str
    sample_rate: int
    samples_count: int
    tone_trace_count: int
    symbol_count: int
    bit_count: int
    bits: list[int] = field(default_factory=list)

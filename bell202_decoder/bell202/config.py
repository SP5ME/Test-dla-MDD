"""Configuration for Bell 202 decoder."""

from dataclasses import dataclass


@dataclass
class DecoderConfig:
    """Configuration parameters for Bell 202 decoder.
    
    Attributes:
        sample_rate_hint: Expected sample rate. If None, auto-detect from WAV.
        baud_rate: Symbol baud rate (default: 1200 for Bell 202).
        mark_freq: Frequency for mark tone (default: 1200 Hz).
        space_freq: Frequency for space tone (default: 2200 Hz).
        window_size: FFT window size for tone detection.
        hop_size: Hop size for sliding window analysis.
    """
    sample_rate_hint: int | None = None
    baud_rate: int = 1200
    mark_freq: int = 1200
    space_freq: int = 2200
    window_size: int = 256
    hop_size: int = 128

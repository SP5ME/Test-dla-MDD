"""Tone detection for Bell 202 decoder.

This module provides placeholder implementations for Bell 202 tone detection.
Full DSP implementation will be added in future phases.
"""

import numpy as np

from bell202.config import DecoderConfig
from bell202.types import ToneDecision


def detect_tones(
    samples: np.ndarray, sample_rate: int, config: DecoderConfig
) -> list[ToneDecision]:
    """Detect Bell 202 tones in audio signal.
    
    Placeholder implementation that returns skeleton tone decisions.
    Actual DSP (FFT-based tone detection) will be implemented next.
    
    Args:
        samples: Audio samples (float32).
        sample_rate: Sample rate in Hz.
        config: DecoderConfig with tone frequencies and window parameters.
        
    Returns:
        List of ToneDecision objects with detected tones.
    """
    decisions = []
    
    # Placeholder: iterate through signal with hop size and create decisions
    for i in range(0, len(samples) - config.window_size, config.hop_size):
        time_s = i / sample_rate
        
        # Placeholder decision: UNKNOWN with zero energy
        decision = ToneDecision(
            sample_index=i,
            time_s=time_s,
            energy_mark=0.0,
            energy_space=0.0,
            dominant_tone="UNKNOWN",
        )
        decisions.append(decision)
    
    return decisions

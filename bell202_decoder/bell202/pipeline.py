"""Main decoding pipeline for Bell 202 decoder."""

from bell202.config import DecoderConfig
from bell202.tone_detector import detect_tones
from bell202.symbol_timing import recover_symbol_states
from bell202.nrzi import decode_nrzi
from bell202.types import DecoderResult
from bell202.wav_source import load_wav


def run_file_decoder(
    path: str, config: DecoderConfig | None = None
) -> DecoderResult:
    """Decode a WAV file using the Bell 202 decoder pipeline.
    
    Pipeline stages:
    1. Load WAV file
    2. Detect tones
    3. Recover symbol timing
    4. Decode NRZI
    5. Return result
    
    Args:
        path: Path to the WAV file to decode.
        config: DecoderConfig instance. If None, uses default configuration.
        
    Returns:
        DecoderResult with decoding results.
        
    Raises:
        FileNotFoundError: If WAV file not found.
        Exception: If any stage of the pipeline fails.
    """
    if config is None:
        config = DecoderConfig()
    
    # Stage 1: Load WAV
    sample_rate, samples = load_wav(path)
    samples_count = len(samples)
    
    # Stage 2: Tone detection
    tone_trace = detect_tones(samples, sample_rate, config)
    tone_trace_count = len(tone_trace)
    
    # Stage 3: Symbol timing recovery
    symbol_states = recover_symbol_states(tone_trace, sample_rate, config.baud_rate)
    symbol_count = len(symbol_states)
    
    # Stage 4: NRZI decoding
    bits = decode_nrzi(symbol_states)
    bit_count = len(bits)
    
    # Return result
    result = DecoderResult(
        source_path=path,
        sample_rate=sample_rate,
        samples_count=samples_count,
        tone_trace_count=tone_trace_count,
        symbol_count=symbol_count,
        bit_count=bit_count,
        bits=bits,
    )
    
    return result

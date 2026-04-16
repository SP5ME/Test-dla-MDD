"""WAV file loading utilities."""

import numpy as np
from scipy.io import wavfile


def load_wav(path: str) -> tuple[int, np.ndarray]:
    """Load WAV file and return sample rate and audio data.
    
    Converts stereo to mono by averaging channels if necessary.
    Normalizes integer audio to float32.
    
    Args:
        path: Path to the WAV file.
        
    Returns:
        Tuple of (sample_rate, audio_data) where audio_data is float32 numpy array.
        
    Raises:
        FileNotFoundError: If WAV file does not exist.
        Exception: If file is not a valid WAV.
    """
    sample_rate, data = wavfile.read(path)
    
    # Convert to float32
    if data.dtype != np.float32:
        # Normalize integer audio to [-1, 1] range
        if np.issubdtype(data.dtype, np.integer):
            info = np.iinfo(data.dtype)
            data = data.astype(np.float32) / max(abs(info.min), abs(info.max))
        else:
            data = data.astype(np.float32)
    
    # Convert stereo to mono
    if len(data.shape) == 2:
        data = np.mean(data, axis=1, dtype=np.float32)
    
    return sample_rate, data

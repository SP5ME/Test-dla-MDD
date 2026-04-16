"""NRZI decoding for Bell 202 decoder."""


def decode_nrzi(states: list[int]) -> list[int]:
    """Decode Non-Return-to-Zero Inverted (NRZI) bit stream.
    
    In NRZI encoding:
    - Transition (change) from previous symbol = 0 bit
    - No transition (same as previous) = 1 bit
    
    The first symbol is treated neutrally (no previous state to compare).
    
    Args:
        states: List of symbol states (e.g., [0, 1, 1, 0, ...]).
        
    Returns:
        List of decoded bits [0, 1, 0, 1, ...].
        
    Example:
        >>> decode_nrzi([1, 1, 0, 0, 1])  # Start at 1, then no-change, change, no-change, change
        [1, 0, 1, 1]  # First state dropped, then: no-change->1, change->0, no-change->1, change->0
    """
    if not states:
        return []
    
    bits = []
    prev_state = states[0]
    
    for i in range(1, len(states)):
        current_state = states[i]
        # No change = 1, Change = 0
        bit = 1 if current_state == prev_state else 0
        bits.append(bit)
        prev_state = current_state
    
    return bits

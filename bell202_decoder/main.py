"""Main entry point for Bell 202 decoder."""

import sys
from pathlib import Path

from bell202.config import DecoderConfig
from bell202.pipeline import run_file_decoder


def main() -> None:
    """Main entry point for the decoder.
    
    Usage:
        python main.py [path_to_wav_file]
    
    If no file is specified, looks for samples in samples/ directory.
    """
    # Determine input file
    if len(sys.argv) > 1:
        wav_path = sys.argv[1]
    else:
        # Look for a sample file
        samples_dir = Path("samples")
        if samples_dir.exists():
            sample_files = list(samples_dir.glob("*.wav"))
            if sample_files:
                wav_path = str(sample_files[0])
            else:
                print("Error: No WAV files found in samples/ directory.")
                print("Usage: python main.py [path_to_wav_file]")
                sys.exit(1)
        else:
            print("Error: samples/ directory not found.")
            print("Usage: python main.py [path_to_wav_file]")
            sys.exit(1)
    
    # Check if file exists
    wav_file = Path(wav_path)
    if not wav_file.exists():
        print(f"Error: WAV file not found: {wav_path}")
        sys.exit(1)
    
    # Run decoder
    try:
        print(f"Decoding: {wav_path}")
        config = DecoderConfig()
        result = run_file_decoder(str(wav_file), config)
        
        # Print results
        print("\n--- Decoding Results ---")
        print(f"Source:        {result.source_path}")
        print(f"Sample Rate:   {result.sample_rate} Hz")
        print(f"Total Samples: {result.samples_count}")
        print(f"Tone Decisions:{result.tone_trace_count}")
        print(f"Symbols:       {result.symbol_count}")
        print(f"Bits:          {result.bit_count}")
        if result.bits:
            bits_str = "".join(map(str, result.bits[:64]))
            if result.bit_count > 64:
                bits_str += f"... ({result.bit_count} total)"
            print(f"Bit Stream:    {bits_str}")
        print("\nDecoding complete.")
        
    except Exception as e:
        print(f"Error during decoding: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

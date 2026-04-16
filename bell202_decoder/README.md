# Bell 202 Decoder

Minimal foundation for a Bell 202 modem decoder.

## Project Status

This is a work-in-progress foundation project. The current phase includes only a basic skeleton and placeholder implementations:

- **Not yet implemented**: AX.25 protocol
- **Not yet implemented**: HDLC, CRC, frame parsing
- **Scope**: Build minimal fundament for Bell 202 tone decoder

## Planned Pipeline

1. WAV file loading
2. Tone detection and analysis
3. Symbol timing recovery
4. NRZI decoding
5. Frame parsing (future)
6. AX.25 protocol handling (future)

## Getting Started

### Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/macOS
python3 -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Decoder

```bash
python main.py [path_to_wav_file]
```

If no WAV file is specified, the script will look for a test file in `samples/`.

### Run Tests

```bash
pytest tests/
```

## Project Structure

- `bell202/` - Core decoder modules
- `samples/` - Test WAV files
- `output/` - Decoded results and debug data
- `tests/` - Test suite

## Development Notes

- Code is written in English
- Type hints are included where applicable
- Unimplemented features are marked with placeholders or `NotImplementedError`
- DSP algorithms are placeholders pending full implementation

# DZ HashTool

**Advanced cryptographic hash calculator — CLI + GUI**

![Python](https://img.shields.io/badge/python-3.8%2B-blue?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey?style=for-the-badge)

Compute and verify hashes for files and text. **Zero dependencies** — Python standard library only.

## Features

- **10 algorithms**: MD5, SHA1, SHA224, SHA256, SHA384, SHA512, SHA3-256, SHA3-512, BLAKE2b, BLAKE2s
- **CLI + GUI** — Terminal for scripting, Tkinter for humans
- **HMAC support** — authenticated hashing with a key
- **Benchmark mode** — compare algorithm speeds
- **JSON output** — for scripting integration
- **Large files** — streams in 64 KB chunks (memory-safe)

## Installation

```bash
git clone https://github.com/dzopensource-lab/dz-hashtool.git
cd dz-hashtool
```

No `pip install` required.

## CLI Usage

```bash
# SHA256 of a file (default)
python hashtool.py setup.exe

# MD5
python hashtool.py setup.exe -a md5

# Hash text
python hashtool.py -t "hello world"

# Verify a download
python hashtool.py ubuntu.iso -c "a1b2c3..."

# Benchmark
python hashtool.py --benchmark
```

## GUI Usage

```bash
python hashtool_gui.py
```

Dark-themed window with file picker, algorithm selector, one-click copy, and compare.

## Author

**Oussama Boudinar**

- Email: lionweb01@gmail.com
- GitHub: [@dzopensource-lab](https://github.com/dzopensource-lab)
- Repository: [dz-hashtool](https://github.com/dzopensource-lab/dz-hashtool)

## License

MIT (c) 2026 Oussama Boudinar
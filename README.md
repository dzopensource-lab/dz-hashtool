# DZ HashTool

**Advanced cryptographic hash calculator — CLI + GUI**

![Python](https://img.shields.io/badge/python-3.8%2B-blue?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)
![Version](https://img.shields.io/badge/version-1.1.0-d4af37?style=for-the-badge)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey?style=for-the-badge)

Compute and verify hashes for files, folders, and text. **Zero dependencies** — Python standard library only.

## Features

### CLI
- **10 algorithms**: MD5, SHA1, SHA224, SHA256, SHA384, SHA512, SHA3-256, SHA3-512, BLAKE2b, BLAKE2s
- **HMAC support** — authenticated hashing with a key
- **Benchmark mode** — compare algorithm speeds
- **JSON / CSV / quiet** output
- **Large files** — streams in 64 KB chunks (memory-safe)

### GUI
- **File / Folder / Text** modes
- **Recursive folder scanning** with results table
- **Progress bar** during computation
- **Copy / Copy All** to clipboard
- **Compare** against expected hash (MATCH / MISMATCH)
- **Save** results as `.sha256`, `.json`, `.csv`, or `.txt`
- Dark themed (matches DZ Vault style)

## Version History

- **v1.1.0** — Folder mode, Treeview, Save, Copy All, Progress bar
- **v1.0.0** — Initial release (CLI + basic GUI)

## Installation

```bash
git clone https://github.com/dzopensource-lab/dz-hashtool.git
cd dz-hashtool
```

No `pip install` required.

## CLI Usage

```bash
python hashtool.py setup.exe                    # SHA256 (default)
python hashtool.py setup.exe -a md5             # MD5
python hashtool.py -t "hello world"             # hash text
python hashtool.py ubuntu.iso -c "a1b2c3..."    # verify download
python hashtool.py --benchmark                  # speed test
```

## GUI Usage

```bash
python hashtool_gui.py
```

Switch between **File / Folder / Text** modes, pick an algorithm, and click **Compute**.

## Author

**Oussama Boudinar**

- Email: lionweb01@gmail.com
- GitHub: [@dzopensource-lab](https://github.com/dzopensource-lab)
- Repository: [dz-hashtool](https://github.com/dzopensource-lab/dz-hashtool)

## License

MIT (c) 2026 Oussama Boudinar
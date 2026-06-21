# SecureKit — Security & Cryptography Toolkit

A desktop **security utilities suite** built with Python and Tkinter, developed as
a final-year **Open Source Software Development (OSSD)** project.

SecureKit bundles five everyday security tools behind a single tabbed interface,
with a shared activity log that records every operation so a session is fully
auditable.

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![GUI](https://img.shields.io/badge/GUI-Tkinter-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## Features

| Tab | Tool | What it does |
|-----|------|--------------|
| **Hash Engine** | One-way hashing | Computes MD5, SHA-1, SHA-256 and SHA-512 digests of any text. Copy/clear helpers. |
| **Password Gen** | Secure generator | Builds high-entropy passwords from a CSPRNG (`secrets`), with selectable character classes and a live entropy estimate. |
| **Encoder** | Data encoder/decoder | Converts text between Base64, Base32, Hex and URL percent-encoding. Encode, decode, swap. |
| **Ciphers** | Classical ciphers | Encrypts/decrypts with the Caesar shift and Vigenère keyword ciphers (educational). |
| **Strength** | Password analyzer | Live scoring of password strength with entropy estimate and concrete improvement tips. |

All operations are logged to the **Activity Log** panel at the bottom of the window.

## Screenshots

> Run the app and explore the tabs — each tool is self-contained.

## Requirements

- Python **3.9+**
- Tkinter (ships with the standard CPython installer on Windows/macOS; on Debian/Ubuntu
  install with `sudo apt install python3-tk`)

No third-party packages are required — the project uses the Python standard library only.

## Running

```bash
python main.py
```

## Project structure

```
.
├── main.py                     # Application shell: window, tabs, activity log
├── modules/
│   ├── __init__.py             # Exposes the tool frames
│   ├── hash_generator.py       # Hash Engine tab
│   ├── password_generator.py   # Password Gen tab
│   ├── encoder_decoder.py      # Encoder tab
│   ├── cipher_tools.py         # Ciphers tab
│   └── password_strength.py    # Strength tab
├── tests/
│   └── test_core.py            # Unit tests for the pure-logic helpers
├── requirements.txt
├── LICENSE
└── README.md
```

## Architecture

Each tool is a `ttk.Frame` subclass that takes its parent widget and a
`log_callback`. `main.py` owns the window, builds the notebook, wires each tab to a
single shared logging function, and renders the activity log. This keeps the tools
decoupled — a new tool is added by writing one frame class and registering it in the
`tabs` list in `main.py`.

## Testing

The encoding and cipher helpers are pure functions and are unit-tested without a
display:

```bash
python -m unittest discover -s tests -v
```

## Educational note

The classical ciphers (Caesar, Vigenère) are included for **learning purposes only**
and are *not* secure. For real protection use the hashing and CSPRNG tools, and
modern authenticated encryption libraries.

## License

Released under the [MIT License](LICENSE).

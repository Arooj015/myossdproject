"""SecureKit modules package.

Each module exposes a ttk.Frame subclass that plugs into the main
notebook UI. Every frame takes a parent widget and a `log_callback`
function so user actions can be recorded in the shared activity log.
"""

from .hash_generator import HashGeneratorFrame
from .password_generator import PasswordGeneratorFrame
from .encoder_decoder import EncoderDecoderFrame
from .cipher_tools import CipherToolsFrame
from .password_strength import PasswordStrengthFrame

__all__ = [
    "HashGeneratorFrame",
    "PasswordGeneratorFrame",
    "EncoderDecoderFrame",
    "CipherToolsFrame",
    "PasswordStrengthFrame",
]

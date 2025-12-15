import platform
from pathlib import Path
import shutil

BASE_DIR = Path(__file__).parent

SEMGREP_RULES = BASE_DIR / "rules" / "semgrep"

def get_semgrep_bin():
    system = platform.system().lower()

    # Linux / WSL / macOS → use system semgrep
    if system in ["linux", "darwin"]:
        semgrep = shutil.which("semgrep")
        if not semgrep:
            raise RuntimeError("Semgrep not found. Install with: pip install semgrep")
        return semgrep

    # Windows (client laptops)
    if system == "windows":
        return BASE_DIR / "tools" / "windows" / "semgrep" / "semgrep.exe"

    raise RuntimeError(f"Unsupported OS: {system}")

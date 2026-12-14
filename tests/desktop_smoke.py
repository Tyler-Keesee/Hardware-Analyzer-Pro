"""Smoke-test the real Qt desktop startup on a fresh checkout."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

import run
from PyQt6.QtWidgets import QApplication, QMessageBox
from PyQt6.QtCore import QTimer

def unexpected_dialog(*args, **kwargs):
    raise RuntimeError("Unexpected startup dialog: " + str(args[1:]))

def main():
    run.setup_directories()
    run.setup_logging()
    run.copy_default_theme()
    QMessageBox.critical = unexpected_dialog
    app = QApplication([])
    from src.main import HardwareAnalyzerApp
    window = HardwareAnalyzerApp()
    assert window.windowTitle() == "Hardware Analyzer Pro"
    window.show()
    app.processEvents()
    assert window.isVisible(), "Window did not launch"
    QTimer.singleShot(500, app.quit)
    result = app.exec()
    window.close()
    return result

if __name__ == "__main__":
    sys.exit(main())

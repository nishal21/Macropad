"""
Optional boot config. Runs once when the XIAO powers up, before code.py.

Renames the USB drive so it's obvious which board this is, and keeps the
drive writable from the host (default behaviour, stated here on purpose).
If you ever want the board to stop showing up as a USB drive for a cleaner
deploy, that's the line you'd change. Leaving it open while developing.
"""

import storage

storage.remount("/", readonly=False)
try:
    storage.getmount("/").label = "MACROPAD"
except Exception:
    pass

"""Write the Wisp Open golf card to /output/entry.png."""
import os

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "card.png"), "rb") as fh:
    data = fh.read()
if not data.startswith(b"\x89PNG\r\n\x1a\n"):
    raise SystemExit("card.png is not a PNG")
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as fh:
    fh.write(data)

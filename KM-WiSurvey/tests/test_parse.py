"""Unit tests for the KM-WiSurvey parser and signal conversion (run: python -m pytest tests)."""
import re, pathlib
SAMPLE = pathlib.Path(__file__).resolve().parents[1] / "samples" / "Survey" / "L1-J10.txt"

def pct_to_dbm(p):            # Microsoft WLAN_SIGNAL_QUALITY: 0 % = -100 dBm, 100 % = -50 dBm, linear
    return p / 2 - 100

def test_conversion_endpoints():
    assert pct_to_dbm(0) == -100 and pct_to_dbm(100) == -50 and pct_to_dbm(73) == -63.5

def test_sample_has_header_and_networks():
    t = SAMPLE.read_text(encoding="utf-8")
    assert t.startswith("POINT L1-J10")
    assert "TIME" in t.splitlines()[1]
    n = int(re.search(r"There are (\d+) networks", t).group(1))
    assert n == len(re.findall(r"\nSSID \d+ :", t))

def test_every_bssid_has_signal_channel_band():
    t = SAMPLE.read_text(encoding="utf-8")
    blocks = re.split(r"\n\s+BSSID \d+\s+:", t)[1:]
    assert blocks and all(all(k in b for k in ("Signal", "Channel", "Band")) for b in blocks)

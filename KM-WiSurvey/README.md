# KM-WiSurvey

A lightweight, install-free Wi-Fi site-survey tool chain for Windows, written by
Shehan Welagedara for the CT6052ES Wireless Networks coursework (ESOFT / London
Metropolitan University, December 2026). It was built when the planned commercial
analyzer could not run on a managed corporate laptop.

It turns the output of the built-in Windows command

    netsh wlan show networks mode=bssid

into an observation table, an AP inventory, channel charts, measured heatmaps and
predictive heatmaps.

## Pipeline

| Step | File | What it does |
|---|---|---|
| 1 Capture | `capture/wifi_capture.bat` | Prompts for a grid-point name (e.g. `L1-J10`) and saves one netsh scan per point to `Survey/<point>.txt` with a timestamp |
| 2 Record | your checklist `.xlsx` | Columns: Floor Level, Covered Area, Point, Status |
| 3 Parse | `engine/parse.py <folder>` | Builds `observations_raw.csv` – one row per BSSID per point: SSID, BSSID, security, band, channel, radio type, signal %, RSSI dBm |
| 4 Check | `engine/accuracy.py` | Saturation count and same-radio repeatability |
| 5 Analyse | `engine/heatmap.py` | Measured heatmaps by inverse-distance weighting (IDW, power 2), drawn only within 2.5 grid cells of a measured point, plus leave-one-out error |
| | `engine/predict.py` | Predictive heatmaps for proposed APs with the ITU-R P.1238 indoor log-distance model (5.2 GHz, N = 31, EIRP 18 dBm) |
| | `engine/charts.py` | Strongest-signal-per-point and channel-usage charts |
| 6 View | `app/KM-WiSurvey.html` | Offline single-file viewer: load the .txt files, see tables, channels and heatmaps |

## Signal conversion

Windows reports signal as a percentage. Microsoft documents that 0 % corresponds to
−100 dBm, 100 % to −50 dBm, and values in between are linear, so

    RSSI (dBm) = signal % / 2 − 100      (0.5 dB steps, ceiling −50 dBm)

## Accuracy on the Kandy Myst survey (19 Dec 2026, 42 points, 2,006 readings)

* Saturated readings (100 %): 0
* Same-radio repeatability (guest and IPTV BSSIDs of one radio, same scan): 541 pairs,
  median 0 dB, mean 1.35 dB, 93 % within 3 dB
* Heatmap leave-one-out error: 1.6 dB (L15), 3.3 dB (L5), 8.4 dB (L1), 8.9 dB (L6)

Limits: the laptop adapter is not calibrated; netsh does not report channel width,
WPS or hidden-SSID names; each point is a single scan; IDW ignores walls.

## Run

    pip install -r requirements.txt
    python engine/parse.py path/to/survey_folder
    python engine/accuracy.py observations_raw.csv
    python engine/charts.py
    python engine/heatmap.py      # needs floor plans in plans/drawings/
    python engine/predict.py

## Data and privacy

`data/observations_anon.csv` is the full survey with every BSSID hashed (last octet
kept so radios can still be paired) and every non-hotel SSID replaced by `OTHER-nnn`.
Building drawings and heatmaps drawn on them are **not** published, because they show
the hotel's network outlet and camera positions. Only passive scanning was used: no
network was joined or tested.

## Documentation

* [docs/IMPLEMENTATION.md](docs/IMPLEMENTATION.md) – requirements, design, build, test and limitations
* `tests/` – unit tests (`python -m pytest tests`)
* `samples/` – two masked capture files and a sample checklist to try the pipeline

## Try it in GitHub Codespaces (no install)

    pip install -r requirements.txt pytest
    python -m pytest tests -v
    python engine/parse.py samples
    python engine/accuracy.py data/observations_anon.csv

## Development note

Specified, field-tested and operated by Shehan Welagedara; code written with AI coding
assistance (Anthropic Claude) under the author's direction, then reviewed and run by the author.

## Licence

MIT – see LICENSE.

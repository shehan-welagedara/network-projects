# KM-WiSurvey – system implementation record

This document records how KM-WiSurvey was specified, built, tested and used for the
Kandy Myst by Cinnamon WLAN audit (CT6052ES, December 2026). It exists so that an
assessor can see exactly what the tool does, what it does not do, and how far its
output can be trusted.

## 1. Why the tool exists

| Constraint | Consequence |
|---|---|
| The planned analyzer (Acrylic Wi-Fi Analyzer + Heatmaps) installed but showed a blank window; it needs the Microsoft Edge WebView2 runtime, which was not present and could not be added on the Group-IT-managed laptop | A commercial analyzer could not be used without breaking the endpoint policy that the audit itself assesses |
| Installing unapproved software or using a personal device for a hotel survey is not allowed by group IT policy | The survey had to use software already on the managed laptop |
| The coursework needs SSID, BSSID, RSSI, band, channel, security and WLAN standard per AP at 8+ locations, plus a floor plan; heatmaps are an optional extra | The built-in Windows WLAN scan provides all seven fields; floor-plan mapping and heatmaps had to be added |

## 2. Requirements

| ID | Requirement | Met by |
|---|---|---|
| R1 | Record every visible BSSID with SSID, signal, band, channel, security, cipher, radio type | `netsh wlan show networks mode=bssid` |
| R2 | One time-stamped record per survey location, named by floor grid cell | `capture/wifi_capture.bat` |
| R3 | No connection to any network, no traffic capture, no change to any device (passive only) | netsh reads the OS scan list only |
| R4 | Convert signal % to dBm with a documented, reproducible formula | `engine/parse.py` |
| R5 | Location-based observation table and unique AP inventory counted by BSSID | `engine/parse.py`, `data/` |
| R6 | Measured heatmaps labelled as measured, predictive heatmaps labelled as simulated | `engine/heatmap.py`, `engine/predict.py` |
| R7 | Quantify accuracy and limitations | `engine/accuracy.py`, leave-one-out in `heatmap.py` |
| R8 | Publish code and anonymised data so results can be reproduced | this repository |

## 3. Design

1. **Capture layer** – a 15-line batch file wraps the Microsoft-signed `netsh` command,
   prompts for the point name, prepends `POINT` and `TIME` lines and writes the
   unmodified netsh output to `Survey\<POINT>.txt`. Nothing else is executed.
2. **Parsing layer** – Python regular expressions split each file into SSID and BSSID
   blocks and output one row per BSSID per point. Signal % is converted with
   RSSI = % / 2 − 100 (Microsoft WLAN_SIGNAL_QUALITY: 0 % = −100 dBm, 100 % = −50 dBm).
3. **Analysis layer** – grid-cell names map to pixel positions on the as-built drawings;
   inverse-distance weighting (power 2) interpolates the strongest RSSI of a chosen SSID;
   colour is only drawn within 2.5 grid cells of a measured point. The predictive mode
   applies the ITU-R P.1238 indoor log-distance model (5.2 GHz office, N = 31) to proposed
   AP positions.
4. **Presentation layer** – `app/KM-WiSurvey.html`, an offline single-file viewer
   (no network calls) for tables, channel charts and heatmaps.

## 4. Build and test

| Step | Evidence |
|---|---|
| Unit tests for the % → dBm formula and the log-file structure | `tests/test_parse.py` |
| Field trial of the capture script (first output saved to OneDrive Desktop; fixed to save next to the script and print the file size) | Change recorded in the capture script header |
| Full run on 42 survey points (19 Dec 2026, 14:42–16:23) | 42 files, 2,006 BSSID observations |
| Accuracy checks | 0 saturated readings; 541 same-radio pairs: median 0 dB, mean 1.35 dB, 93 % within 3 dB; IDW leave-one-out 1.6–8.9 dB |

## 5. Known limitations

- The laptop adapter (Intel Wi-Fi 6E AX211) is not a calibrated instrument.
- netsh does not report channel width, WPS state or hidden-SSID names; these are recorded as "Not available".
- Each point is one scan; Windows may show a cached result for a few seconds.
- IDW ignores walls, so heatmaps are indicative only near measured points.

## 6. Development note

KM-WiSurvey was specified, field-tested and operated by Shehan Welagedara. The code was
written with AI coding assistance (Anthropic Claude) under the author's direction and
reviewed and run by the author; this is declared in the coursework submission.

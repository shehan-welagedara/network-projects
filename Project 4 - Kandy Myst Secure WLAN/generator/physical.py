import math
from vsdx_lib import *
import vsdx_lib as L
from design import *
PW, PH = L.PW, L.PH
text(PW/2, 0.45, 22.5, 0.45, [('Kandy Myst by Cinnamon  -  Physical Network Topology (Cisco Packet Tracer 9.0.1 build of the Part B design)', 17, True)], color='#1F3864')
text(PW/2, 0.85, 22.5, 0.3, [('Hotel-owned secure WLAN: dual ISP edge, L3 core, WLC, server farm and four representative floors. Every cable shows both port numbers; addressing is the proposed design scheme, not production addressing.', 9, False)], color='#595959')
# ---- device table ----
rows = [('Role', 'Hostname(s)', 'Packet Tracer model', 'Qty'),
 ('Simulated ISPs', 'ISP-DIALOG, ISP-SLT', '2911', '2'), ('Internet switch / hosts', 'ISP-SW1, INTERNET-SRV, EXT-PC', '2960-24TT, Server-PT, PC-PT', '3'),
 ('Edge router (SD-WAN stand-in)', 'KM-EDGE-R1', 'ISR4331', '1'), ('Core L3 switch', 'KM-CORE-SW1', '3650-24PS + AC power', '1'),
 ('Wireless LAN controller', 'KM-WLC1', 'WLC-3504', '1'), ('Server-farm switch', 'KM-SF-SW1', '2960-24TT', '1'),
 ('Servers', 'AAA-SRV, OPERA-PMS, KEYCARD-SRV, IPTV-HEADEND, CCTV-NVR', 'Server-PT', '5'), ('IT workstation', 'IT-ADMIN-PC', 'PC-PT', '1'),
 ('Floor access switches', 'KM-L01/L05/L08/L15-ACS1', '2960-24TT', '4'), ('Lightweight APs', 'L01-AP01, L05-AP01, L08-AP01, L15-AP01', 'LAP 3702i + power adapter', '4'),
 ('Wired end devices', 'FO-PC, GRAINS-POS, R801-STB, KOSMOS-POS', 'PC-PT', '4'), ('Wireless clients', 'STAFF/GUEST-LAPTOP, POS-HANDHELD, GUEST-PHONE, DEVICE/GUEST-TABLET', 'Laptop-PT+WPC300N, Smartphone-PT, TabletPC-PT', '6')]
cw = [1.9, 3.3, 2.3, 0.45]; x0, y0, rh = 0.4, 1.25, 0.3
for r, row in enumerate(rows):
    x = x0
    for k, (w, t) in enumerate(zip(cw, row)):
        hdr = r == 0
        text(x + w/2, y0 + r*rh + rh/2, w, rh, [(t, 7 if not hdr else 7.5, hdr)], color='#FFFFFF' if hdr else '#1F1F1F', fill='#1F3864' if hdr else ('#FFFFFF' if r % 2 else '#F2F5FA'), line='#B4BED0', top=True)
        x += w
# ---- zones ----
zone(9.0, 1.2, 6.6, 4.25, 'INTERNET (simulated)  |  WAN 203.0.113.0/30, 198.51.100.0/30  |  internet LAN 192.0.2.0/24', '#F4F4F4', '#9A9A9A')
zone(0.4, 5.9, 22.6, 4.45, 'SERVER ROOM (Level 2)  |  edge, core, WLC and server farm', '#EEF3FB', '#3B6FB6')
zone(15.4, 6.35, 7.4, 3.8, 'SERVER FARM  |  AAA-SRV = RADIUS, NTP, Syslog  ·  VLAN 100 / 30 / 40', '#E3EEFA', '#5B8BD0')
FL = [('LEVEL 1  |  lobby, Terra Lounge, back office', 0.4), ('LEVEL 5  |  The Grains, Grains Banquet', 6.2), ('LEVEL 8  |  guest floor (room 801)', 11.9), ('LEVEL 15  |  Kosmos Sky Bar and Restaurant', 17.6)]
for t, x in FL: zone(x, 10.8, 5.4, 5.15, t, '#F1F8F2', '#2E7D32')
D = {}
def dev(k, f, x, y, w, sub): D[k] = icon(k, f, x, y, w, k, sub)
dev('EXT-PC', 'iWorkstation@2x.png', 9.9, 2.1, 0.62, 'PC-PT · 192.0.2.50')
dev('ISP-SW1', 'iSwitch@2x.png', 12.3, 2.25, 0.75, '2960-24TT')
dev('INTERNET-SRV', 'iServer@2x.png', 14.7, 2.0, 0.48, 'Server-PT · 192.0.2.10 · DNS, HTTP/S')
dev('ISP-DIALOG', 'iRouter@2x.png', 10.4, 4.15, 0.7, '2911 · ISP 1 (corporate)')
dev('ISP-SLT', 'iRouter@2x.png', 14.2, 4.15, 0.7, '2911 · ISP 2 (backup)')
dev('KM-EDGE-R1', 'iRouter@2x.png', 12.3, 6.75, 0.8, 'ISR4331 · NAT, floating backup route, anti-spoof ACL')
dev('KM-CORE-SW1', 'iSwitch3560@2x.png', 12.3, 8.85, 0.9, '3650-24PS · L3 core')
dev('KM-WLC1', 'iWLC@2x.png', 7.6, 7.3, 0.85, 'WLC-3504 · mgmt 10.20.10.5 · 5 WLANs')
srv = [('AAA-SRV', '10.20.100.20'), ('OPERA-PMS', '10.20.100.21'), ('KEYCARD-SRV', '10.20.100.22'), ('IPTV-HEADEND', '10.20.30.10'), ('CCTV-NVR', '10.20.40.10')]
for i, (k, s) in enumerate(srv): dev(k, 'iServer@2x.png', 16.15 + i*1.3, 8.95, 0.4, s)
dev('IT-ADMIN-PC', 'iWorkstation@2x.png', 22.2, 9.0, 0.5, '10.20.100.30')
dev('KM-SF-SW1', 'iSwitch@2x.png', 19.1, 7.0, 0.75, '2960-24TT · Vlan10 10.20.10.15')
WIRED = {'FO-PC': 'VLAN 100 · DHCP', 'GRAINS-POS': 'VLAN 130 · DHCP', 'R801-STB': 'IPTV set-top · VLAN 30', 'KOSMOS-POS': 'VLAN 130 · DHCP'}
CL = {'STAFF-LAPTOP': ('iLaptop@2x.png', 'KM-Staff · VLAN 120', '#1F5FA8'), 'GUEST-LAPTOP': ('iLaptop@2x.png', 'Cinnamon · VLAN 200', '#2E7D32'),
      'POS-HANDHELD': ('iLaptop@2x.png', 'KM-POS · VLAN 130', '#7B3FA0'), 'GUEST-PHONE': ('iPda@2x.png', 'Cinnamon · VLAN 200', '#2E7D32'),
      'DEVICE-TABLET': ('iTabletPC@2x.png', 'KM-Devices · VLAN 140', '#B26B00'), 'GUEST-TABLET': ('iTabletPC@2x.png', 'Cinnamon · VLAN 200', '#2E7D32')}
fx = {1: 3.1, 2: 8.9, 3: 14.6, 4: 20.3}
for sw, n, ip, ap, wired, wv in FLOORS:
    cx = fx[n]
    dev(sw, 'iSwitch@2x.png', cx, 11.75, 0.75, f'2960-24TT · Vlan10 {ip}')
    dev(ap, 'iLightWeightAccessPoint@2x.png', cx - 1.35, 13.35, 0.62, 'LAP 3702i · DHCP VLAN 10')
    dev(wired, 'iWorkstation@2x.png', cx + 1.5, 13.3, 0.55, 'PC-PT · ' + WIRED[wired])
clients = [c for c in WIRELESS]
pos = {}
for cl, ap, ssid, cred in WIRELESS:
    n = [f for f in FLOORS if f[3] == ap][0][1]; cx = fx[n]
    k = sum(1 for c in pos.values() if c[2] == ap)
    x = cx - 2.15 + k*1.5; pos[cl] = (x, 15.05, ap)
    f, sub, col = CL[cl]; dev(cl, f, x, 15.05, 0.55 if 'Laptop' in f or 'iLaptop' in f else 0.4, sub)
def c(k): return D[k][0], D[k][1]
def cable(a, pa, b, pb, label=None, ta=0.2, tb=0.8, lpos=0.5, ldx=0, ldy=-0.14, color='#2B2B2B', w=1.25, dash=False, bdx=0):
    link(c(a), c(b), label=label, pa=pa, pb=pb, ta=ta, tb=tb, lpos=lpos, ldx=ldx, ldy=ldy, color=color, weight=w, dash=dash, bdx=bdx)
cable('EXT-PC', 'Fa0', 'ISP-SW1', 'Fa0/4', ta=0.3, tb=0.62)
cable('INTERNET-SRV', 'Fa0', 'ISP-SW1', 'Fa0/3', ta=0.3, tb=0.62)
cable('ISP-DIALOG', 'G0/1', 'ISP-SW1', 'Fa0/1', ta=0.42, tb=0.66)
cable('ISP-SLT', 'G0/1', 'ISP-SW1', 'Fa0/2', ta=0.42, tb=0.66)
cable('ISP-DIALOG', 'G0/0', 'KM-EDGE-R1', 'G0/0/0', label='WAN1 203.0.113.0/30', ta=0.36, tb=0.75, lpos=0.45, ldx=-0.95, ldy=0, color='#1F3864', w=2.2)
cable('ISP-SLT', 'G0/0', 'KM-EDGE-R1', 'G0/0/1', label='WAN2 198.51.100.0/30 (backup)', ta=0.36, tb=0.75, lpos=0.45, ldx=1.3, ldy=0, color='#1F3864', w=2.2)
cable('KM-EDGE-R1', 'G0/0/2', 'KM-CORE-SW1', 'Gi1/0/24', label='routed 10.255.255.0/30', ta=0.4, tb=0.66, ldx=1.05, ldy=0, bdx=-0.45)
cable('KM-CORE-SW1', 'Gi1/0/10', 'KM-WLC1', 'Gig1', label='trunk 10,30,120-140,200 (native 10)', ta=0.25, tb=0.75, ldy=-0.2)
cable('KM-CORE-SW1', 'Gi1/0/11', 'KM-SF-SW1', 'Gi0/1', label='trunk 10,30,40,100', ta=0.2, tb=0.8, lpos=0.55, ldy=-0.2)
for i, (k, s_) in enumerate(srv + [('IT-ADMIN-PC', '')]): cable(k, f'Fa0 > Fa0/{i+1}', 'KM-SF-SW1', None, ta=0.42 if i < 5 else 0.62)
# LACP bundles: two parallel cables + Po badge
for sw, n, ip, ap, wired, wv in FLOORS:
    (x1, y1), (x2, y2) = c('KM-CORE-SW1'), c(sw)
    L_ = math.hypot(x2-x1, y2-y1); ox, oy = -(y2-y1)/L_*0.05, (x2-x1)/L_*0.05
    link((x1+ox, y1+oy), (x2+ox, y2+oy), weight=1.3); link((x1-ox, y1-oy), (x2-ox, y2-oy), weight=1.3)
    for t, p in ((0.38, f'Gi1/0/{2*n-1}-{2*n}'), (0.84, 'Gi0/1-2')):
        text(x1+(x2-x1)*t, y1+(y2-y1)*t, len(p)*0.062+0.12, 0.2, [(p, 7, True)], color='#B03A2E', fill='#FFF4E5', line='#E0A060', top=True)
    text(x1+(x2-x1)*0.6, y1+(y2-y1)*0.6, 1.05, 0.24, [(f'Po{n} (LACP)', 7.5, True)], color='#FFFFFF', fill='#1F5FA8', line='#1F5FA8', rounding=0.1, top=True)
    cable(sw, 'Fa0/1', ap, 'Gig0', label='VLAN 10', ta=0.5, tb=0.78, lpos=0.62, ldx=-0.5, ldy=0)
    cable(sw, 'Fa0/2', wired, 'Fa0', label=f'VLAN {wv}', ta=0.5, tb=0.78, lpos=0.62, ldx=0.5, ldy=0)
for cl, (x, y, ap) in pos.items():
    col = CL[cl][2]; ssid = [w[2] for w in WIRELESS if w[0] == cl][0]
    link(c(ap), (x, y - 0.35), color=col, dash=True, weight=1.4)
# ---- VLAN table + legend ----
vt = [('VLAN', 'Name', 'Subnet', 'Gateway')] + [(str(v[0]), v[1], (v[2] + ('/22' if v[3] == '255.255.252.0' else '/24')) if v[2] else '-', v[4] or '-') for v in VLANS]
cw2 = [0.55, 0.95, 1.35, 1.05]; x0, y0 = 16.0, 1.25
for r, row in enumerate(vt):
    x = x0
    for w, t in zip(cw2, row):
        hdr = r == 0
        text(x + w/2, y0 + r*0.27 + 0.135, w, 0.27, [(t, 7, hdr)], color='#FFFFFF' if hdr else '#1F1F1F', fill='#1F3864' if hdr else ('#FFFFFF' if r % 2 else '#F2F5FA'), line='#B4BED0', top=True)
        x += w
text(16.0 + sum(cw2)/2, y0 + len(vt)*0.27 + 0.2, sum(cw2), 0.3, [('Transit 10.255.255.0/30 · WLAN: KM-Staff 120, KM-POS 130, KM-IPTV 30, KM-Devices 140, Cinnamon 200', 6.5, False)], color='#404040', top=True)
lx, ly = 20.35, 1.25
text(lx + 1.3, ly + 1.95, 2.6, 3.9, [('', 7, False)], fill='#FFFFFF', line='#9A9A9A', rounding=0.06)
LG = [('LEGEND', True), ('━━  copper Ethernet (straight-through)', False), ('━━  WAN link (dark blue, heavy)', False), ('══  LACP EtherChannel (2 links = 1 Po)', False),
      ('- - -  wireless association (SSID colour)', False), ('[Gi0/1]  port badge at each cable end', False), ('SSID colours', True), ('KM-Staff blue · KM-POS purple', False),
      ('KM-Devices amber · Cinnamon green', False), ('Packet Tracer stand-ins', True), ('3650 = C9500 core pair', False), ('WLC-3504 = C9800-L HA pair', False),
      ('3702i = C9105AXW / C9120AXI', False), ('WPA2-Ent = WPA3-Ent (EAP-TLS)', False), ('WPA2-PSK = portal + OWE / iPSK', False), ('Static backup route = SD-WAN', False)]
for i, (t, b_) in enumerate(LG): text(lx + 1.3, ly + 0.22 + i*0.245, 2.4, 0.24, [(t, 8.5 if b_ else 7.5, b_)], align=0, top=True)
text(PW/2, 16.25, 22.5, 0.25, [('Icons: Cisco Packet Tracer 9.0.1 artwork. Source: Author Developed 2026 - CT6052ES Wireless Networks, Shehan Welagedara (EE285759).', 7.5, False)], color='#7F7F7F')
save('KM_Physical_Topology.vsdx')

"""Single source of truth for the Kandy Myst Packet Tracer build: addressing, devices, cabling, configs."""
SECRET = dict(enable='KMyst@En2026', admin='KMyst@Adm2026', radius='KMyst-Radius-2026')
VLANS = [  # id, name, subnet, mask, gw, wlc_ip, dhcp_excl_end, purpose
 (10, 'MGMT', '10.20.10.0', '255.255.255.0', '10.20.10.1', '10.20.10.5', '10.20.10.49', 'Switch, AP and WLC management (CAPWAP)'),
 (30, 'IPTV', '10.20.30.0', '255.255.255.0', '10.20.30.1', '10.20.30.5', '10.20.30.49', 'Room televisions and IPTV head-end'),
 (40, 'CCTV', '10.20.40.0', '255.255.255.0', '10.20.40.1', None, '10.20.40.49', 'CCTV NVR and cameras'),
 (100, 'ADMIN', '10.20.100.0', '255.255.255.0', '10.20.100.1', None, '10.20.100.99', 'Back-office PCs and servers (wired only)'),
 (120, 'STAFF', '10.20.120.0', '255.255.255.0', '10.20.120.1', '10.20.120.5', '10.20.120.49', 'KM-Staff WLAN (802.1X)'),
 (130, 'POS', '10.20.130.0', '255.255.255.0', '10.20.130.1', '10.20.130.5', '10.20.130.49', 'KM-POS WLAN and wired POS'),
 (140, 'DEVICES', '10.20.140.0', '255.255.255.0', '10.20.140.1', '10.20.140.5', '10.20.140.49', 'KM-Devices WLAN (IoT, vendor devices)'),
 (200, 'GUEST', '172.20.0.0', '255.255.252.0', '172.20.0.1', '172.20.0.5', '172.20.0.49', 'Cinnamon guest WLAN, internet only'),
 (999, 'PARKING', None, None, None, None, None, 'Unused ports and trunk native VLAN (no hosts)'),
]
WLANS = [  # id, ssid, vlan, iface, security
 (1, 'KM-Staff', 120, 'staff', 'WPA2-Enterprise (802.1X, RADIUS 10.20.100.20)'),
 (2, 'KM-POS', 130, 'pos', 'WPA2-Enterprise (802.1X, RADIUS 10.20.100.20)'),
 (3, 'KM-IPTV', 30, 'iptv', 'WPA2-Personal, key KMyst-TV-2026'),
 (4, 'KM-Devices', 140, 'devices', 'WPA2-Personal, key KMyst-IoT-2026'),
 (5, 'Cinnamon', 200, 'guest', 'WPA2-Personal, key Cinnamon@Guest26'),
]
# hostname, PT model, role, zone, mgmt/IP note
DEVICES = [
 ('ISP-DIALOG', '2911', 'Simulated ISP 1 (corporate line)', 'Internet', 'G0/0 203.0.113.1/30 · G0/1 192.0.2.1/24'),
 ('ISP-SLT', '2911', 'Simulated ISP 2 (backup line)', 'Internet', 'G0/0 198.51.100.1/30 · G0/1 192.0.2.2/24'),
 ('ISP-SW1', '2960-24TT', 'Internet exchange switch', 'Internet', 'no IP'),
 ('INTERNET-SRV', 'Server-PT', 'Public web, DNS, payment and vendor cloud stand-in', 'Internet', '192.0.2.10/24 · GW .1'),
 ('EXT-PC', 'PC-PT', 'Outside user / attacker test host', 'Internet', '192.0.2.50/24 · GW .1'),
 ('KM-EDGE-R1', 'ISR4331', 'Edge router: dual ISP with floating backup route, NAT, anti-spoof ACL (SD-WAN stand-in)', 'Server room L2', 'G0/0/0 203.0.113.2 · G0/0/1 198.51.100.2 · G0/0/2 10.255.255.1/30'),
 ('KM-CORE-SW1', '3650-24PS', 'Core L3 switch (stand-in for 2 × C9500 SVL): SVIs, DHCP, inter-VLAN ACLs, STP root', 'Server room L2', 'Gi1/0/24 10.255.255.2/30 · SVIs x.x.x.1'),
 ('KM-WLC1', 'WLC-3504', 'Wireless LAN controller (stand-in for C9800-L HA pair)', 'Server room L2', 'mgmt 10.20.10.5'),
 ('KM-SF-SW1', '2960-24TT', 'Server-farm access switch', 'Server room L2', 'Vlan10 10.20.10.15'),
 ('AAA-SRV', 'Server-PT', 'RADIUS (AAA), NTP and Syslog', 'Server room L2', '10.20.100.20/24'),
 ('OPERA-PMS', 'Server-PT', 'Opera PMS / interfaces', 'Server room L2', '10.20.100.21/24'),
 ('KEYCARD-SRV', 'Server-PT', 'Door-lock key card server', 'Server room L2', '10.20.100.22/24'),
 ('IPTV-HEADEND', 'Server-PT', 'IPTV head-end', 'Server room L2', '10.20.30.10/24'),
 ('CCTV-NVR', 'Server-PT', 'CCTV NVR', 'Server room L2', '10.20.40.10/24'),
 ('IT-ADMIN-PC', 'PC-PT', 'IT administration workstation (only host allowed to SSH)', 'Server room L2', '10.20.100.30/24'),
 ('KM-L01-ACS1', '2960-24TT', 'Level 1 access switch (lobby, back office)', 'Level 1', 'Vlan10 10.20.10.11'),
 ('KM-L05-ACS1', '2960-24TT', 'Level 5 access switch (The Grains)', 'Level 5', 'Vlan10 10.20.10.12'),
 ('KM-L08-ACS1', '2960-24TT', 'Level 8 access switch (guest floor)', 'Level 8', 'Vlan10 10.20.10.13'),
 ('KM-L15-ACS1', '2960-24TT', 'Level 15 access switch (Kosmos)', 'Level 15', 'Vlan10 10.20.10.14'),
 ('L01-AP01', 'LAP 3702i', 'Lobby ceiling AP (C9120AXI stand-in)', 'Level 1', 'DHCP VLAN 10'),
 ('L05-AP01', 'LAP 3702i', 'The Grains ceiling AP', 'Level 5', 'DHCP VLAN 10'),
 ('L08-AP01', 'LAP 3702i', 'Room 801 wall-plate AP (C9105AXW stand-in)', 'Level 8', 'DHCP VLAN 10'),
 ('L15-AP01', 'LAP 3702i', 'Kosmos ceiling AP', 'Level 15', 'DHCP VLAN 10'),
 ('FO-PC', 'PC-PT', 'Front office PC (wired ADMIN)', 'Level 1', 'DHCP VLAN 100'),
 ('STAFF-LAPTOP', 'Laptop-PT + WPC300N', 'Staff laptop on KM-Staff', 'Level 1', 'DHCP VLAN 120'),
 ('GUEST-LAPTOP', 'Laptop-PT + WPC300N', 'Guest laptop on Cinnamon', 'Level 1', 'DHCP VLAN 200'),
 ('GRAINS-POS', 'PC-PT', 'Wired POS terminal', 'Level 5', 'DHCP VLAN 130'),
 ('POS-HANDHELD', 'Laptop-PT + WPC300N', 'POS handheld on KM-POS', 'Level 5', 'DHCP VLAN 130'),
 ('R801-STB', 'PC-PT', 'Room 801 IPTV set-top (wired)', 'Level 8', 'DHCP VLAN 30'),
 ('GUEST-PHONE', 'Smartphone-PT', 'Guest phone on Cinnamon', 'Level 8', 'DHCP VLAN 200'),
 ('KOSMOS-POS', 'PC-PT', 'Wired POS terminal, Kosmos bar', 'Level 15', 'DHCP VLAN 130'),
 ('DEVICE-TABLET', 'TabletPC-PT', 'Vendor / IoT device on KM-Devices', 'Level 15', 'DHCP VLAN 140'),
 ('GUEST-TABLET', 'TabletPC-PT', 'Guest tablet on Cinnamon', 'Level 15', 'DHCP VLAN 200'),
]
# cabling: A, portA, B, portB, cable, purpose
FLOORS = [('KM-L01-ACS1', 1, '10.20.10.11', 'L01-AP01', 'FO-PC', 100), ('KM-L05-ACS1', 2, '10.20.10.12', 'L05-AP01', 'GRAINS-POS', 130),
          ('KM-L08-ACS1', 3, '10.20.10.13', 'L08-AP01', 'R801-STB', 30), ('KM-L15-ACS1', 4, '10.20.10.14', 'L15-AP01', 'KOSMOS-POS', 130)]
LINKS = [
 ('ISP-DIALOG', 'G0/0', 'KM-EDGE-R1', 'G0/0/0', 'Copper straight', 'WAN 1 – corporate line 203.0.113.0/30'),
 ('ISP-SLT', 'G0/0', 'KM-EDGE-R1', 'G0/0/1', 'Copper straight', 'WAN 2 – backup line 198.51.100.0/30'),
 ('ISP-DIALOG', 'G0/1', 'ISP-SW1', 'Fa0/1', 'Copper straight', 'Internet 192.0.2.0/24'),
 ('ISP-SLT', 'G0/1', 'ISP-SW1', 'Fa0/2', 'Copper straight', 'Internet 192.0.2.0/24'),
 ('INTERNET-SRV', 'Fa0', 'ISP-SW1', 'Fa0/3', 'Copper straight', 'Internet server'),
 ('EXT-PC', 'Fa0', 'ISP-SW1', 'Fa0/4', 'Copper straight', 'Outside test host'),
 ('KM-EDGE-R1', 'G0/0/2', 'KM-CORE-SW1', 'Gi1/0/24', 'Copper straight', 'Routed transit 10.255.255.0/30'),
 ('KM-WLC1', 'Gig1', 'KM-CORE-SW1', 'Gi1/0/10', 'Copper straight', 'Trunk 10,30,120,130,140,200 (native 10)'),
 ('KM-SF-SW1', 'Gi0/1', 'KM-CORE-SW1', 'Gi1/0/11', 'Copper straight', 'Trunk 10,30,40,100 (native 999)'),
 ('AAA-SRV', 'Fa0', 'KM-SF-SW1', 'Fa0/1', 'Copper straight', 'Access VLAN 100'),
 ('OPERA-PMS', 'Fa0', 'KM-SF-SW1', 'Fa0/2', 'Copper straight', 'Access VLAN 100'),
 ('KEYCARD-SRV', 'Fa0', 'KM-SF-SW1', 'Fa0/3', 'Copper straight', 'Access VLAN 100'),
 ('IPTV-HEADEND', 'Fa0', 'KM-SF-SW1', 'Fa0/4', 'Copper straight', 'Access VLAN 30'),
 ('CCTV-NVR', 'Fa0', 'KM-SF-SW1', 'Fa0/5', 'Copper straight', 'Access VLAN 40'),
 ('IT-ADMIN-PC', 'Fa0', 'KM-SF-SW1', 'Fa0/6', 'Copper straight', 'Access VLAN 100'),
]
for sw, n, ip, ap, wired, wv in FLOORS:
    LINKS += [(sw, 'Gi0/1', 'KM-CORE-SW1', f'Gi1/0/{2*n-1}', 'Copper straight', f'Po{n} member (LACP trunk)'),
              (sw, 'Gi0/2', 'KM-CORE-SW1', f'Gi1/0/{2*n}', 'Copper straight', f'Po{n} member (LACP trunk)'),
              (ap, 'Gig0', sw, 'Fa0/1', 'Copper straight', 'Access VLAN 10 (AP needs power adapter)'),
              (wired, 'Fa0', sw, 'Fa0/2', 'Copper straight', f'Access VLAN {wv}')]
WIRELESS = [('STAFF-LAPTOP', 'L01-AP01', 'KM-Staff', 'staff01 / Staff@2026'), ('GUEST-LAPTOP', 'L01-AP01', 'Cinnamon', 'Cinnamon@Guest26'),
            ('POS-HANDHELD', 'L05-AP01', 'KM-POS', 'pos01 / Pos@2026'), ('GUEST-PHONE', 'L08-AP01', 'Cinnamon', 'Cinnamon@Guest26'),
            ('DEVICE-TABLET', 'L15-AP01', 'KM-Devices', 'KMyst-IoT-2026'), ('GUEST-TABLET', 'L15-AP01', 'Cinnamon', 'Cinnamon@Guest26')]
STATIC = [('INTERNET-SRV', '192.0.2.10', '255.255.255.0', '192.0.2.1', '192.0.2.10'), ('EXT-PC', '192.0.2.50', '255.255.255.0', '192.0.2.1', '192.0.2.10'),
          ('AAA-SRV', '10.20.100.20', '255.255.255.0', '10.20.100.1', '192.0.2.10'), ('OPERA-PMS', '10.20.100.21', '255.255.255.0', '10.20.100.1', '192.0.2.10'),
          ('KEYCARD-SRV', '10.20.100.22', '255.255.255.0', '10.20.100.1', '192.0.2.10'), ('IPTV-HEADEND', '10.20.30.10', '255.255.255.0', '10.20.30.1', '192.0.2.10'),
          ('CCTV-NVR', '10.20.40.10', '255.255.255.0', '10.20.40.1', '192.0.2.10'), ('IT-ADMIN-PC', '10.20.100.30', '255.255.255.0', '10.20.100.1', '192.0.2.10')]

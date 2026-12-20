# Kandy Myst by Cinnamon – Packet Tracer build plan (CT6052ES Part B)

Packet Tracer 9.0.1 build of the secure enterprise WLAN redesign. Open the physical topology (KM_Physical_Topology.vsdx / .png) beside Packet Tracer and build left to right: place, cable, paste configs, then do the GUI steps and the tests. All addresses are the proposed design scheme, not hotel production addressing. Passwords are lab-only.

## 1. What the build proves

- Dual-ISP edge: all hotel traffic is NAT-translated on the primary line (ISP-DIALOG) and a floating static route keeps the backup line (ISP-SLT) ready. Packet Tracer has no policy-based routing, so the production rule that sends guests to their own line is documented, not simulated.
- One L3 core with SVI gateways, DHCP pools and inter-VLAN ACLs that implement the Part B firewall policy (Table 13).
- A WLC with five WLANs mapped to five VLANs; lightweight APs on access ports in the management VLAN only (closes Part A finding 5.1).
- 802.1X (WPA2-Enterprise in Packet Tracer) for staff and POS against a RADIUS server; PSK for TVs, devices and the guest SSID.
- Access-layer hardening: LACP uplinks, port security, BPDU guard, unused ports shut in VLAN 999, SSH-only management restricted to the IT admin PC, RADIUS login on the access switches with local fallback, syslog and NTP. DHCP snooping runs on KM-SF-SW1 only: Packet Tracer cannot mark a Port-channel as trusted, so on the floor switches it would drop every DHCP offer.

## 2. Device list

| Hostname | Packet Tracer model | Role | Zone | Addressing |
|---|---|---|---|---|
| ISP-DIALOG | 2911 | Simulated ISP 1 (corporate line) | Internet | G0/0 203.0.113.1/30 · G0/1 192.0.2.1/24 |
| ISP-SLT | 2911 | Simulated ISP 2 (backup line) | Internet | G0/0 198.51.100.1/30 · G0/1 192.0.2.2/24 |
| ISP-SW1 | 2960-24TT | Internet exchange switch | Internet | no IP |
| INTERNET-SRV | Server-PT | Public web, DNS, payment and vendor cloud stand-in | Internet | 192.0.2.10/24 · GW .1 |
| EXT-PC | PC-PT | Outside user / attacker test host | Internet | 192.0.2.50/24 · GW .1 |
| KM-EDGE-R1 | ISR4331 | Edge router: dual ISP with floating backup route, NAT, anti-spoof ACL (SD-WAN stand-in) | Server room L2 | G0/0/0 203.0.113.2 · G0/0/1 198.51.100.2 · G0/0/2 10.255.255.1/30 |
| KM-CORE-SW1 | 3650-24PS | Core L3 switch (stand-in for 2 × C9500 SVL): SVIs, DHCP, inter-VLAN ACLs, STP root | Server room L2 | Gi1/0/24 10.255.255.2/30 · SVIs x.x.x.1 |
| KM-WLC1 | WLC-3504 | Wireless LAN controller (stand-in for C9800-L HA pair) | Server room L2 | mgmt 10.20.10.5 |
| KM-SF-SW1 | 2960-24TT | Server-farm access switch | Server room L2 | Vlan10 10.20.10.15 |
| AAA-SRV | Server-PT | RADIUS (AAA), NTP and Syslog | Server room L2 | 10.20.100.20/24 |
| OPERA-PMS | Server-PT | Opera PMS / interfaces | Server room L2 | 10.20.100.21/24 |
| KEYCARD-SRV | Server-PT | Door-lock key card server | Server room L2 | 10.20.100.22/24 |
| IPTV-HEADEND | Server-PT | IPTV head-end | Server room L2 | 10.20.30.10/24 |
| CCTV-NVR | Server-PT | CCTV NVR | Server room L2 | 10.20.40.10/24 |
| IT-ADMIN-PC | PC-PT | IT administration workstation (only host allowed to SSH) | Server room L2 | 10.20.100.30/24 |
| KM-L01-ACS1 | 2960-24TT | Level 1 access switch (lobby, back office) | Level 1 | Vlan10 10.20.10.11 |
| KM-L05-ACS1 | 2960-24TT | Level 5 access switch (The Grains) | Level 5 | Vlan10 10.20.10.12 |
| KM-L08-ACS1 | 2960-24TT | Level 8 access switch (guest floor) | Level 8 | Vlan10 10.20.10.13 |
| KM-L15-ACS1 | 2960-24TT | Level 15 access switch (Kosmos) | Level 15 | Vlan10 10.20.10.14 |
| L01-AP01 | LAP 3702i | Lobby ceiling AP (C9120AXI stand-in) | Level 1 | DHCP VLAN 10 |
| L05-AP01 | LAP 3702i | The Grains ceiling AP | Level 5 | DHCP VLAN 10 |
| L08-AP01 | LAP 3702i | Room 801 wall-plate AP (C9105AXW stand-in) | Level 8 | DHCP VLAN 10 |
| L15-AP01 | LAP 3702i | Kosmos ceiling AP | Level 15 | DHCP VLAN 10 |
| FO-PC | PC-PT | Front office PC (wired ADMIN) | Level 1 | DHCP VLAN 100 |
| STAFF-LAPTOP | Laptop-PT + WPC300N | Staff laptop on KM-Staff | Level 1 | DHCP VLAN 120 |
| GUEST-LAPTOP | Laptop-PT + WPC300N | Guest laptop on Cinnamon | Level 1 | DHCP VLAN 200 |
| GRAINS-POS | PC-PT | Wired POS terminal | Level 5 | DHCP VLAN 130 |
| POS-HANDHELD | Laptop-PT + WPC300N | POS handheld on KM-POS | Level 5 | DHCP VLAN 130 |
| R801-STB | PC-PT | Room 801 IPTV set-top (wired) | Level 8 | DHCP VLAN 30 |
| GUEST-PHONE | Smartphone-PT | Guest phone on Cinnamon | Level 8 | DHCP VLAN 200 |
| KOSMOS-POS | PC-PT | Wired POS terminal, Kosmos bar | Level 15 | DHCP VLAN 130 |
| DEVICE-TABLET | TabletPC-PT | Vendor / IoT device on KM-Devices | Level 15 | DHCP VLAN 140 |
| GUEST-TABLET | TabletPC-PT | Guest tablet on Cinnamon | Level 15 | DHCP VLAN 200 |

Physical preparation: the 3650-24PS needs an AC power supply dragged into its power slot (Physical tab); each 3702i AP needs its power adapter (Physical tab); swap each Laptop-PT's Ethernet module for WPC300N with the laptop powered off. Smartphone-PT and TabletPC-PT have built-in wireless.

## 3. Cabling table

| # | From | Port | To | Port | Cable | Purpose |
|---|---|---|---|---|---|---|
| 1 | ISP-DIALOG | G0/0 | KM-EDGE-R1 | G0/0/0 | Copper straight | WAN 1 – corporate line 203.0.113.0/30 |
| 2 | ISP-SLT | G0/0 | KM-EDGE-R1 | G0/0/1 | Copper straight | WAN 2 – backup line 198.51.100.0/30 |
| 3 | ISP-DIALOG | G0/1 | ISP-SW1 | Fa0/1 | Copper straight | Internet 192.0.2.0/24 |
| 4 | ISP-SLT | G0/1 | ISP-SW1 | Fa0/2 | Copper straight | Internet 192.0.2.0/24 |
| 5 | INTERNET-SRV | Fa0 | ISP-SW1 | Fa0/3 | Copper straight | Internet server |
| 6 | EXT-PC | Fa0 | ISP-SW1 | Fa0/4 | Copper straight | Outside test host |
| 7 | KM-EDGE-R1 | G0/0/2 | KM-CORE-SW1 | Gi1/0/24 | Copper straight | Routed transit 10.255.255.0/30 |
| 8 | KM-WLC1 | Gig1 | KM-CORE-SW1 | Gi1/0/10 | Copper straight | Trunk 10,30,120,130,140,200 (native 10) |
| 9 | KM-SF-SW1 | Gi0/1 | KM-CORE-SW1 | Gi1/0/11 | Copper straight | Trunk 10,30,40,100 (native 999) |
| 10 | AAA-SRV | Fa0 | KM-SF-SW1 | Fa0/1 | Copper straight | Access VLAN 100 |
| 11 | OPERA-PMS | Fa0 | KM-SF-SW1 | Fa0/2 | Copper straight | Access VLAN 100 |
| 12 | KEYCARD-SRV | Fa0 | KM-SF-SW1 | Fa0/3 | Copper straight | Access VLAN 100 |
| 13 | IPTV-HEADEND | Fa0 | KM-SF-SW1 | Fa0/4 | Copper straight | Access VLAN 30 |
| 14 | CCTV-NVR | Fa0 | KM-SF-SW1 | Fa0/5 | Copper straight | Access VLAN 40 |
| 15 | IT-ADMIN-PC | Fa0 | KM-SF-SW1 | Fa0/6 | Copper straight | Access VLAN 100 |
| 16 | KM-L01-ACS1 | Gi0/1 | KM-CORE-SW1 | Gi1/0/1 | Copper straight | Po1 member (LACP trunk) |
| 17 | KM-L01-ACS1 | Gi0/2 | KM-CORE-SW1 | Gi1/0/2 | Copper straight | Po1 member (LACP trunk) |
| 18 | L01-AP01 | Gig0 | KM-L01-ACS1 | Fa0/1 | Copper straight | Access VLAN 10 (AP needs power adapter) |
| 19 | FO-PC | Fa0 | KM-L01-ACS1 | Fa0/2 | Copper straight | Access VLAN 100 |
| 20 | KM-L05-ACS1 | Gi0/1 | KM-CORE-SW1 | Gi1/0/3 | Copper straight | Po2 member (LACP trunk) |
| 21 | KM-L05-ACS1 | Gi0/2 | KM-CORE-SW1 | Gi1/0/4 | Copper straight | Po2 member (LACP trunk) |
| 22 | L05-AP01 | Gig0 | KM-L05-ACS1 | Fa0/1 | Copper straight | Access VLAN 10 (AP needs power adapter) |
| 23 | GRAINS-POS | Fa0 | KM-L05-ACS1 | Fa0/2 | Copper straight | Access VLAN 130 |
| 24 | KM-L08-ACS1 | Gi0/1 | KM-CORE-SW1 | Gi1/0/5 | Copper straight | Po3 member (LACP trunk) |
| 25 | KM-L08-ACS1 | Gi0/2 | KM-CORE-SW1 | Gi1/0/6 | Copper straight | Po3 member (LACP trunk) |
| 26 | L08-AP01 | Gig0 | KM-L08-ACS1 | Fa0/1 | Copper straight | Access VLAN 10 (AP needs power adapter) |
| 27 | R801-STB | Fa0 | KM-L08-ACS1 | Fa0/2 | Copper straight | Access VLAN 30 |
| 28 | KM-L15-ACS1 | Gi0/1 | KM-CORE-SW1 | Gi1/0/7 | Copper straight | Po4 member (LACP trunk) |
| 29 | KM-L15-ACS1 | Gi0/2 | KM-CORE-SW1 | Gi1/0/8 | Copper straight | Po4 member (LACP trunk) |
| 30 | L15-AP01 | Gig0 | KM-L15-ACS1 | Fa0/1 | Copper straight | Access VLAN 10 (AP needs power adapter) |
| 31 | KOSMOS-POS | Fa0 | KM-L15-ACS1 | Fa0/2 | Copper straight | Access VLAN 130 |

Wireless associations (no cable):

| Client | Joins via | SSID | Credential |
|---|---|---|---|
| STAFF-LAPTOP | L01-AP01 | KM-Staff | staff01 / Staff@2026 |
| GUEST-LAPTOP | L01-AP01 | Cinnamon | Cinnamon@Guest26 |
| POS-HANDHELD | L05-AP01 | KM-POS | pos01 / Pos@2026 |
| GUEST-PHONE | L08-AP01 | Cinnamon | Cinnamon@Guest26 |
| DEVICE-TABLET | L15-AP01 | KM-Devices | KMyst-IoT-2026 |
| GUEST-TABLET | L15-AP01 | Cinnamon | Cinnamon@Guest26 |

## 4. VLAN and IP plan

| VLAN | Name | Subnet | Gateway (core SVI) | WLC dynamic interface | DHCP range | Purpose |
|---|---|---|---|---|---|---|
| 10 | MGMT | 10.20.10.0/24 | 10.20.10.1 | 10.20.10.5 | from 10.20.10.50 | Switch, AP and WLC management (CAPWAP) |
| 30 | IPTV | 10.20.30.0/24 | 10.20.30.1 | 10.20.30.5 | from 10.20.30.50 | Room televisions and IPTV head-end |
| 40 | CCTV | 10.20.40.0/24 | 10.20.40.1 | – | from 10.20.40.50 | CCTV NVR and cameras |
| 100 | ADMIN | 10.20.100.0/24 | 10.20.100.1 | – | from 10.20.100.100 | Back-office PCs and servers (wired only) |
| 120 | STAFF | 10.20.120.0/24 | 10.20.120.1 | 10.20.120.5 | from 10.20.120.50 | KM-Staff WLAN (802.1X) |
| 130 | POS | 10.20.130.0/24 | 10.20.130.1 | 10.20.130.5 | from 10.20.130.50 | KM-POS WLAN and wired POS |
| 140 | DEVICES | 10.20.140.0/24 | 10.20.140.1 | 10.20.140.5 | from 10.20.140.50 | KM-Devices WLAN (IoT, vendor devices) |
| 200 | GUEST | 172.20.0.0/22 | 172.20.0.1 | 172.20.0.5 | from 172.20.0.50 | Cinnamon guest WLAN, internet only |
| 999 | PARKING | – | – | – | – | Unused ports and trunk native VLAN (no hosts) |
| – | Transit | 10.255.255.0/30 | edge .1, core .2 | – | – | Routed link edge ↔ core |
| – | WAN1 | 203.0.113.0/30 | ISP-DIALOG .1, edge .2 | – | – | Corporate internet line |
| – | WAN2 | 198.51.100.0/30 | ISP-SLT .1, edge .2 | – | – | Backup internet line |
| – | Internet LAN | 192.0.2.0/24 | ISP-DIALOG .1, ISP-SLT .2 | – | – | INTERNET-SRV .10, EXT-PC .50 |

Static hosts (set on the Desktop > IP Configuration tab):

| Host | IP | Mask | Gateway | DNS |
|---|---|---|---|---|
| INTERNET-SRV | 192.0.2.10 | 255.255.255.0 | 192.0.2.1 | 192.0.2.10 |
| EXT-PC | 192.0.2.50 | 255.255.255.0 | 192.0.2.1 | 192.0.2.10 |
| AAA-SRV | 10.20.100.20 | 255.255.255.0 | 10.20.100.1 | 192.0.2.10 |
| OPERA-PMS | 10.20.100.21 | 255.255.255.0 | 10.20.100.1 | 192.0.2.10 |
| KEYCARD-SRV | 10.20.100.22 | 255.255.255.0 | 10.20.100.1 | 192.0.2.10 |
| IPTV-HEADEND | 10.20.30.10 | 255.255.255.0 | 10.20.30.1 | 192.0.2.10 |
| CCTV-NVR | 10.20.40.10 | 255.255.255.0 | 10.20.40.1 | 192.0.2.10 |
| IT-ADMIN-PC | 10.20.100.30 | 255.255.255.0 | 10.20.100.1 | 192.0.2.10 |

All other end devices use DHCP. The APs and the WLC management interface share VLAN 10, so the APs find the controller by CAPWAP broadcast; in production DHCP option 43 would point them at the controller (Packet Tracer's IOS DHCP pool does not accept option 43).

## 5. Build order

1. Place every device from section 2 and rename it (Config tab > Display Name and hostname). Add the 3650 power supply, AP power adapters and WPC300N cards.
2. Cable exactly as section 3, Copper Straight-Through everywhere. Wait for links to turn green (Fast Forward Time helps).
3. Paste the CLI files in this order: 01 ISP-DIALOG, 02 ISP-SLT, 03 ISP-SW1, 04 KM-EDGE-R1, 05 KM-CORE-SW1, 06 KM-SF-SW1, 07–10 floor switches. Paste in blocks of about 30 lines; read any '% Invalid input' message before continuing.
4. Configure the servers (section 6), then the WLC (section 7).
5. Wait for the four APs to obtain 10.20.10.50+ addresses and join the WLC (Monitor > Access Points shows them).
6. Configure the wireless clients (section 8), then run the tests (section 9) and take the screenshots for Appendix 02.
7. Save the .pkt file as KM_Secure_WLAN_PT901.pkt and keep it with the report evidence.

## 6. Server GUI settings

- **AAA-SRV** (10.20.100.20): Services > AAA = On. Network Configuration – add these clients, all type Radius, key KMyst-Radius-2026: KM-WLC1 10.20.10.5; KM-L01-ACS1 10.20.10.11; KM-L05-ACS1 10.20.10.12; KM-L08-ACS1 10.20.10.13; KM-L15-ACS1 10.20.10.14; KM-SF-SW1 10.20.10.15. User Setup: staff01 / Staff@2026, staff02 / Staff2@2026, pos01 / Pos@2026, netadmin / KMyst@Net2026. Services > NTP = On; Services > SYSLOG = On; turn DHCP, DNS, HTTP and HTTPS Off.
- **INTERNET-SRV** (192.0.2.10): DNS On with A records www.example.com and pay.example.com → 192.0.2.10; HTTP and HTTPS On; DHCP Off.
- **OPERA-PMS, KEYCARD-SRV, IPTV-HEADEND, CCTV-NVR**: static IP only (section 4); switch every service Off except HTTP on OPERA-PMS (to show POS can reach it).

## 7. WLC (KM-WLC1) GUI settings

- Config tab > Management interface: IP 10.20.10.5, mask 255.255.255.0, gateway 10.20.10.1 (leave VLAN 0 – the core sends VLAN 10 untagged as native).
- From IT-ADMIN-PC, Desktop > Web Browser > http://10.20.10.5. Create the admin account (admin / KMyst@Wlc2026) and log in.
- Controller > Interfaces > New, five times: staff VLAN 120 IP 10.20.120.5; pos VLAN 130 IP 10.20.130.5; iptv VLAN 30 IP 10.20.30.5; devices VLAN 140 IP 10.20.140.5; guest VLAN 200 IP 172.20.0.5 mask 255.255.252.0. For each: port 1, gateway = the VLAN's .1 address, primary DHCP server = the same .1 address.
- Security > AAA > RADIUS > Authentication > New: server 10.20.100.20, shared secret KMyst-Radius-2026, port 1645 (the port AAA-SRV listens on), enabled.
- WLANs > Create New, five times: KM-Staff → interface staff, Security Layer 2 WPA+WPA2, WPA2/AES, Auth Key Mgmt 802.1X, AAA Servers tab = 10.20.100.20; KM-POS → pos, same 802.1X settings; KM-IPTV → iptv, PSK KMyst-TV-2026; KM-Devices → devices, PSK KMyst-IoT-2026; Cinnamon → guest, PSK Cinnamon@Guest26. Tick Status Enabled on each and Apply.
- Monitor > Access Points: all four APs should be listed after they boot.

## 8. Wireless client settings

- STAFF-LAPTOP: Desktop > PC Wireless (or Config > Wireless0): SSID KM-Staff, WPA2-Enterprise, user staff01, password Staff@2026, encryption AES, IP DHCP.
- POS-HANDHELD: SSID KM-POS, WPA2-Enterprise, pos01 / Pos@2026, DHCP.
- GUEST-LAPTOP, GUEST-PHONE, GUEST-TABLET: SSID Cinnamon, WPA2-PSK, key Cinnamon@Guest26, DHCP.
- DEVICE-TABLET: SSID KM-Devices, WPA2-PSK, key KMyst-IoT-2026, DHCP.

## 9. Verification tests and screenshots

| Test | Where / command | Expected result |
|---|---|---|
| PT-01 Topology | Packet Tracer logical workspace | All links green; screenshot of the whole topology |
| PT-02 EtherChannel | KM-CORE-SW1: show etherchannel summary | Po1–Po4 (SU), members (P) |
| PT-03 VLANs and trunks | KM-CORE-SW1: show vlan brief; show interfaces trunk | VLANs 10–999 present; trunks carry only the listed VLANs |
| PT-04 AP join | WLC GUI Monitor > Access Points; core: show ip dhcp binding | 4 APs joined with 10.20.10.5x addresses |
| PT-05 Staff 802.1X | STAFF-LAPTOP ipconfig | 10.20.120.x from DHCP; ping 10.20.100.21 succeeds |
| PT-06 Wrong password | STAFF-LAPTOP with password Wrong123 | Association fails, no IP address |
| PT-07 Staff blocked from MGMT | STAFF-LAPTOP: ping 10.20.10.11 | Destination host unreachable (STAFF-IN) |
| PT-08 POS scope | POS-HANDHELD: browse http://10.20.100.21 and https://pay.example.com; ping 10.20.120.1 | PMS and payment site open; other traffic denied (POS-IN) |
| PT-09 Guest isolation | GUEST-LAPTOP: browse http://www.example.com; ping 10.20.100.20 | Internet works; hotel server unreachable (GUEST-IN) |
| PT-10 Internet via NAT | KM-EDGE-R1: show ip nat translations while a guest and a staff device browse | Both translated to 203.0.113.2 on the primary line |
| PT-11 IPTV containment | R801-STB: ping 10.20.30.10, then ping 10.20.100.21 | Head-end reachable; PMS unreachable (IPTV-IN) |
| PT-12 DHCP snooping | KM-SF-SW1: show ip dhcp snooping | Snooping enabled for VLANs 10, 30, 40, 100, 130; uplink Gi0/1 trusted |
| PT-13 Port security | KM-L01-ACS1: show port-security | Fa0/1 and Fa0/2 secure, sticky MACs learnt |
| PT-14 Management plane | IT-ADMIN-PC: ssh -l netadmin 10.20.10.11 (RADIUS); STAFF-LAPTOP: ssh 10.20.10.11 | Admin PC logs in via RADIUS; staff laptop refused |
| PT-15 Logging and time | KM-CORE-SW1: show ntp status; AAA-SRV Services > SYSLOG | NTP synchronised to 10.20.100.20; syslog entries received |

## 10. Troubleshooting

- **EtherChannel stays down** – both ends must use mode active and identical trunk settings; configure the member interfaces before the Port-channel and check with show etherchannel summary.
- **Core rejects 'switchport mode trunk'** – enter 'switchport trunk encapsulation dot1q' first, then repeat the trunk commands.
- **APs do not join** – the AP port must be access VLAN 10, the AP needs its power adapter, and the WLC trunk's native VLAN must be 10 so the APs and the WLC share a subnet.
- **802.1X fails** – the RADIUS client on AAA-SRV must be 10.20.10.5 with key KMyst-Radius-2026, the WLAN must point at the RADIUS server, and the user must exist.
- **Guests have no internet** – check show ip nat translations and show access-lists NAT-CORP on KM-EDGE-R1 (it must include 172.20.0.0 0.0.3.255), and GUEST-IN on KM-CORE-SW1.
- **Switch SSH refused** – generate RSA keys (crypto key generate rsa general-keys modulus 1024), check the MGMT-ONLY access list and that AAA-SRV lists the switch as a RADIUS client; the local admin account still works if RADIUS is down.
- **Port goes err-disabled** – BPDU guard or port security tripped: shutdown / no shutdown the port after removing the cause.

## 11. Packet Tracer limitations (state these in the report)

| Production design | Packet Tracer stand-in | Effect |
|---|---|---|
| 2 × Catalyst 9500 StackWise Virtual core | 1 × 3650-24PS | No core redundancy in the simulation |
| C9800-L controller pair with SSO | 1 × WLC-3504 | No controller failover |
| C9105AXW / C9120AXI Wi-Fi 6 APs | LAP 3702i (Wi-Fi 5) | Radio features differ; logic identical |
| WPA3-Enterprise EAP-TLS with Intune certificates | WPA2-Enterprise with username/password | Proves 802.1X and RADIUS, not certificates |
| Guest portal + OWE, identity PSK for TVs | WPA2-PSK | Isolation is proved by VLAN and ACL, not by the portal |
| SD-WAN appliance: guests on their own line, NAT failover | ISR4331 with one NAT rule and a floating static route | No guest/staff line split; NAT does not fail over to WAN2 |
| Firewall between zones | Core SVI ACLs and edge ACL | Stateless filtering only |
| PoE+ switches | AP power adapters | No PoE budget modelled |
| DHCP snooping on every access switch | Snooping on KM-SF-SW1 only | Packet Tracer cannot trust a Port-channel |
| RADIUS login on the core | Local login on KM-CORE-SW1 | The 3650 in Packet Tracer rejects the RADIUS server commands |

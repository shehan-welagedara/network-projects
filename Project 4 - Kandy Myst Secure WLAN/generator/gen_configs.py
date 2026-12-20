from design import *
S = SECRET
def base(host, banner=True):
    return f"""! ===== {host} =====
enable
configure terminal
hostname {host}
no ip domain-lookup
ip domain-name kandymyst.local
enable secret {S['enable']}
username admin privilege 15 secret {S['admin']}
service password-encryption
""" + ("banner motd ^Authorised Kandy Myst IT staff only. Activity is logged.^\n" if banner else "")
def mgmt_lines(radius=True, acl=True):
    s = ""
    if radius:
        s += f"""aaa new-model
radius-server host 10.20.100.20 auth-port 1645 key {S['radius']}
aaa authentication login default group radius local
"""
    if acl:
        s += """ip access-list standard MGMT-ONLY
 permit host 10.20.100.30
 permit 10.20.10.0 0.0.0.255
 deny any log
"""
    s += """crypto key generate rsa general-keys modulus 1024
ip ssh version 2
line con 0
 logging synchronous
 exec-timeout 10 0
 login """ + ("authentication default" if radius else "local") + """
line vty 0 15
 transport input ssh
 exec-timeout 10 0
 login """ + ("authentication default" if radius else "local") + "\n" + (" access-class MGMT-ONLY in\n" if acl else "") + """exit
logging host 10.20.100.20
ntp server 10.20.100.20
no ip http server
"""
    return s
END = "end\nwrite memory\n"
cfg = {}
cfg['ISP-DIALOG'] = base('ISP-DIALOG', False) + """interface GigabitEthernet0/0
 description WAN to KM-EDGE-R1 G0/0/0 (hotel corporate line)
 ip address 203.0.113.1 255.255.255.252
 no shutdown
interface GigabitEthernet0/1
 description Internet LAN (ISP-SW1)
 ip address 192.0.2.1 255.255.255.0
 no shutdown
exit
! return path to the other ISP's customer link
ip route 198.51.100.0 255.255.255.252 192.0.2.2
""" + END
cfg['ISP-SLT'] = base('ISP-SLT', False) + """interface GigabitEthernet0/0
 description WAN to KM-EDGE-R1 G0/0/1 (hotel guest line)
 ip address 198.51.100.1 255.255.255.252
 no shutdown
interface GigabitEthernet0/1
 description Internet LAN (ISP-SW1)
 ip address 192.0.2.2 255.255.255.0
 no shutdown
exit
ip route 203.0.113.0 255.255.255.252 192.0.2.1
""" + END
cfg['ISP-SW1'] = base('ISP-SW1', False) + "! Simulated internet switch: no configuration needed beyond the hostname.\n" + END
cfg['KM-EDGE-R1'] = base('KM-EDGE-R1') + """interface GigabitEthernet0/0/0
 description WAN1 ISP-DIALOG corporate line
 ip address 203.0.113.2 255.255.255.252
 ip nat outside
 ip access-group OUTSIDE-IN in
 no cdp enable
 no shutdown
interface GigabitEthernet0/0/1
 description WAN2 ISP-SLT guest line
 ip address 198.51.100.2 255.255.255.252
 ip nat outside
 ip access-group OUTSIDE-IN in
 no cdp enable
 no shutdown
interface GigabitEthernet0/0/2
 description Transit to KM-CORE-SW1 Gi1/0/24
 ip address 10.255.255.1 255.255.255.252
 ip nat inside
 no shutdown
exit
! anti-spoofing: private sources can never arrive from the internet
ip access-list extended OUTSIDE-IN
 deny ip 10.0.0.0 0.255.255.255 any
 deny ip 172.16.0.0 0.15.255.255 any
 deny ip 192.168.0.0 0.0.255.255 any
 permit ip any any
! NAT overload on the primary line (Packet Tracer has no policy-based routing, so guests cannot be steered to WAN2)
ip access-list standard NAT-CORP
 permit 10.20.0.0 0.0.255.255
 permit 172.20.0.0 0.0.3.255
ip nat inside source list NAT-CORP interface GigabitEthernet0/0/0 overload
ip route 0.0.0.0 0.0.0.0 203.0.113.1
ip route 0.0.0.0 0.0.0.0 198.51.100.1 10
ip route 10.20.0.0 255.255.0.0 10.255.255.2
ip route 172.20.0.0 255.255.252.0 10.255.255.2
""" + mgmt_lines(radius=False, acl=False).replace(" access-class MGMT-ONLY in\n", "") + END
# ---- core ----
c = base('KM-CORE-SW1') + "ip routing\nspanning-tree mode rapid-pvst\n"
for v in VLANS: c += f"vlan {v[0]}\n name {v[1]}\n"
c += "exit\nspanning-tree vlan 10,30,40,100,120,130,140,200,999 root primary\n"
for sw, n, ip, ap, wired, wv in FLOORS:
    c += f"""interface range GigabitEthernet1/0/{2*n-1}-{2*n}
 description Uplink to {sw} (Po{n})
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,30,40,100,130,999
 channel-group {n} mode active
 no shutdown
interface Port-channel{n}
 description LACP trunk to {sw}
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,30,40,100,130,999
"""
c += """interface GigabitEthernet1/0/10
 description KM-WLC1 Gig1 (CAPWAP + WLAN VLANs)
 switchport mode trunk
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,30,120,130,140,200
 no shutdown
interface GigabitEthernet1/0/11
 description KM-SF-SW1 Gi0/1 (server farm)
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,30,40,100,999
 no shutdown
interface GigabitEthernet1/0/24
 description Routed transit to KM-EDGE-R1 G0/0/2
 no switchport
 ip address 10.255.255.2 255.255.255.252
 no shutdown
interface GigabitEthernet1/0/9
 description UNUSED
 switchport mode access
 switchport access vlan 999
 shutdown
interface range GigabitEthernet1/0/12-23
 description UNUSED
 switchport mode access
 switchport access vlan 999
 shutdown
exit
"""
ACL_IN = {30: 'IPTV-IN', 120: 'STAFF-IN', 130: 'POS-IN', 140: 'DEV-IN', 200: 'GUEST-IN'}
for v in VLANS:
    if v[2] is None: continue
    c += f"interface Vlan{v[0]}\n description {v[1]} - {v[7]}\n ip address {v[4]} {v[3]}\n"
    if v[0] in ACL_IN: c += f" ip access-group {ACL_IN[v[0]]} in\n"
    c += " no shutdown\n"
c += "exit\n"
for v in VLANS:
    if v[2] is None: continue
    c += f"ip dhcp excluded-address {v[4]} {v[6]}\n"
for v in VLANS:
    if v[2] is None: continue
    c += f"ip dhcp pool {v[1]}\n network {v[2]} {v[3]}\n default-router {v[4]}\n dns-server 192.0.2.10\n"
c += """exit
! ---- inter-VLAN security policy (Part B, Table 13) ----
ip access-list extended GUEST-IN
 remark Guests: DHCP, DNS and internet only
 permit udp any any eq bootps
 permit udp 172.20.0.0 0.0.3.255 host 192.0.2.10 eq domain
 deny ip any 10.0.0.0 0.255.255.255
 deny ip any 172.16.0.0 0.15.255.255
 deny ip any 192.168.0.0 0.0.255.255
 permit ip 172.20.0.0 0.0.3.255 any
ip access-list extended POS-IN
 remark POS: PMS and payment gateway only (PCI DSS scope)
 permit udp any any eq bootps
 permit udp 10.20.130.0 0.0.0.255 host 192.0.2.10 eq domain
 permit ip 10.20.130.0 0.0.0.255 host 10.20.100.21
 permit tcp 10.20.130.0 0.0.0.255 host 192.0.2.10 eq 443
 deny ip any any
ip access-list extended IPTV-IN
 remark Televisions: head-end only (same VLAN), nothing routed
 permit udp any any eq bootps
 deny ip any any
ip access-list extended DEV-IN
 remark Devices: named vendor cloud only
 permit udp any any eq bootps
 permit udp 10.20.140.0 0.0.0.255 host 192.0.2.10 eq domain
 permit tcp 10.20.140.0 0.0.0.255 host 192.0.2.10 eq 443
 deny ip any any
ip access-list extended STAFF-IN
 remark Staff: no infrastructure, CCTV or POS access; servers and internet allowed
 permit udp any any eq bootps
 deny ip any 10.20.10.0 0.0.0.255
 deny ip any 10.20.40.0 0.0.0.255
 deny ip any 10.20.130.0 0.0.0.255
 permit ip any any
ip route 0.0.0.0 0.0.0.0 10.255.255.1
""" + mgmt_lines().replace(f"radius-server host 10.20.100.20 auth-port 1645 key {S['radius']}\n", "").replace("aaa authentication login default group radius local", "aaa authentication login default local") + END
cfg['KM-CORE-SW1'] = c
def access(host, ip, trunk, ports, po=None, snoop=True):
    s = base(host) + "spanning-tree mode rapid-pvst\n"
    for v in VLANS:
        if v[0] in (10, 30, 40, 100, 130, 999): s += f"vlan {v[0]}\n name {v[1]}\n"
    s += "exit\n" + ("ip dhcp snooping\nip dhcp snooping vlan 10,30,40,100,130\nno ip dhcp snooping information option\n" if snoop else "! DHCP snooping not used here: Packet Tracer cannot trust a Port-channel, so it would drop DHCP offers\n")
    if po:
        s += f"""interface range GigabitEthernet0/1-2
 description Uplink to KM-CORE-SW1 (Po{po})
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan {trunk}
 ip dhcp snooping trust
 channel-group {po} mode active
 no shutdown
interface Port-channel{po}
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan {trunk}
 ip dhcp snooping trust
"""
    else:
        s += f"""interface GigabitEthernet0/1
 description Uplink to KM-CORE-SW1 Gi1/0/11
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan {trunk}
 ip dhcp snooping trust
 no shutdown
interface GigabitEthernet0/2
 description UNUSED
 shutdown
"""
    used = []
    for port, desc, vlan, ap in ports:
        used.append(port)
        s += f"""interface FastEthernet0/{port}
 description {desc}
 switchport mode access
 switchport access vlan {vlan}
 switchport nonegotiate
 spanning-tree portfast
 spanning-tree bpduguard enable
 switchport port-security
 switchport port-security maximum {1 if ap else 2}
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 ip dhcp snooping limit rate 15
 no shutdown
"""
    s += f"""interface range FastEthernet0/{max(used)+1}-24
 description UNUSED
 switchport mode access
 switchport access vlan 999
 shutdown
interface Vlan1
 shutdown
interface Vlan10
 description Management
 ip address {ip} 255.255.255.0
 no shutdown
exit
ip default-gateway 10.20.10.1
""" + mgmt_lines() + END
    return s
for sw, n, ip, ap, wired, wv in FLOORS:
    cfg[sw] = access(sw, ip, '10,30,40,100,130,999', [(1, f'{ap} lightweight AP', 10, True), (2, f'{wired}', wv, False)], po=n, snoop=False)
    cfg[sw] = '\n'.join(l for l in cfg[sw].split('\n') if 'ip dhcp snooping trust' not in l and 'ip dhcp snooping limit' not in l) 
cfg['KM-SF-SW1'] = access('KM-SF-SW1', '10.20.10.15', '10,30,40,100,999',
    [(1, 'AAA-SRV (RADIUS, NTP, Syslog)', 100, False), (2, 'OPERA-PMS', 100, False), (3, 'KEYCARD-SRV', 100, False),
     (4, 'IPTV-HEADEND', 30, False), (5, 'CCTV-NVR', 40, False), (6, 'IT-ADMIN-PC', 100, False)])
order = ['ISP-DIALOG', 'ISP-SLT', 'ISP-SW1', 'KM-EDGE-R1', 'KM-CORE-SW1', 'KM-SF-SW1', 'KM-L01-ACS1', 'KM-L05-ACS1', 'KM-L08-ACS1', 'KM-L15-ACS1']
for k, h in enumerate(order, 1):
    open(f'configs/{k:02d}_{h}.txt', 'w').write(cfg[h])
print({h: cfg[h].count('\n') for h in order})

# Packet Tracer Full Implementation Plan — DDC Campus Network

**Course:** CMPE 310 — Computer Networks and Security  
**Source:** `CNS Project Implementation.md` (team `.pkt` build)  
**Client:** DDC Corporate Campus (3-floor, 50+ users)

Use this document as the master CLI and Packet Tracer GUI guide. Paste each block in order. Full configs also live in `configs/` and `docs/`.

---

## Team task order

| Order | Task | Owner | Depends on |
|-------|------|-------|------------|
| 0 | Physical links + transit L3 | Joshua | — |
| 1 | VLANs, trunks, access ports, STP, EtherChannel | Juan Carlos Gan | Phase 0 |
| 2 | HSRP, SVIs, MGMT IPs, DHCP relay | Daniel Cosare / Joshua | Phase 1 |
| 3 | OSPF + Edge-R1 + Internet | Earl Clyde | Phase 2 |
| 4 | Servers, DHCP pools, DNS/WEB/MAIL/FTP | David Bato-bato | Phase 2 |
| 5 | WiFi, SSH, port security, ACLs | Aidan Tiu | Phase 3–4 |

---

## Phase 0 — Physical baseline and transit links

**Objective:** Place devices, cable per port map, bring up Edge ↔ Core routed backbone.

### 0.1 Physical wiring

| Link | Cable | Notes |
|------|-------|-------|
| Edge-R1 Gi0/0 | Serial or Copper to ISP/Cloud | WAN |
| Edge-R1 Gi0/1 | Copper to CORE-SW1 Gi0/1 | Transit 10.0.0.0/30 |
| Edge-R1 Gi0/2 | Copper to CORE-SW2 Gi0/1 | Transit 10.0.0.4/30 |
| CORE-SW1 Fa0/1–2 | Crossover to CORE-SW2 Fa0/1–2 | EtherChannel Po1 |
| CORE-SW1 Fa0/3–6 | Trunk to access switches Gig0/1 | Per port map |
| CORE-SW2 Fa0/3–6 | Trunk to access switches Gig0/2 | Redundant uplinks |
| AP-Ground | ADMIN-SW1 Fa0/10 | VLAN 40 |
| AP-Lab-01 | LAB-SW1 (assign port VLAN 30) | VLAN 30 |

### 0.2 Transit IP plan

| Device | Interface | IP | Mask |
|--------|-----------|-----|------|
| Edge-R1 | Gi0/1 | 10.0.0.1 | 255.255.255.252 |
| CORE-SW1 | Gi0/1 | 10.0.0.2 | 255.255.255.252 |
| Edge-R1 | Gi0/2 | 10.0.0.5 | 255.255.255.252 |
| CORE-SW2 | Gi0/1 | 10.0.0.6 | 255.255.255.252 |

### 0.3 Edge-R1 — initial transit (CLI)

```
enable
configure terminal
hostname Edge-R1
no ip domain-lookup

interface GigabitEthernet0/1
 description Link to CORE-SW1
 ip address 10.0.0.1 255.255.255.252
 no shutdown

interface GigabitEthernet0/2
 description Link to CORE-SW2
 ip address 10.0.0.5 255.255.255.252
 no shutdown

end
write memory
```

### 0.4 CORE-SW1 and CORE-SW2 — routed uplinks to Edge

**On CORE-SW1:**

```
enable
configure terminal
interface GigabitEthernet0/1
 no switchport
 ip address 10.0.0.2 255.255.255.252
 no shutdown
end
```

**On CORE-SW2:**

```
enable
configure terminal
interface GigabitEthernet0/1
 no switchport
 ip address 10.0.0.6 255.255.255.252
 no shutdown
end
```

### 0.5 Phase 0 verification

```
ping 10.0.0.1    ! from CORE-SW1
ping 10.0.0.5    ! from CORE-SW2
show ip interface brief
```

---

## Phase 1 — VLANs, trunks, EtherChannel, access ports, STP

### 1.1 VLAN database — all 6 switches

Run on **CORE-SW1, CORE-SW2, ADMIN-SW1, OFFICE-SW1, LAB-SW1, SERVER-SW1:**

```
enable
configure terminal
vlan 10
 name ADMIN
vlan 20
 name OFFICE
vlan 30
 name LAB
vlan 40
 name GUEST
vlan 50
 name SERVERS
vlan 99
 name MGMT
end
```

### 1.2 EtherChannel — CORE-SW1 and CORE-SW2

```
enable
configure terminal
interface range FastEthernet0/1 - 2
 channel-group 1 mode active
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 99
end
```

### 1.3 Core trunks to access layer — both cores

```
enable
configure terminal
interface range FastEthernet0/3 - 6
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,30,40,50,99
end
```

### 1.4 Access switch uplinks — all 4 access switches

```
enable
configure terminal
interface range GigabitEthernet0/1 - 2
 switchport mode trunk
 switchport trunk native vlan 99
end
```

### 1.5 STP root bridge

**CORE-SW1:**

```
spanning-tree vlan 10,20,30,40,50,99 root primary
```

**CORE-SW2:**

```
spanning-tree vlan 10,20,30,40,50,99 root secondary
```

### 1.6 Access port assignments

**ADMIN-SW1** (corrected per port map — AP-Ground on Fa0/10 is VLAN 40):

```
enable
configure terminal
interface FastEthernet0/1
 description SRV-ADMIN
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface range FastEthernet0/2 - 9
 description ADMIN PCs and Printer
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface FastEthernet0/10
 description AP-Ground (VLAN 40 GUEST)
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
end
```

**OFFICE-SW1:**

```
enable
configure terminal
interface FastEthernet0/1
 description NetAdmin-PC
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface range FastEthernet0/2 - 24
 description Staff PCs and Office Printer
 switchport mode access
 switchport access vlan 20
 spanning-tree portfast
end
```

**LAB-SW1:**

```
enable
configure terminal
interface range FastEthernet0/1 - 10
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
end
```

**SERVER-SW1:**

```
enable
configure terminal
interface range FastEthernet0/1 - 10
 switchport mode access
 switchport access vlan 50
 spanning-tree portfast
end
```

### 1.7 Phase 1 verification

```
show etherchannel summary          ! expect Po1(SU) LACP on both cores
show interfaces trunk              ! Po1, Fa0/3-6 trunking, native 99
show spanning-tree summary         ! CORE-SW1 = root for all VLANs
show vlan brief
```

---

## Phase 2 — HSRP, SVIs, management IPs, DHCP relay

**Prerequisite:** `ip routing` on both core switches.

### 2.1 Enable routing — both cores

```
enable
configure terminal
ip routing
end
```

### 2.2 HSRP — CORE-SW1 (Active, priority 110, preempt)

```
enable
configure terminal
interface Vlan10
 ip address 192.168.10.2 255.255.255.0
 standby 10 ip 192.168.10.1
 standby 10 priority 110
 standby 10 preempt
 no shutdown
interface Vlan20
 ip address 192.168.20.2 255.255.255.0
 standby 20 ip 192.168.20.1
 standby 20 priority 110
 standby 20 preempt
 no shutdown
interface Vlan30
 ip address 192.168.30.2 255.255.255.0
 standby 30 ip 192.168.30.1
 standby 30 priority 110
 standby 30 preempt
 no shutdown
interface Vlan40
 ip address 192.168.40.2 255.255.255.0
 standby 40 ip 192.168.40.1
 standby 40 priority 110
 standby 40 preempt
 no shutdown
interface Vlan50
 ip address 192.168.50.2 255.255.255.0
 standby 50 ip 192.168.50.1
 standby 50 priority 110
 standby 50 preempt
 no shutdown
interface Vlan99
 ip address 192.168.99.2 255.255.255.0
 standby 99 ip 192.168.99.1
 standby 99 priority 110
 standby 99 preempt
 no shutdown
end
```

### 2.3 HSRP — CORE-SW2 (Standby, default priority 100)

```
enable
configure terminal
interface Vlan10
 ip address 192.168.10.3 255.255.255.0
 standby 10 ip 192.168.10.1
 no shutdown
interface Vlan20
 ip address 192.168.20.3 255.255.255.0
 standby 20 ip 192.168.20.1
 no shutdown
interface Vlan30
 ip address 192.168.30.3 255.255.255.0
 standby 30 ip 192.168.30.1
 no shutdown
interface Vlan40
 ip address 192.168.40.3 255.255.255.0
 standby 40 ip 192.168.40.1
 no shutdown
interface Vlan50
 ip address 192.168.50.3 255.255.255.0
 standby 50 ip 192.168.50.1
 no shutdown
interface Vlan99
 ip address 192.168.99.3 255.255.255.0
 standby 99 ip 192.168.99.1
 no shutdown
end
```

> **Fix typo if pasting:** VLAN 30 standby on CORE-SW2 must use `192.168.30.1`, not `.10.1`.

### 2.4 DHCP relay (ip helper-address) — both cores

```
enable
configure terminal
interface Vlan10
 ip helper-address 192.168.50.15
interface Vlan20
 ip helper-address 192.168.50.15
interface Vlan30
 ip helper-address 192.168.50.15
interface Vlan40
 ip helper-address 192.168.50.15
end
```

### 2.5 Access switch management (Vlan 99)

| Switch | Management IP | Default gateway |
|--------|---------------|-----------------|
| ADMIN-SW1 | 192.168.99.4 | 192.168.99.1 |
| OFFICE-SW1 | 192.168.99.5 | 192.168.99.1 |
| LAB-SW1 | 192.168.99.6 | 192.168.99.1 |
| SERVER-SW1 | 192.168.99.7 | 192.168.99.1 |

**Example — ADMIN-SW1:**

```
enable
configure terminal
interface Vlan99
 ip address 192.168.99.4 255.255.255.0
 no shutdown
exit
ip default-gateway 192.168.99.1
end
```

Repeat with `.5`, `.6`, `.7` on the other access switches.

### 2.6 Phase 2 verification

```
show standby brief               ! CORE-SW1 Active all VLANs; VIP .1
show ip interface brief
ping 192.168.10.1                ! from Boss-PC
ping 192.168.99.4                ! from NetAdmin-PC (inter-VLAN to MGMT)
```

---

## Phase 3 — OSPF, default route, Internet

### 3.1 OSPF — CORE-SW1

```
enable
configure terminal
router ospf 1
 router-id 1.1.1.1
 network 10.0.0.0 0.0.0.3 area 0
 network 192.168.0.0 0.0.255.255 area 0
 passive-interface default
 no passive-interface GigabitEthernet0/1
end
```

### 3.2 OSPF — CORE-SW2

```
enable
configure terminal
router ospf 1
 router-id 2.2.2.2
 network 10.0.0.4 0.0.0.3 area 0
 network 192.168.0.0 0.0.255.255 area 0
 passive-interface default
 no passive-interface GigabitEthernet0/1
end
```

### 3.3 Edge-R1 — default route + OSPF + NAT

```
enable
configure terminal
ip route 0.0.0.0 0.0.0.0 GigabitEthernet0/0

router ospf 1
 router-id 3.3.3.3
 network 10.0.0.0 0.0.0.3 area 0
 network 10.0.0.4 0.0.0.3 area 0
 default-information originate

! NAT/PAT — adjust ACL and outside interface to match your WAN setup
access-list 1 permit 192.168.0.0 0.0.255.255
interface GigabitEthernet0/0
 ip nat outside
interface GigabitEthernet0/1
 ip nat inside
interface GigabitEthernet0/2
 ip nat inside
ip nat inside source list 1 interface GigabitEthernet0/0 overload
end
write memory
```

See `configs/Edge-R1.txt` for the full router config.

### 3.4 Phase 3 verification

```
show ip ospf neighbor          ! Edge-R1: both cores FULL
show ip route                  ! Core-SW1: O*E2 0.0.0.0/0 via 10.0.0.1
ping 10.0.0.1                  ! from Boss-PC
ping 8.8.8.8                   ! from Boss-PC (Internet)
```

---

## Phase 4 — Server farm, DHCP, application services

### 4.1 Server static IPs (Desktop → IP Configuration)

| Server | IP | Gateway | DNS |
|--------|-----|---------|-----|
| SRV-DNS | 192.168.50.10 | 192.168.50.1 | 127.0.0.1 |
| SRV-WEB | 192.168.50.11 | 192.168.50.1 | 192.168.50.10 |
| SRV-MAIL | 192.168.50.12 | 192.168.50.1 | 192.168.50.10 |
| SRV-FILE | 192.168.50.13 | 192.168.50.1 | 192.168.50.10 |
| SRV-AAA | 192.168.50.14 | 192.168.50.1 | 192.168.50.10 |
| SRV-DHCP | 192.168.50.15 | 192.168.50.1 | 192.168.50.10 |

### 4.2 DHCP pools — SRV-DHCP → Services → DHCP → ON

| Pool | Gateway | Start IP | Users | DNS |
|------|---------|----------|-------|-----|
| ADMIN_POOL | 192.168.10.1 | 192.168.10.21 | 234 | 192.168.50.10 |
| OFFICE_POOL | 192.168.20.1 | 192.168.20.11 | 244 | 192.168.50.10 |
| LAB_POOL | 192.168.30.1 | 192.168.30.11 | 244 | 192.168.50.10 |
| GUEST_POOL | 192.168.40.1 | 192.168.40.6 | 249 | 192.168.50.10 |

### 4.3 SRV-DNS — A records (Services → DNS → ON)

| Name | Address |
|------|---------|
| www.ddc.com | 192.168.50.11 |
| mail.ddc.com | 192.168.50.12 |
| ftp.ddc.com | 192.168.50.13 |
| files.ddc.com | 192.168.50.13 |

### 4.4 SRV-WEB — Services → HTTP/HTTPS ON

Edit `index.html`: *"Welcome to DDC Network"*

### 4.5 SRV-MAIL — Services → EMAIL

- Domain: `ddc.com`
- Users: `boss` / `cisco`, `admin` / `cisco`

### 4.6 SRV-FILE — Services → FTP ON

- User: `staff` / `cisco` (Read, Write, Delete, Rename, List)

### 4.7 Phase 4 verification

| Test | Expected |
|------|----------|
| Boss-PC → DHCP | Receives 192.168.10.21+ |
| Staff-PC-01 → DHCP | Receives 192.168.20.11+ |
| Boss-PC → `ping www.ddc.com` | Success |
| Browser → `http://www.ddc.com` | DDC welcome page |

---

## Phase 5 — Wireless, hardening, port security, ACLs

### 5.1 Wireless SSIDs

| AP | Switch port | VLAN | SSID | Passphrase |
|----|-------------|------|------|------------|
| AP-Ground | ADMIN-SW1 Fa0/10 | 40 | DDC_GUEST | Guest2026! |
| AP-Lab-01 | LAB-SW1 (access port VLAN 30) | 30 | DDC_LAB | Lab2026! |

Configure WPA2-PSK on each AP-PT in Packet Tracer GUI.

### 5.2 SSH hardening — all 6 switches + Edge-R1

```
enable
configure terminal
enable secret Cisco789!
ip domain-name ddc.com
crypto key generate rsa
! Enter 1024 when prompted
username netadmin privilege 15 secret Cisco789
username admin privilege 15 secret AdminPass123
line vty 0 15
 transport input ssh
 login local
exit
end
write memory
```

**Verify from NetAdmin-PC:**

```
ssh -l netadmin 192.168.99.4
```

### 5.3 Port security — access switches (user ports)

```
enable
configure terminal
interface range FastEthernet0/1 - 24
 switchport port-security
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security mac-address sticky
end
write memory
```

Run on ADMIN-SW1, OFFICE-SW1, LAB-SW1 (not SERVER-SW1 server ports unless required).

### 5.4 Guest firewall ACL — CORE-SW1

```
enable
configure terminal
ip access-list extended GUEST_FIREWALL
 permit udp 192.168.40.0 0.0.0.255 host 192.168.50.15 eq bootps
 permit udp 192.168.40.0 0.0.0.255 host 192.168.50.10 eq domain
 deny ip 192.168.40.0 0.0.0.255 192.168.10.0 0.0.0.255
 deny ip 192.168.40.0 0.0.0.255 192.168.50.0 0.0.0.255
 permit ip any any
interface Vlan40
 ip access-group GUEST_FIREWALL in
end
write memory
```

### 5.5 Admin protection ACL — CORE-SW1

```
enable
configure terminal
ip access-list extended ADMIN_PROTECTION
 permit tcp host 192.168.10.15 any eq 22
 permit ip 192.168.10.0 0.0.0.255 192.168.50.0 0.0.0.255
 permit ip 192.168.10.0 0.0.0.255 any
 deny ip any 192.168.10.0 0.0.0.255
 permit ip any any
interface Vlan10
 ip access-group ADMIN_PROTECTION in
end
write memory
```

> NetAdmin-PC static IP must be **192.168.10.15** for SSH ACL to match.

### 5.6 Final validation matrix

| Source | Command / Action | Expected |
|--------|------------------|----------|
| Boss-PC (V10) | `ping www.ddc.com` | Success |
| Office-PC (V20) | `ping 8.8.8.8` | Success |
| Guest-Laptop (V40) | `ping 8.8.8.8` | Success |
| Guest-Laptop (V40) | `ping 192.168.10.11` | **Failed** (ACL) |
| NetAdmin-PC | `ssh -l netadmin 192.168.99.4` | Success |
| Office-PC | `ping 192.168.10.15` | **Failed** (admin protection) |
| Guest on DDC_GUEST | DHCP | 192.168.40.x |
| Lab laptop on DDC_LAB | `ping 192.168.50.10` | Success |

---

## Redundancy tests (document for IMRAD Results)

### HSRP failover

```
! On CORE-SW1
interface Vlan10
 shutdown
! From Boss-PC: ping 192.168.10.1 -t
! Expect 1–3 drops, then CORE-SW2 Active
```

### EtherChannel member failure

```
! On CORE-SW1
interface FastEthernet0/1
 shutdown
show etherchannel summary    ! Po1 still SU via Fa0/2
```

---

## Related project files

| File | Contents |
|------|----------|
| `CNS Project Implementation.md` | Raw team log with verification output |
| `docs/Port-Map.md` | Port assignments |
| `docs/IP-Addressing-Scheme.md` | VLAN and endpoint tables |
| `docs/DHCP-Pools.md` | DHCP scope reference |
| `docs/Verification-Checklist.md` | All show commands |
| `configs/*.txt` | Full device configs |
| `configs/Edge-R1.txt` | Edge router (OSPF + NAT) |

---

## Requirements checklist (from project rubric)

| # | Requirement | Phase |
|---|-------------|-------|
| 1 | `.pkt` file + device naming | 0 |
| 2 | Core–Distribution–Access design | 0–1 |
| 3 | Floor plan + cabling | 0 |
| 4 | IP addressing documented | 4 |
| 5 | VLANs + trunks + port security | 1, 5 |
| 6 | Inter-VLAN + OSPF | 2–3 |
| 7 | Wireless SSIDs + WPA2 | 5 |
| 8 | ACLs + guest isolation + SSH | 5 |
| 9 | HSRP + EtherChannel + STP | 1–2 |
| 10 | QoS | Future / optional |
| 11 | DHCP + DNS + servers | 4 |
| 12 | Testing + screenshots | All |
| 13 | BOM | Manuscript §2.1 |
| 14 | Documentation | `manuscript/` folder |

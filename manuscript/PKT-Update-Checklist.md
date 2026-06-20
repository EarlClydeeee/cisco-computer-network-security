# Packet Tracer Update Checklist — DDC Campus Network

Use this list when updating your `.pkt` file. Work top to bottom. Reference: `Packet-Tracer-Implementation-Plan.md`, `docs/Verification-Checklist.md`.

**Legend:** `[x]` done per team log · `[ ]` still needed · `[!]` fix conflict

---

## Status summary

| Phase | Topic | Status |
|-------|-------|--------|
| 0 | Physical + transit links | `[x]` Done |
| 1 | VLANs, trunks, EtherChannel, STP | `[x]` Done |
| 2 | HSRP, SVIs, inter-VLAN | `[x]` Done |
| 2 | DHCP relay + access MGMT IPs | `[ ]` Verify |
| 3 | OSPF + Internet | `[x]` Done (confirm NAT) |
| 4 | Servers + DHCP + DNS/WEB/MAIL/FTP | `[ ]` Complete |
| 5 | WiFi, SSH, port security, ACLs | `[ ]` Complete |
| — | Validation screenshots | `[ ]` Capture all 12 tests |

---

## 1. Do not break (already working)

- [x] EtherChannel `Po1(SU)` between CORE-SW1 and CORE-SW2
- [x] CORE-SW1 STP root for VLANs 10, 20, 30, 40, 50, 99
- [x] HSRP Active on CORE-SW1, Standby on CORE-SW2 (all VLANs, VIP `.1`)
- [x] Inter-VLAN routing (Boss-PC ↔ other VLANs)
- [x] OSPF neighbors FULL on Edge-R1
- [x] `ping 8.8.8.8` from internal PC

---

## 2. Must fix (conflicts)

### 2.1 AP-Ground port — ADMIN-SW1 Fa0/10

`show vlan brief` showed Fa0/10 in VLAN 10. Must be VLAN 40.

```
interface FastEthernet0/10
 description AP-Ground (DDC_GUEST)
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
```

- [ ] Fa0/10 in VLAN 40
- [ ] AP-Ground connected to Fa0/10

### 2.2 NetAdmin-PC IP (required for ACL)

Phase 5 `ADMIN_PROTECTION` allows SSH from **192.168.10.15** only.

| Setting | Value |
|---------|-------|
| Device | NetAdmin-PC (OFFICE-SW1 Fa0/1) |
| VLAN | 10 |
| IP | **192.168.10.15** |
| Gateway | 192.168.10.1 |
| DNS | 192.168.50.10 |

- [ ] NetAdmin-PC set to 192.168.10.15

### 2.3 Server IP scheme (use this table only)

| Server | IP | Gateway | DNS |
|--------|-----|---------|-----|
| SRV-DNS | 192.168.50.10 | 192.168.50.1 | 127.0.0.1 |
| SRV-WEB | 192.168.50.11 | 192.168.50.1 | 192.168.50.10 |
| SRV-MAIL | 192.168.50.12 | 192.168.50.1 | 192.168.50.10 |
| SRV-FILE | 192.168.50.13 | 192.168.50.1 | 192.168.50.10 |
| SRV-AAA | 192.168.50.14 | 192.168.50.1 | 192.168.50.10 |
| SRV-DHCP | 192.168.50.15 | 192.168.50.1 | 192.168.50.10 |

- [ ] All six servers match table
- [ ] DNS A-records updated to match

### 2.4 Core Gi0/1 — routed uplink to Edge-R1

```
! CORE-SW1
interface GigabitEthernet0/1
 no switchport
 ip address 10.0.0.2 255.255.255.252
 no shutdown

! CORE-SW2
interface GigabitEthernet0/1
 no switchport
 ip address 10.0.0.6 255.255.255.252
 no shutdown
```

| Device | Interface | IP |
|--------|-----------|-----|
| Edge-R1 | Gi0/1 | 10.0.0.1/30 |
| Edge-R1 | Gi0/2 | 10.0.0.5/30 |
| CORE-SW1 | Gi0/1 | 10.0.0.2/30 |
| CORE-SW2 | Gi0/1 | 10.0.0.6/30 |

- [ ] Gi0/1 is routed (not trunk) on both cores
- [ ] Transit pings work Edge ↔ cores

---

## 3. Must add — Phase 2 (DHCP relay + MGMT)

### 3.1 ip helper-address — both cores

```
interface Vlan10
 ip helper-address 192.168.50.15
interface Vlan20
 ip helper-address 192.168.50.15
interface Vlan30
 ip helper-address 192.168.50.15
interface Vlan40
 ip helper-address 192.168.50.15
```

- [ ] Helper on CORE-SW1 VLANs 10, 20, 30, 40
- [ ] Helper on CORE-SW2 VLANs 10, 20, 30, 40

### 3.2 Access switch management (Vlan 99)

| Switch | IP | Default gateway |
|--------|-----|-----------------|
| ADMIN-SW1 | 192.168.99.4 | 192.168.99.1 |
| OFFICE-SW1 | 192.168.99.5 | 192.168.99.1 |
| LAB-SW1 | 192.168.99.6 | 192.168.99.1 |
| SERVER-SW1 | 192.168.99.7 | 192.168.99.1 |

- [ ] All four access switches have Vlan99 IP + `ip default-gateway 192.168.99.1`

---

## 4. Must add — Phase 3 (Edge-R1 NAT)

If Internet ping fails, apply from `configs/Edge-R1.txt`:

```
ip route 0.0.0.0 0.0.0.0 GigabitEthernet0/0

router ospf 1
 default-information originate

access-list 1 permit 192.168.0.0 0.0.255.255
interface GigabitEthernet0/0
 ip nat outside
interface GigabitEthernet0/1
 ip nat inside
interface GigabitEthernet0/2
 ip nat inside
ip nat inside source list 1 interface GigabitEthernet0/0 overload
```

- [ ] Default route on Edge-R1
- [ ] NAT/PAT configured
- [ ] `show ip ospf neighbor` — 2 FULL neighbors
- [ ] Boss-PC pings 8.8.8.8

---

## 5. Must add — Phase 4 (services)

### 5.1 DHCP pools — SRV-DHCP → Services → DHCP → ON

| Pool | Gateway | Start IP | Users | DNS |
|------|---------|----------|-------|-----|
| ADMIN_POOL | 192.168.10.1 | 192.168.10.21 | 234 | 192.168.50.10 |
| OFFICE_POOL | 192.168.20.1 | 192.168.20.11 | 244 | 192.168.50.10 |
| LAB_POOL | 192.168.30.1 | 192.168.30.11 | 244 | 192.168.50.10 |
| GUEST_POOL | 192.168.40.1 | 192.168.40.6 | 249 | 192.168.50.10 |

- [ ] DHCP service ON
- [ ] All four pools created

### 5.2 DNS — SRV-DNS → Services → DNS → ON

| Name | Address |
|------|---------|
| www.ddc.com | 192.168.50.11 |
| mail.ddc.com | 192.168.50.12 |
| ftp.ddc.com | 192.168.50.13 |
| files.ddc.com | 192.168.50.13 |

- [ ] DNS ON with A-records

### 5.3 Other services

| Server | Service | Action |
|--------|---------|--------|
| SRV-WEB | HTTP/HTTPS | ON — edit index.html ("Welcome to DDC Network") |
| SRV-MAIL | EMAIL | Domain `ddc.com`, users `boss`/`admin` (password: cisco) |
| SRV-FILE | FTP | ON — user `staff` / cisco |

- [ ] WEB page loads from Boss-PC browser
- [ ] MAIL configured
- [ ] FTP configured

---

## 6. Must add — Phase 5 (security + wireless)

### 6.1 Wireless

| AP | Switch port | VLAN | SSID | Password |
|----|-------------|------|------|----------|
| AP-Ground | ADMIN-SW1 Fa0/10 | 40 | DDC_GUEST | Guest2026! |
| AP-Lab-01 | LAB-SW1 (access port) | 30 | DDC_LAB | Lab2026! |

- [ ] WPA2-PSK on both APs
- [ ] Guest laptop gets 192.168.40.x on DDC_GUEST
- [ ] Lab laptop gets 192.168.30.x on DDC_LAB

### 6.2 SSH hardening — all 6 switches + Edge-R1

```
enable secret Cisco789!
ip domain-name ddc.com
crypto key generate rsa
! Enter 1024 when prompted
username netadmin privilege 15 secret Cisco789
username admin privilege 15 secret AdminPass123
line vty 0 15
 transport input ssh
 login local
end
write memory
```

- [ ] SSH on all 7 devices
- [ ] Telnet disabled (`transport input ssh` only)

### 6.3 Port security — ADMIN-SW1, OFFICE-SW1, LAB-SW1

```
interface range FastEthernet0/1 - 24
 switchport port-security
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security mac-address sticky
```

- [ ] Port security on user ports (access switches)

### 6.4 ACLs — CORE-SW1

**Guest firewall (Vlan40):**

```
ip access-list extended GUEST_FIREWALL
 permit udp 192.168.40.0 0.0.0.255 host 192.168.50.15 eq bootps
 permit udp 192.168.40.0 0.0.0.255 host 192.168.50.10 eq domain
 deny ip 192.168.40.0 0.0.0.255 192.168.10.0 0.0.0.255
 deny ip 192.168.40.0 0.0.0.255 192.168.50.0 0.0.0.255
 permit ip any any
interface Vlan40
 ip access-group GUEST_FIREWALL in
```

**Admin protection (Vlan10):**

```
ip access-list extended ADMIN_PROTECTION
 permit tcp host 192.168.10.15 any eq 22
 permit ip 192.168.10.0 0.0.0.255 192.168.50.0 0.0.0.255
 permit ip 192.168.10.0 0.0.0.255 any
 deny ip any 192.168.10.0 0.0.0.255
 permit ip any any
interface Vlan10
 ip access-group ADMIN_PROTECTION in
```

- [ ] GUEST_FIREWALL applied inbound on Vlan40
- [ ] ADMIN_PROTECTION applied inbound on Vlan10

---

## 7. Validation tests (run + screenshot)

Check each test. Save CLI/browser output for IMRAD §3.

| # | Source | Action | Expected | Done | Screenshot |
|---|--------|--------|----------|------|------------|
| 1 | Boss-PC | `ping www.ddc.com` | Success | [ ] | [ ] |
| 2 | Office-PC | `ping 8.8.8.8` | Success | [ ] | [ ] |
| 3 | Guest-Laptop | `ping 8.8.8.8` | Success | [ ] | [ ] |
| 4 | Guest-Laptop | `ping 192.168.10.11` | **Fail** | [ ] | [ ] |
| 5 | NetAdmin-PC | `ssh -l netadmin 192.168.99.4` | Success | [ ] | [ ] |
| 6 | Office-PC | `ping 192.168.10.15` | **Fail** | [ ] | [ ] |
| 7 | Boss-PC | Switch to DHCP | Gets 192.168.10.21 | [ ] | [ ] |
| 8 | Staff-PC-01 | Switch to DHCP | Gets 192.168.20.11 | [ ] | [ ] |
| 9 | Boss-PC | `ping 192.168.50.11` (SRV-WEB) | Success | [ ] | [ ] |
| 10 | Boss-PC | Browser → `http://www.ddc.com` | Page loads | [ ] | [ ] |
| 11 | Lab laptop | `ping 192.168.50.10` (DNS) | Success | [ ] | [ ] |
| 12 | CORE-SW1 | `show access-lists` after test #4 | Deny counters ↑ | [ ] | [ ] |

### Redundancy tests

| # | Action | Expected | Done | Screenshot |
|---|--------|----------|------|------------|
| 13 | CORE-SW1: `int vlan 10` → `shutdown` | HSRP failover, ping .1 recovers | [ ] | [ ] |
| 14 | CORE-SW1: `int fa0/1` → `shutdown` | Po1 stays SU | [ ] | [ ] |

### Show commands to capture

```
show standby brief
show ip ospf neighbor
show etherchannel summary
show access-lists
show port-security
```

- [ ] Figure 4: ACL counter / syslog dashboard captured

---

## 8. Rubric gaps (optional but recommended)

| Item | Action | Done |
|------|--------|------|
| Device naming/labels | Label all devices in Physical View | [ ] |
| Unused ports | Shutdown Fa0/7–24 on cores | [ ] |
| QoS | Basic MQC on core uplinks, or document as limitation | [ ] |
| RADIUS | SRV-AAA → optional for full marks | [ ] |
| Save file | Export final `.pkt` to project Drive | [ ] |

---

## 9. Suggested work order

1. Fix AP-Ground Fa0/10 → VLAN 40
2. Set NetAdmin-PC → 192.168.10.15
3. Align server IPs + DNS A-records
4. Confirm ip helper-address + DHCP pools
5. Apply SSH, port security, ACLs
6. Configure DDC_GUEST and DDC_LAB SSIDs
7. Run tests §7 and screenshot everything
8. Save `.pkt`

---

## Related files

| File | Purpose |
|------|---------|
| `Packet-Tracer-Implementation-Plan.md` | Full phase CLI commands |
| `CNS-Project-Implementation.md` | Team log with past verification output |
| `docs/Verification-Checklist.md` | Show-command reference |
| `docs/DHCP-Pools.md` | DHCP scope details |
| `docs/Transit-Addressing.md` | Edge ↔ core /30 table |
| `configs/Edge-R1.txt` | Full edge router config |

---

*Last updated: June 2026 — CMPE 310 CNS Project*

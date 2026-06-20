# Verification Checklist — DDC Campus Network (Phases 0–5)

Run after each phase. Capture CLI output and PC ping results for IMRAD §3 Results.

---

## Phase 0 — Physical + transit backbone

```
show ip interface brief          ! Edge-R1, CORE-SW1, CORE-SW2
ping 10.0.0.1                    ! from CORE-SW1
ping 10.0.0.5                    ! from CORE-SW2
ping 10.0.0.2                    ! from Edge-R1
ping 10.0.0.6                    ! from Edge-R1
```

**Expected:** Edge ↔ both cores reachable on /30 transit links.

---

## Phase 1 — VLANs, trunks, EtherChannel, STP

```
show vlan brief
show interfaces trunk
show spanning-tree summary
show spanning-tree vlan 10
show etherchannel summary          ! core switches only
show mac address-table
```

| Check | CORE-SW1 | CORE-SW2 | Access |
|-------|----------|----------|--------|
| VLANs 10,20,30,40,50,99 | Yes | Yes | Yes |
| Po1 state | SU (LACP) | SU (LACP) | N/A |
| Root bridge | Primary | Secondary | N/A |
| Trunk native VLAN | 99 | 99 | 99 |
| ADMIN-SW1 Fa0/10 | VLAN 40 (AP-Ground) | — | — |

---

## Phase 2 — HSRP, SVIs, MGMT, DHCP relay

```
show ip interface brief
show standby brief
ping 192.168.10.1                ! Boss-PC gateway
ping 192.168.99.4                ! NetAdmin-PC → ADMIN-SW1 mgmt
ping 192.168.99.7                ! NetAdmin-PC → SERVER-SW1 mgmt
```

| VLAN | HSRP VIP | Active | Standby |
|------|----------|--------|---------|
| 10–50, 99 | 192.168.x.1 | CORE-SW1 (110) | CORE-SW2 (100) |

**DHCP relay check (after Phase 4 server config):**

```
show running-config interface vlan 10   ! ip helper-address 192.168.50.15
```

---

## Phase 3 — OSPF + Internet

```
show ip ospf neighbor              ! Edge-R1: 2 FULL neighbors
show ip route                      ! O*E2 0.0.0.0/0 on cores
show ip route ospf                 ! on Edge-R1
ping 10.0.0.1                      ! Boss-PC → Edge
ping 8.8.8.8                       ! Boss-PC → Internet
```

---

## Phase 4 — Servers + DHCP + DNS/WEB

### PC tests

```
ipconfig /renew                  ! Office-PC → expect 192.168.20.11+
ping 192.168.50.10               ! DNS server
ping www.ddc.com                 ! DNS resolution
```

### Browser

- `http://www.ddc.com` → DDC welcome page

### DHCP pool spot check

| PC | VLAN | Expected lease |
|----|------|----------------|
| Boss-PC | 10 | 192.168.10.21 |
| Staff-PC-01 | 20 | 192.168.20.11 |
| Guest-Laptop | 40 | 192.168.40.6+ |

---

## Phase 5 — Security + wireless

```
show access-lists
show ip access-lists GUEST_FIREWALL
show ip access-lists ADMIN_PROTECTION
show port-security
show users
ssh -l netadmin 192.168.99.4      ! from NetAdmin-PC only
```

### Security test matrix

| Source | Destination | Expected |
|--------|-------------|----------|
| Guest-Laptop | 8.8.8.8 | Success |
| Guest-Laptop | 192.168.10.11 (Boss-PC) | **Fail** |
| Office-PC | 192.168.10.15 (NetAdmin) | **Fail** |
| NetAdmin-PC | SSH 192.168.99.4 | Success |
| Office-PC | SSH 192.168.99.4 | **Fail** |
| Boss-PC | www.ddc.com | Success |

### Wireless

- DDC_GUEST → VLAN 40, DHCP 192.168.40.x
- DDC_LAB → VLAN 30, ping SRV-DNS 192.168.50.10

---

## Redundancy tests (IMRAD metrics)

### HSRP failover

1. CORE-SW1: `interface vlan 10` → `shutdown`
2. Boss-PC: `ping 192.168.10.1 -t`
3. Record seconds to recovery (< 5 s target)
4. CORE-SW2: `show standby brief` → Active

### EtherChannel failover

1. CORE-SW1: `interface fa0/1` → `shutdown`
2. `show etherchannel summary` → Po1 still SU

---

## Metrics for manuscript Table 5–6

| Metric | How to measure |
|--------|----------------|
| Inter-VLAN latency | `ping` avg ms Boss-PC → SRV-WEB |
| HSRP failover time | Stopwatch SVI shutdown → ping recovery |
| ACL effectiveness | `show access-lists` deny counters |
| Port security events | `show port-security` violations |
| Internet reachability | ping 8.8.8.8 from each VLAN |
| Ansible time (optional) | Manual CLI vs playbook runtime |

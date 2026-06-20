# IP Addressing Scheme — GlobalTech IT Training Institute (GITTI)

## Table 1 — VLAN and Subnet Plan

| VLAN ID | Name | Network | HSRP Virtual GW | Core-SW1 | Core-SW2 | Usable Hosts |
|---------|------|---------|-----------------|----------|----------|--------------|
| 10 | ADMIN | 192.168.10.0/24 | 192.168.10.1 | 192.168.10.2 | 192.168.10.3 | 254 |
| 20 | OFFICE | 192.168.20.0/24 | 192.168.20.1 | 192.168.20.2 | 192.168.20.3 | 254 |
| 30 | LAB | 192.168.30.0/24 | 192.168.30.1 | 192.168.30.2 | 192.168.30.3 | 254 |
| 40 | GUEST | 192.168.40.0/24 | 192.168.40.1 | 192.168.40.2 | 192.168.40.3 | 254 |
| 50 | SERVERS | 192.168.50.0/24 | 192.168.50.1 | 192.168.50.2 | 192.168.50.3 | 254 |
| 99 | MGMT | 192.168.99.0/24 | 192.168.99.1 | 192.168.99.11 | 192.168.99.12 | 254 |

**Native VLAN:** 99 (MGMT) on all trunks.

## Table 2 — Device Interface Addressing

| Device | Role | Interface | IP Address | VLAN | Description |
|--------|------|-----------|------------|------|-------------|
| CORE-SW1 | Collapsed Core | Vlan10–50,99 | See Table 1 | L3 SVI | HSRP Active |
| CORE-SW2 | Collapsed Core | Vlan10–50,99 | See Table 1 | L3 SVI | HSRP Standby |
| ADMIN-SW1 | Access | Vlan99 | 192.168.99.21 | 99 | Management |
| OFFICE-SW1 | Access | Vlan99 | 192.168.99.22 | 99 | Management |
| LAB-SW1 | Access | Vlan99 | 192.168.99.23 | 99 | Management |
| SERVER-SW1 | Access | Vlan99 | 192.168.99.24 | 99 | Management |

## Table 3 — Endpoint Static Addressing

| Device | Switch | Port | VLAN | IP Address | Default Gateway |
|--------|--------|------|------|------------|-----------------|
| Boss-PC | ADMIN-SW1 | Fa0/2 | 10 | 192.168.10.10 | 192.168.10.1 |
| SRV-ADMIN | ADMIN-SW1 | Fa0/1 | 10 | 192.168.10.15 | 192.168.10.1 |
| NetAdmin-PC | OFFICE-SW1 | Fa0/1 | 10 | 192.168.10.20 | 192.168.10.1 |
| Staff-PC-01 | OFFICE-SW1 | Fa0/2 | 20 | 192.168.20.10 | 192.168.20.1 |
| Instructor-PC | LAB-SW1 | Fa0/1 | 30 | 192.168.30.10 | 192.168.30.1 |
| Lab-PC-01 | LAB-SW1 | Fa0/2 | 30 | 192.168.30.11 | 192.168.30.1 |
| AP-Ground | ADMIN-SW1 | Fa0/10 | 40 | 192.168.40.10 | 192.168.40.1 |
| SRV-DNS | SERVER-SW1 | Fa0/1 | 50 | 192.168.50.10 | 192.168.50.1 |
| SRV-WEB | SERVER-SW1 | Fa0/2 | 50 | 192.168.50.11 | 192.168.50.1 |
| SRV-MAIL | SERVER-SW1 | Fa0/3 | 50 | 192.168.50.12 | 192.168.50.1 |
| SRV-FILE | SERVER-SW1 | Fa0/4 | 50 | 192.168.50.13 | 192.168.50.1 |
| SRV-AAA | SERVER-SW1 | Fa0/5 | 50 | 192.168.50.14 | 192.168.50.1 |
| SRV-DHCP/Syslog | SERVER-SW1 | Fa0/6 | 50 | 192.168.50.15 | 192.168.50.1 |

## Table 4 — Equipment List

| Device | Model (Packet Tracer) | Layer | Qty | Function |
|--------|----------------------|-------|-----|----------|
| CORE-SW1 | Catalyst 3560-24PS | Collapsed Core | 1 | L3 routing, HSRP active, STP root |
| CORE-SW2 | Catalyst 3560-24PS | Collapsed Core | 1 | L3 routing, HSRP standby |
| ADMIN-SW1 | Catalyst 2960-24TT | Access | 1 | Executive/HR endpoints |
| OFFICE-SW1 | Catalyst 2960-24TT | Access | 1 | Staff workstations |
| LAB-SW1 | Catalyst 2960-24TT | Access | 1 | Trainee lab PCs |
| SERVER-SW1 | Catalyst 2960-24TT | Access | 1 | Server farm |

## Physical Link Map

| Source | Interface | Destination | Interface | Type |
|--------|-----------|-------------|-----------|------|
| CORE-SW1 | Fa0/1–2 | CORE-SW2 | Fa0/1–2 | LACP EtherChannel (Po1) |
| CORE-SW1 | Fa0/3 | ADMIN-SW1 | Gig0/1 | 802.1Q Trunk |
| CORE-SW1 | Fa0/4 | OFFICE-SW1 | Gig0/1 | 802.1Q Trunk |
| CORE-SW1 | Fa0/5 | LAB-SW1 | Gig0/1 | 802.1Q Trunk |
| CORE-SW1 | Fa0/6 | SERVER-SW1 | Gig0/1 | 802.1Q Trunk |
| CORE-SW2 | Fa0/3–6 | (same access switches) | Gig0/2 | Redundant 802.1Q Trunk |

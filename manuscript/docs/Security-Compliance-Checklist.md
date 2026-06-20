# Security Compliance Checklist — GITTI

Mapped to CIS Cisco IOS Benchmark, NIST SP 800-53, and ISO/IEC 27001.

## Table — Security Controls vs. Standards

| Control | Implementation | Device(s) | NIST SP 800-53 | ISO 27001 |
|---------|----------------|-----------|----------------|-----------|
| Encrypted management | SSH v2 only, Telnet disabled | All | AC-17, SC-8 | A.9.4.2 |
| Authentication | AAA local, privilege 15 admin | All | IA-2, AC-3 | A.9.4.1 |
| Login rate-limiting | `login block-for 60 attempts 3 within 30` | All | AC-7 | A.9.4.2 |
| Password encryption | `service password-encryption`, `enable secret` | All | IA-5 | A.9.4.3 |
| MOTD banner | Legal warning banner | All | AC-8 | A.9.2.1 |
| VTY access restriction | ACL MGMT-SSH (VLAN 99 + 10 only) | All | AC-17 | A.9.4.1 |
| VLAN segmentation | 6 VLANs by function | All | SC-7 | A.13.1.3 |
| Guest isolation | GUEST-ISOLATION ACL on Vlan40 | Core | SC-7 | A.13.1.1 |
| Least-privilege server access | OFFICE-TO-SERVERS ACL (80/443/53 only) | Core | AC-3 | A.9.1.2 |
| Management VLAN protection | BLOCK-TO-MGMT ACL on Vlan99 | Core | SC-7 | A.13.1.3 |
| Port security | Sticky MAC, max 2, restrict | Access | SC-7 | A.13.1.1 |
| BPDU Guard | Enabled on PortFast access ports | Access | SC-7 | A.13.1.1 |
| DHCP Snooping | Enabled VLANs 10–50, trust uplinks | Access | SC-7 | A.13.1.2 |
| Dynamic ARP Inspection | Enabled VLANs 10–50, trust uplinks | Access | SC-7 | A.13.1.2 |
| Unused port shutdown | Fa0/11–24 shutdown where unused | Access | CM-7 | A.13.1.3 |
| STP root guard (implicit) | Root primary/secondary on cores | Core | SC-7 | A.13.1.1 |
| Syslog centralization | `logging host 192.168.50.15` | Core | AU-2, AU-9 | A.12.4.1 |
| First-hop redundancy | HSRP on all user/server VLANs | Core | CP-9 | A.17.1.2 |

## Pre-Deployment Checklist

- [ ] Change default passwords before lab submission
- [ ] Verify GUEST cannot ping 192.168.50.10
- [ ] Verify OFFICE cannot SSH to 192.168.99.21 from VLAN 20
- [ ] Confirm NetAdmin-PC (VLAN 10) can SSH to all switches
- [ ] Document ACL hit counts after 24-hour simulation
- [ ] Export `show running-config` from all devices for supplementary materials

## Post-Implementation Audit Commands

```
show access-lists
show port-security
show ip dhcp snooping
show ip arp inspection
show login failures
show logging
show standby brief
```

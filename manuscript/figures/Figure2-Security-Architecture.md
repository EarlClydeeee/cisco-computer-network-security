# Figure 2 — Security Architecture (GITTI)

```mermaid
flowchart LR
    subgraph Untrusted["Untrusted Zone"]
        GUEST["GUEST VLAN 40<br/>Visitors / Wi-Fi"]
    end

    subgraph Internal["Internal Zone"]
        ADMIN["ADMIN VLAN 10"]
        OFFICE["OFFICE VLAN 20"]
        LAB["LAB VLAN 30"]
    end

    subgraph Restricted["Restricted Zone"]
        SERVERS["SERVERS VLAN 50"]
        MGMT["MGMT VLAN 99"]
    end

    GUEST -->|"GUEST-ISOLATION ACL<br/>DENY all internal"| Internal
    GUEST -->|"DENY"| Restricted
    OFFICE -->|"OFFICE-TO-SERVERS ACL<br/>Permit 80/443/53 only"| SERVERS
    ADMIN -->|"Full access"| SERVERS
    LAB -->|"Lab policy"| SERVERS
    Internal -->|"BLOCK-TO-MGMT ACL"| MGMT

    subgraph Controls["Security Controls"]
        PS["Port Security<br/>Sticky MAC"]
        DHCP["DHCP Snooping"]
        DAI["Dynamic ARP Inspection"]
        SSH["SSH v2 + VTY ACL"]
        AAA["AAA Local Auth"]
    end

    Controls --- Internal
```

## Compliance Alignment

- **NIST SP 800-53:** SC-7 (boundary protection), AC-17 (remote access), IA-2 (authentication)
- **ISO/IEC 27001:** A.13.1 (network security), A.9.4 (access control)
- **CIS Cisco IOS Benchmark:** Levels 1–2 management and L2 hardening

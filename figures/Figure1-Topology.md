# Figure 1 — Enterprise Network Topology (GITTI)

```mermaid
flowchart TB
    subgraph Core["Collapsed Core Layer"]
        CS1["CORE-SW1<br/>HSRP Active / STP Root<br/>192.168.99.11"]
        CS2["CORE-SW2<br/>HSRP Standby<br/>192.168.99.12"]
        CS1 <-->|"Po1 LACP<br/>Native VLAN 99"| CS2
    end

    subgraph Access["Access Layer"]
        ASW["ADMIN-SW1<br/>VLAN 10, 40<br/>192.168.99.21"]
        OSW["OFFICE-SW1<br/>VLAN 10, 20<br/>192.168.99.22"]
        LSW["LAB-SW1<br/>VLAN 30<br/>192.168.99.23"]
        SSW["SERVER-SW1<br/>VLAN 50<br/>192.168.99.24"]
    end

    CS1 ---|"Fa0/3 Trunk"| ASW
    CS1 ---|"Fa0/4 Trunk"| OSW
    CS1 ---|"Fa0/5 Trunk"| LSW
    CS1 ---|"Fa0/6 Trunk"| SSW
    CS2 ---|"Fa0/3–6 Trunk"| ASW
    CS2 --- OSW
    CS2 --- LSW
    CS2 --- SSW

    ASW --- EP1["Boss-PC<br/>192.168.10.10"]
    ASW --- EP2["AP-Ground<br/>VLAN 40"]
    OSW --- EP3["Staff PCs<br/>VLAN 20"]
    LSW --- EP4["Lab PCs<br/>VLAN 30"]
    SSW --- EP5["SRV-DNS/WEB/MAIL<br/>192.168.50.0/24"]
```

## VLAN Summary

| VLAN | Subnet | Gateway (HSRP) |
|------|--------|----------------|
| 10 ADMIN | 192.168.10.0/24 | 192.168.10.1 |
| 20 OFFICE | 192.168.20.0/24 | 192.168.20.1 |
| 30 LAB | 192.168.30.0/24 | 192.168.30.1 |
| 40 GUEST | 192.168.40.0/24 | 192.168.40.1 |
| 50 SERVERS | 192.168.50.0/24 | 192.168.50.1 |
| 99 MGMT | 192.168.99.0/24 | 192.168.99.1 |

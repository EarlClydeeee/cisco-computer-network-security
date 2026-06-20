# Transit Addressing — Edge-R1 to Core Switches

Point-to-point /30 links between Edge-R1 and the multilayer core switches.

| Device | Interface | IP Address | Connected to |
|--------|-----------|------------|--------------|
| Edge-R1 | Gi0/1 | 10.0.0.1/30 | CORE-SW1 Gi0/1 (10.0.0.2) |
| CORE-SW1 | Gi0/1 | 10.0.0.2/30 | Edge-R1 Gi0/1 |
| Edge-R1 | Gi0/2 | 10.0.0.5/30 | CORE-SW2 Gi0/1 (10.0.0.6) |
| CORE-SW2 | Gi0/1 | 10.0.0.6/30 | Edge-R1 Gi0/2 |

## OSPF advertisements

| Device | router-id | network statements |
|--------|-----------|------------------|
| CORE-SW1 | 1.1.1.1 | `10.0.0.0 0.0.0.3 area 0`, `192.168.0.0 0.0.255.255 area 0` |
| CORE-SW2 | 2.2.2.2 | `10.0.0.4 0.0.0.3 area 0`, `192.168.0.0 0.0.255.255 area 0` |
| Edge-R1 | 3.3.3.3 | `10.0.0.0 0.0.0.3 area 0`, `10.0.0.4 0.0.0.3 area 0`, `default-information originate` |

## Core interface mode

Both core switches use **routed** (not switched) Gi0/1:

```
interface GigabitEthernet0/1
 no switchport
 ip address <transit-ip> 255.255.255.252
 no shutdown
```

## Verification

```
show ip ospf neighbor          ! Edge-R1: 2 neighbors FULL
show ip route ospf             ! Internal routes on Edge-R1
show ip route                  ! Core: O*E2 0.0.0.0/0 via 10.0.0.1
ping 8.8.8.8                   ! from any user VLAN PC
```

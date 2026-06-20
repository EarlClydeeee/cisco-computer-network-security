# DHCP Pool Configuration — DDC Campus

Configure on **SRV-DHCP** (192.168.50.15) → **Services → DHCP → ON**.

Relay: `ip helper-address 192.168.50.15` on CORE-SW1 and CORE-SW2 SVIs for VLANs 10, 20, 30, 40.

## Pools

| Pool Name | VLAN | Default Gateway | Start IP | Max Users | DNS Server |
|-----------|------|-----------------|----------|-----------|------------|
| ADMIN_POOL | 10 | 192.168.10.1 | 192.168.10.21 | 234 | 192.168.50.10 |
| OFFICE_POOL | 20 | 192.168.20.1 | 192.168.20.11 | 244 | 192.168.50.10 |
| LAB_POOL | 30 | 192.168.30.1 | 192.168.30.11 | 244 | 192.168.50.10 |
| GUEST_POOL | 40 | 192.168.40.1 | 192.168.40.6 | 249 | 192.168.50.10 |

## Excluded ranges (static / infrastructure)

| VLAN | Reserved | Purpose |
|------|----------|---------|
| 10 | .1 – .20 | HSRP VIP, core SVIs, Boss-PC, NetAdmin-PC, servers |
| 20 | .1 – .10 | Gateway, core SVIs, infrastructure |
| 30 | .1 – .10 | Gateway, lab equipment |
| 40 | .1 – .5 | Gateway, AP-Ground |
| 50 | All static | Server farm — no DHCP |

## Verification

1. Boss-PC → IP Configuration → **DHCP** → expect **192.168.10.21**
2. Staff-PC-01 → DHCP → expect **192.168.20.11**
3. Guest-Laptop on DDC_GUEST → expect **192.168.40.6+**
4. On SRV-DHCP or core: confirm DORA in simulation event list

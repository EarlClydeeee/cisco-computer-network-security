# Port Map — GlobalTech IT Training Institute (GITTI)

## ADMIN-SW1

| Port | Device | VLAN | Notes |
|------|--------|------|-------|
| Fa0/1 | SRV-ADMIN | 10 | Admin server |
| Fa0/2 | Boss-PC | 10 | Executive |
| Fa0/3 | Receptionist-PC | 10 | Front desk |
| Fa0/4 | HR-PC | 10 | Human resources |
| Fa0/5 | Accounting-PC | 10 | Finance |
| Fa0/6 | Records-PC | 10 | Records office |
| Fa0/7 | Office-Mgr-PC | 10 | Office manager |
| Fa0/8 | Registrar-PC | 10 | Registrar |
| Fa0/9 | Admin-PRT | 10 | Admin printer |
| Fa0/10 | AP-Ground | 40 | Guest Wi-Fi AP |
| Gig0/1 | CORE-SW1 Fa0/3 | Trunk | Primary uplink |
| Gig0/2 | CORE-SW2 Fa0/3 | Trunk | Secondary uplink |

## OFFICE-SW1

| Port | Device | VLAN | Notes |
|------|--------|------|-------|
| Fa0/1 | NetAdmin-PC | 10 | Network admin (ADMIN VLAN) |
| Fa0/2–24 | Staff-PC-01 to 22, Office-PRT | 20 | General staff |
| Gig0/1 | CORE-SW1 Fa0/4 | Trunk | Primary uplink |
| Gig0/2 | CORE-SW2 Fa0/4 | Trunk | Secondary uplink |

## LAB-SW1

| Port | Device | VLAN | Notes |
|------|--------|------|-------|
| Fa0/1 | Instructor-PC | 30 | Lab instructor |
| Fa0/2–7 | Lab-PC-01 to 06 | 30 | Trainee workstations |
| Fa0/8–10 | (reserved lab) | 30 | Expansion |
| Gig0/1 | CORE-SW1 Fa0/5 | Trunk | Primary uplink |
| Gig0/2 | CORE-SW2 Fa0/5 | Trunk | Secondary uplink |

## SERVER-SW1

| Port | Device | VLAN | Notes |
|------|--------|------|-------|
| Fa0/1 | SRV-DNS | 50 | DNS server |
| Fa0/2 | SRV-WEB | 50 | Web server |
| Fa0/3 | SRV-MAIL | 50 | Mail server |
| Fa0/4 | SRV-FILE | 50 | File server |
| Fa0/5 | SRV-AAA | 50 | RADIUS/AAA |
| Fa0/6 | SRV-DHCP | 50 | DHCP + Syslog |
| Fa0/7–10 | (reserved) | 50 | Future services |
| Gig0/1 | CORE-SW1 Fa0/6 | Trunk | Primary uplink |
| Gig0/2 | CORE-SW2 Fa0/6 | Trunk | Secondary uplink |

## CORE-SW1 / CORE-SW2

| Port | Connection | Mode |
|------|------------|------|
| Fa0/1–2 | Inter-core EtherChannel | Trunk, Native 99 |
| Fa0/3 | ADMIN-SW1 Gig0/1 or Gig0/2 | Trunk, Native 99 |
| Fa0/4 | OFFICE-SW1 Gig0/1 or Gig0/2 | Trunk, Native 99 |
| Fa0/5 | LAB-SW1 Gig0/1 or Gig0/2 | Trunk, Native 99 |
| Fa0/6 | SERVER-SW1 Gig0/1 or Gig0/2 | Trunk, Native 99 |
| Fa0/7–24 | Unused | Shutdown |

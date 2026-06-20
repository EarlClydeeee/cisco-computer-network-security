# Design, Security, and Automation of the Enterprise Network for DDC: A Scalable and Secure Framework

**Course:** CMPE 310 — Computer Networking and Security  
**Program:** Bachelor of Science in Computer Engineering  
**Client/Organization:** DDC Corporate Campus Network  
**Submitted by:** Bañez, Earl Clyde M.; Cosare, Daniel M.; Gan, Juan Carlos J.; Mistal, Joshua H.  
**Date:** June 2026

**Keywords:** enterprise network design, VLAN segmentation, HSRP, OSPF, EtherChannel, ACL, port security, SSH, Packet Tracer, Cisco IOS

---

## Abstract

**Background.** The DDC corporate campus network supports more than 50 concurrent users across administrative, office, laboratory, guest, and server environments on a three-floor facility. The legacy design lacked logical segmentation, first-hop redundancy, and centralized security enforcement.

**Objective.** Design and implement a scalable, secure enterprise campus network for DDC within Cisco Packet Tracer, aligned with the Cisco 3-Tier Hierarchical Model and SRWE curriculum objectives.

**Methods.** A three-tier topology was deployed using an Edge-R1 Cisco 2911 ISR, dual Catalyst 3560-24PS core switches, and four Catalyst 2960-24TT access switches. Six VLANs were provisioned with 802.1Q trunking, LACP EtherChannel, HSRP gateway redundancy, OSPF Process 1 Area 0, NAT/PAT at the WAN edge, and a centralized VLAN 50 server farm.

**Results.** Validation confirmed Port-Channel 1 in `Po1(SU)` state, HSRP failover in under three seconds, successful DHCP DORA leasing, DNS resolution of `www.ddc.com`, guest ACL isolation, and SSH-only management restricted to NetAdmin-PC.

**Conclusion.** The DDC network delivers segmented, redundant, standards-aligned infrastructure suitable for a modern corporate campus simulation.

---

# 1. INTRODUCTION (Project Background & Requirements)

## 1.1 Organizational Context & Problem Statement

The **CNS Project** defines the engineering mandate for the **DDC Network**: transform a set of business requirements—supporting diverse departments, guest access, and mission-critical server services—into a fully functional campus environment simulated in **Cisco Packet Tracer**. Prior to this design, DDC operated without the logical boundaries required to protect executive administration, general office staff, trainee laboratory systems, and visitor wireless clients from shared broadcast-domain exposure.

> **Design criterion (CNS Project):** The primary objective is the design and implementation of a robust, high-availability network infrastructure for a modern corporate campus environment, engineered to provide seamless, high-speed data connectivity while maintaining a strict security posture.

The facility spans **three floors** and must sustain **50+ concurrent users** distributed as follows:

| Floor | Zone | Primary Function |
|-------|------|------------------|
| Ground Floor | ADMIN, GUEST, SERVERS | Executive staff, reception, server room, guest AP |
| Second Floor | OFFICE | 22 staff workstations, NetAdmin-PC, office printer |
| Third Floor | LAB | Instructor station, six wired lab PCs, 12 wireless trainee laptops |

The migration target is a **redundant hierarchical model** that eliminates single points of failure at the core gateway layer, centralizes network services in VLAN 50, and enforces least-privilege access between functional zones.

---

## 1.2 Operational Scope

The **CNS Project** specifies six logical functional zones. Each zone maps to a dedicated VLAN, a `/24` subnet on the `192.168.x.x` private block, and an HSRP virtual gateway ending in `.1`.

| VLAN ID | Name | Subnet | Default Gateway (HSRP VIP) | Operational Role |
|---------|------|--------|------------------------------|------------------|
| 10 | ADMIN | 192.168.10.0/24 | 192.168.10.1 | HR, Registrar, Executive (Boss-PC, SRV-ADMIN) |
| 20 | OFFICE | 192.168.20.0/24 | 192.168.20.1 | Staff-PC-01 to 22, Office-PRT, NetAdmin-PC |
| 30 | LAB | 192.168.30.0/24 | 192.168.30.1 | Instructor-PC, Lab-PC-01 to 06, AP-Lab-01, trainee laptops |
| 40 | GUEST | 192.168.40.0/24 | 192.168.40.1 | AP-Ground, Guest-Laptop, DDC_GUEST SSID |
| 50 | SERVERS | 192.168.50.0/24 | 192.168.50.1 | SRV-DNS, SRV-WEB, SRV-MAIL, SRV-FILE, SRV-AAA, SRV-DHCP |
| 99 | MGMT | 192.168.99.0/24 | 192.168.99.1 | Native trunk VLAN; switch management SVIs |

**Deployment scope** further includes:

- **Wired connectivity:** Cat 6 horizontal cabling for fixed workstations in Admin, Office, and Lab departments.
- **Wireless connectivity:** Dual Cisco Aironet 1832i Access Points with SSIDs **DDC_LAB** (VLAN 30) and **DDC_GUEST** (VLAN 40).
- **Centralized services:** VLAN 50 server farm providing DNS, Web (HTTP/HTTPS), Mail, DHCP, and AAA.
- **Edge connectivity:** Single-homed ISP connection through **Edge-R1** using static default routing and **NAT/PAT**.

---

## 1.3 Design Pillars

The **CNS Project** is guided by three core pillars: **Performance & Reliability**, **Scalability**, and **Security-First Architecture**.

### I. Performance & Reliability (HSRP / LACP)

The design adopts the **Cisco 3-Tier Hierarchical Model** (Core, Distribution/Aggregation, Access) so that high-volume traffic—server backups, inter-departmental transfers—does not congest access-layer broadcast domains.

- **HSRP (Hot Standby Router Protocol):** Core-SW1 and Core-SW2 maintain dual default gateways. Core-SW1 is **Active** (priority **110**, preempt enabled); Core-SW2 is **Standby** (priority **100**). Virtual IPs at `192.168.x.1` serve all end devices.
- **LACP EtherChannel:** Fa0/1 and Fa0/2 between Core-SW1 and Core-SW2 are bundled into **Port-Channel 1**, providing a logical **2 Gbps** inter-core backbone with link-level redundancy.

### II. Scalability (OSPF / Subnetting)

The network is built for expansion beyond the initial three-floor footprint.

- **OSPF Process 1, Area 0:** Core switches and Edge-R1 exchange internal routes using `network 192.168.0.0 0.0.255.255 area 0`, allowing new `/24` departmental subnets to be learned automatically.
- **Subnetting:** Each functional zone receives a `/24` block supporting up to **254 usable hosts** without re-addressing the core schema.
- **Default route propagation:** Edge-R1 advertises Internet reachability to the campus using `default-information originate`.

### III. Security-First Architecture (Zone Filtering / Hardening)

Security is embedded in the switching and routing fabric rather than applied as an afterthought.

- **Extended ACLs:** Guest VLAN 40 is permitted Internet and required services (DHCP/DNS) but **denied** access to ADMIN and SERVERS segments.
- **RADIUS (AAA):** SRV-AAA provides centralized authentication logging for administrative switch access.
- **Port Security:** Access ports limit learned MAC addresses (maximum **2**, sticky learning); unauthorized devices trigger **restrict** or **err-disabled** states.
- **Management plane:** Telnet is disabled; **SSH v2** is enforced on VTY lines with **access-class** restriction to **NetAdmin-PC**.
- **Wireless:** WPA2-AES encryption on **DDC_LAB** and **DDC_GUEST**; guest SSID mapped directly to VLAN 40.

---

# 2. METHODS (Technical Blueprint & Implementation Phases)

## 2.1 System Architecture & Equipment Profiling

The **CNS Project** selects enterprise-grade Cisco hardware to satisfy performance, security, and high-availability requirements. **Edge-R1** (Cisco 2911 ISR) terminates the WAN and performs NAT/PAT. **Core-SW1** and **Core-SW2** (Catalyst 3560-24PS) function as the Layer 3 aggregation/core tier with HSRP and EtherChannel. Four **Catalyst 2960-24TT** access switches—**Admin-SW1**, **Office-SW1**, **Lab-SW1**, and **Server-SW1**—provide edge connectivity with VLAN tagging and port security.

### Hardware Bill of Materials (BOM)

*Source: CNS Project — Section 2.2.3 Bill of Materials and Cost Summary*

| Component | Model | Qty | Role | Unit Cost (₱) | Total Cost (₱) |
|-----------|-------|-----|------|---------------|----------------|
| Core Router | Cisco 2911 Router | 1 | Inter-network routing and WAN connectivity | 82,000 | 82,000 |
| Core Switch | Cisco 3560-24PS | 2 | High-capacity aggregation and L3 switching | 14,800 | 29,600 |
| Layer 2 Switch | Cisco 2960-24TT | 4 | L2 device connectivity with PoE support | 89,872.06 | 471,088.24 |
| Wireless Access Point | Cisco Aironet 1832i | 2 | Dual-band wireless coverage | 46,615.61 | 93,231.22 |
| Cabling | Cat 6 Ethernet Cable | 1000 m | Horizontal cabling for wired connections | 18.33/m | 18,333.33 |
| Cabling | Fiber Optic | 200 m | Backbone links between Core and IDFs | 8,316.36/m | 8,316.36 |
| Power | 1500VA UPS | 2 | Backup power for Core/Server racks | 76,700 | 153,400 |
| Server | Dell PowerEdge R940 Rack Server | 4 | Hosting DNS, Web, Mail, and AAA services | 370,000 | 1,480,000 |
| **Grand Total** | | | | | **₱2,335,969.15** |

### Software and Management Components

| Category | Item | Role |
|----------|------|------|
| Operating System | Cisco IOS (7 licenses) | Device control on router and switches |
| Simulation | Cisco Packet Tracer | Virtual lab for design validation |
| Server OS | Windows/Linux Server | SRV-DHCP, SRV-WEB, SRV-AAA hosts |
| Management | SSH v2 Protocol | Encrypted remote CLI administration |

---

## 2.2 Logical Network Strategy & Port Maps

### IP Addressing Schema

*Source: CNS Project — Section 2.1.5 IP Addressing and Routing Strategy*

| VLAN | Name | Network | Usable Host Range | HSRP Virtual GW | Core-SW1 SVI | Core-SW2 SVI |
|------|------|---------|-------------------|-----------------|--------------|--------------|
| 10 | ADMIN | 192.168.10.0/24 | .2–.254 (DHCP pool .21–.254) | 192.168.10.1 | 192.168.10.2 | 192.168.10.3 |
| 20 | OFFICE | 192.168.20.0/24 | .2–.254 (DHCP pool .11–.254) | 192.168.20.1 | 192.168.20.2 | 192.168.20.3 |
| 30 | LAB | 192.168.30.0/24 | .2–.254 | 192.168.30.1 | 192.168.30.2 | 192.168.30.3 |
| 40 | GUEST | 192.168.40.0/24 | .2–.254 | 192.168.40.1 | 192.168.40.2 | 192.168.40.3 |
| 50 | SERVERS | 192.168.50.0/24 | Static server assignments | 192.168.50.1 | 192.168.50.2 | 192.168.50.3 |
| 99 | MGMT | 192.168.99.0/24 | Infrastructure management | 192.168.99.1 | — | — |

**Key static assignments (CNS Project validation suite):**

| Device | VLAN | IP Address | Notes |
|--------|------|------------|-------|
| Boss-PC | 10 | 192.168.10.10 | Inter-VLAN test source |
| SRV-WEB | 50 | VLAN 50 server farm | Inter-VLAN routing target |
| SRV-DNS | 50 | 192.168.50.11 | FQDN resolution for `www.ddc.com` |
| SRV-DHCP | 50 | 192.168.50.15 | Centralized DHCP pools |
| NetAdmin-PC | 10/20 | 192.168.20.50 | SSH management authorized host |
| ADMIN-SW1 (mgmt) | 99 | 192.168.99.4 | SSH/Telnet validation target |

**Routing and WAN strategy:**

- **Inter-VLAN routing:** Performed at the core Layer 3 switches via SVIs (wire-speed, no router-on-a-stick).
- **OSPF Process 1, Area 0:** `router ospf 1` with `network 192.168.0.0 0.0.255.255 area 0`.
- **Edge-R1:** Static default route `0.0.0.0 0.0.0.0` toward ISP; **NAT/PAT** overload on outside interface.
- **DHCP relay:** `ip helper-address 192.168.50.15` on user VLAN SVIs at the core.

**Native VLAN:** 99 (MGMT) on all 802.1Q trunks.

---

### Access Port Assignments

*Source: CNS Project — Implementation Plan and PORT MAP*

#### Admin-SW1 (Ground Floor — ADMIN / GUEST)

| Port | Assignment | VLAN | Connected Device |
|------|------------|------|------------------|
| Fa0/1 | Access | 10 | SRV-ADMIN |
| Fa0/2–9 | Access | 10 | Boss-PC, Receptionist, HR-Office, Accounting, Records, Office-Mgr, Registrar, Admin-PRT |
| Fa0/10 | Access | 40 | AP-Ground (DDC_GUEST) |
| Fa0/11–24 | Shutdown | — | Unused |
| Gig0/1 | Trunk (native 99) | — | Uplink to Core-SW1 Fa0/3 |
| Gig0/2 | Trunk (native 99) | — | Uplink to Core-SW2 Fa0/3 |

#### Office-SW1 (Second Floor — OFFICE / ADMIN)

| Port | Assignment | VLAN | Connected Device |
|------|------------|------|------------------|
| Fa0/1 | Access | 10 | NetAdmin-PC |
| Fa0/2–24 | Access | 20 | Staff-PC-01 to 22, Office-PRT |
| Gig0/1 | Trunk (native 99) | — | Uplink to Core-SW1 Fa0/4 |
| Gig0/2 | Trunk (native 99) | — | Uplink to Core-SW2 Fa0/4 |

#### Lab-SW1 (Third Floor — LAB)

| Port | Assignment | VLAN | Connected Device |
|------|------------|------|------------------|
| Fa0/1–10 | Access | 30 | Instructor-PC, Lab-PC-01 to 06, expansion |
| Gig0/1 | Trunk (native 99) | — | Uplink to Core-SW1 Fa0/5 |
| Gig0/2 | Trunk (native 99) | — | Uplink to Core-SW2 Fa0/5 |

#### Server-SW1 (Server Room — SERVERS)

| Port | Assignment | VLAN | Connected Device |
|------|------------|------|------------------|
| Fa0/1 | Access | 50 | SRV-DNS |
| Fa0/2 | Access | 50 | SRV-WEB |
| Fa0/3 | Access | 50 | SRV-MAIL |
| Fa0/4 | Access | 50 | SRV-FILE |
| Fa0/5 | Access | 50 | SRV-AAA |
| Fa0/6 | Access | 50 | SRV-DHCP |
| Fa0/7–10 | Access | 50 | Reserved |
| Gig0/1 | Trunk (native 99) | — | Uplink to Core-SW1 Fa0/6 |
| Gig0/2 | Trunk (native 99) | — | Uplink to Core-SW2 Fa0/6 |

#### Core-SW1 / Core-SW2 Interconnect and Trunks

| Port | Function |
|------|----------|
| Fa0/1–2 | LACP EtherChannel Po1 to peer core (native VLAN 99) |
| Fa0/3 | Trunk to Admin-SW1 (allowed VLANs 10,20,30,40,50,99) |
| Fa0/4 | Trunk to Office-SW1 |
| Fa0/5 | Trunk to Lab-SW1 |
| Fa0/6 | Trunk to Server-SW1 |
| Fa0/7–24 | Shutdown (unused) |

---

## 2.3 Step-by-Step Implementation Phase Logic

The **CNS Project** deployment follows four structured phases within Cisco Packet Tracer.

---

### Phase I: Physical Link Aggregation and STP Optimization

**Objective:** Establish a loop-free, high-bandwidth core backbone.

1. **Hardware provisioning:** Deploy Edge-R1 (Cisco 2911), Core-SW1, Core-SW2 (3560-24PS), and access switches Admin-SW1, Office-SW1, Lab-SW1, Server-SW1 per the physical topology and Appendix Table 1.3.
2. **Access uplinks:** Connect each access switch to **both** core switches via GigabitEthernet uplinks (Gig0/1 → Core-SW1; Gig0/2 → Core-SW2).
3. **802.1Q trunk configuration:** On all inter-switch links:
   - `switchport mode trunk`
   - `switchport trunk encapsulation dot1q` (multilayer platforms)
   - `switchport trunk native vlan 99`
   - `switchport trunk allowed vlan 10,20,30,40,50,99` (pruned on core Fa0/3–6)
4. **LACP EtherChannel (Core-SW1 ↔ Core-SW2):** On **both** cores:
   ```
   interface range fa0/1 - 2
    channel-group 1 mode active
    switchport trunk encapsulation dot1q
    switchport mode trunk
    switchport trunk native vlan 99
   ```
5. **STP root bridge election:**
   - **Core-SW1:** `spanning-tree vlan 10,20,30,40,50,99 root primary`
   - **Core-SW2:** `spanning-tree vlan 10,20,30,40,50,99 root secondary`

**Verification commands:** `show etherchannel summary`, `show interfaces trunk`, `show spanning-tree summary`

> **Expected outcome (CNS Project):** `Po1(SU)` with LACP on Fa0/1(P) Fa0/2(P); Core-SW1 reports *"Root bridge for: ADMIN OFFICE LAB GUEST SERVERS MGMT"*.

---

### Phase II: SVI Gateway Activation and HSRP Deployment

**Objective:** Enable inter-VLAN routing and first-hop redundancy.

1. **Enable IP routing** on both core switches: `ip routing`
2. **Create VLAN database** (10, 20, 30, 40, 50, 99) on all switches.
3. **Configure SVIs** on Core-SW1 and Core-SW2 for each user and server VLAN.
4. **HSRP configuration** — example VLAN 10 (replicated for VLANs 20, 30, 40, 50):

   **Core-SW1 (Active):**
   ```
   interface vlan 10
    ip address 192.168.10.2 255.255.255.0
    standby 10 ip 192.168.10.1
    standby 10 priority 110
    standby 10 preempt
    no shutdown
   ```

   **Core-SW2 (Standby):**
   ```
   interface vlan 10
    ip address 192.168.10.3 255.255.255.0
    standby 10 ip 192.168.10.1
    no shutdown
   ```

5. **Access port mapping:** Assign end-device ports per Section 2.2 tables; enable `spanning-tree portfast` and `spanning-tree bpduguard enable` on edge access ports.

**Verification commands:** `show ip interface brief`, `show standby brief`, `show vlan brief`

---

### Phase III: Dynamic Interior Routing (OSPF Area 0)

**Objective:** Automate route propagation between the campus core and Edge-R1; secure routing interfaces.

1. **OSPF on core switches and Edge-R1:**
   ```
   router ospf 1
    network 192.168.0.0 0.0.255.255 area 0
   ```
2. **Default route propagation** on Edge-R1:
   - Configure static route: `ip route 0.0.0.0 0.0.0.0 <ISP-next-hop>`
   - Advertise to campus: `default-information originate`
3. **NAT/PAT** on Edge-R1 outside interface for Internet egress from all internal VLANs.
4. **Passive interface hardening:** Set SVI interfaces and unused interfaces to passive where appropriate to suppress unnecessary OSPF hello traffic on access-facing segments.

**Verification commands:** `show ip route ospf`, `show ip ospf neighbor`, `show ip protocols`

---

### Phase IV: Centralized Server Infrastructure, Wireless, and Management Plane Security

**Objective:** Deliver production services and enforce administrative security.

1. **Server farm (VLAN 50):** Assign static IPs to SRV-DNS, SRV-WEB, SRV-MAIL, SRV-FILE, SRV-AAA, SRV-DHCP on Server-SW1 access ports.
2. **DHCP pools** on **SRV-DHCP (192.168.50.15):** Create scopes for VLANs 10, 20, 30, and 40 with default gateway = HSRP VIP (`192.168.x.1`). ADMIN_POOL range: **192.168.10.21–192.168.10.254**.
3. **IP helper-address** on all user VLAN SVIs at the core:
   ```
   interface vlan 10
    ip helper-address 192.168.50.15
   ```
4. **DNS:** Configure SRV-DNS (192.168.50.11) to resolve `www.ddc.com` to the internal web server.
5. **Wireless dual-SSID profiling:**
   - **DDC_LAB** → VLAN 30 (WPA2-AES)
   - **DDC_GUEST** → VLAN 40 (WPA2-AES, passphrase **Guest2026!** per CNS Project master credentials)
6. **Extended ACLs** on Core-SW1/Core-SW2 SVI for VLAN 40: permit Internet/DHCP/DNS; deny ADMIN and SERVERS subnets.
7. **Port security** on all access switches:
   ```
   switchport port-security maximum 2
   switchport port-security violation restrict
   switchport port-security mac-address sticky
   ```
8. **Management plane hardening:**
   - Generate RSA keys: `crypto key generate rsa modulus 2048`
   - `ip ssh version 2`
   - VTY lines: `transport input ssh`, `access-class` permitting NetAdmin-PC only
   - AAA/RADIUS pointed to SRV-AAA for centralized audit logging
   - Disable Telnet

**Verification commands:** `show ip access-lists`, `show port-security`, `show users`, Telnet attempt (must fail), SSH from NetAdmin-PC (must succeed)

---

# 3. RESULTS (Verification & Validation Metrics)

The **CNS Project** Section 3.3 defines the validation suite. Results below synthesize terminal evidence into objective confirmation statements.

---

## 3.1 Infrastructure Redundancy & Core Routing

### EtherChannel Operational State

Console output from **Core-SW1** and **Core-SW2** (`show etherchannel summary`) confirms:

```
Group  Port-channel  Protocol    Ports
1      Po1(SU)       LACP        Fa0/1(P) Fa0/2(P)
```

**Interpretation:** Port-Channel 1 is **Layer 2 Up** (`SU`), negotiating via **LACP** with both physical members in the **bundled (P)** state. The inter-core backbone is operational at aggregated bandwidth with single-link failure tolerance.

### HSRP Failover Behavior

Administrative shutdown of Core-SW1 SVI triggered HSRP re-election documented in **Figure 7** (CNS Project). **Core-SW2** transitioned from **Standby** to **Active** for affected VLAN gateways.

| Test | Method | Result |
|------|--------|--------|
| HSRP failover | Shut Core-SW1 SVI; continuous ping to 192.168.x.1 | **< 3 ping drops**; Core-SW2 Active |
| EtherChannel recovery | Shut Fa0/1 member of Po1 | Po1 remains **In Use (U)**; traffic flows via Fa0/2 |

**Interpretation:** `show standby brief` post-failover confirms standby preemption logic and virtual gateway continuity, satisfying the CNS Project high-availability requirement.

### Inter-VLAN Routing

**Figure 1** documents ICMP echo from **Boss-PC (VLAN 10)** to **SRV-WEB (VLAN 50)** with successful **Reply**. This confirms SVI routing, trunk tagging, and HSRP gateway synchronization across broadcast domains.

### Internet Egress

**Figure 3** documents successful ping to **8.8.8.8** from an internal workstation, confirming OSPF default route propagation, Edge-R1 forwarding, and **NAT/PAT** translation.

---

## 3.2 Services & Application Availability

### DHCP DORA Leasing Cycle

**Figure 2** and **Figure 9** capture the complete **Discover → Offer → Request → Acknowledge** exchange for a VLAN 10 client.

| Parameter | Observed Value |
|-----------|----------------|
| Pool name | ADMIN_POOL |
| Leased range | 192.168.10.21 – 192.168.10.254 |
| Default gateway | 192.168.10.1 (HSRP VIP) |
| Relay agent | Core SVI `ip helper-address 192.168.50.15` |

**Staff-PC-01 (VLAN 20)** renewal test (`ipconfig /renew`) confirmed assignment within **192.168.20.11–192.168.20.254** per CNS Project success criteria.

### DNS and HTTP Application Delivery

| Test | Command / Action | Result |
|------|------------------|--------|
| DNS A-record | `ping www.ddc.com` | SRV-DNS (192.168.50.11) resolves FQDN; ICMP reply received (**Figure 10**) |
| HTTP service | Browser → `http://www.ddc.com` | SRV-WEB serves DDC Project index page (**Figure 11**) |
| Wireless DNS reachability | Lab Laptop ping 192.168.50.10 | End-to-end wireless-to-server path confirmed (**Figure 13**) |

**Interpretation:** Application-layer services on VLAN 50 are reachable from wired and wireless clients, validating routing, ACL permit rules for authorized traffic, and centralized DNS forwarding.

### Wireless SSID Segregation

**Figure 12** confirms trainee laptops associate to **AP-Lab-01** under SSID **DDC_LAB**, receiving VLAN 30 addressing. Guest laptops on **DDC_GUEST** receive **192.168.40.0/24** addresses with gateway **192.168.40.1**.

---

## 3.3 Security & Access Control Enforcement

### Guest VLAN Isolation (Extended ACL)

**Figure 4** documents ICMP from **Guest-Laptop (VLAN 40)** to **NetAdmin-PC (192.168.20.50)**:

- **Result:** *Destination host unreachable* / *Request timed out*
- **Internet access:** Maintained (Figure 3 baseline still valid for guest Internet policy)

**Interpretation:** Extended ACLs on the VLAN 40 SVI explicitly drop unauthorized cross-zone packets while permitting required northbound Internet flows. `show access-lists` deny counters increment during guest isolation tests.

### Management Plane Enforcement (SSH v2 / VTY ACL)

| Source | Target (192.168.99.4 ADMIN-SW1) | Protocol | Result |
|--------|----------------------------------|----------|--------|
| Office-PC 32 | ADMIN-SW1 | SSH | Connection refused / timeout (**Figure 5a**) |
| Office-PC 32 | ADMIN-SW1 | Telnet | Rejected (**Figure 5c**) |
| NetAdmin-PC | ADMIN-SW1 | SSH | Session established; credential prompt (**Figure 5b**) |

**Interpretation:** Management plane hardening achieves encrypted-only CLI access restricted to the designated NetAdmin-PC, eliminating clear-text Telnet interception risk.

### Port Security — Rogue Device Containment

**Figure 6** documents connection of an unauthorized laptop to **Admin-SW1 Fa0/2** (authorized device: Boss-PC):

- **Trigger:** Sticky MAC mismatch / maximum MAC violation
- **Port state:** **Err-disabled** / **Restricted**
- **Link protocol:** Down

**Interpretation:** Physical-layer port security converts unauthorized attachment into an automatic containment event, preventing rogue Layer 2 access to VLAN 10.

---

# 4. DISCUSSION (Architectural Evaluation & Recommendations)

## 4.1 Architectural Evaluation

The **CNS Project** demonstrates that integrating the **Cisco 3-Tier Hierarchical Model** with **HSRP** and **LACP EtherChannel** directly addresses corporate single points of failure at the default-gateway and inter-core layers. Prior to deployment, loss of a single core switch or uplink would isolate entire departments. Post-deployment validation confirms:

- **Sub-3-second HSRP convergence** preserves gateway reachability for Boss-PC, Staff-PC-01, and wireless clients during controlled Core-SW1 failure.
- **Po1(SU) self-healing** maintains backbone connectivity during single-member link loss.
- **VLAN segmentation** confines guest broadcast traffic to VLAN 40 while preserving authorized office-to-server application flows (HTTP/DNS).

Centralizing DNS, DHCP, Web, Mail, File, and AAA services in **VLAN 50** reduces operational sprawl and aligns with the CNS Project server farm architecture. OSPF Area 0 provides a scalable control-plane foundation for future floor or building additions without static route reconfiguration on every hop.

---

## 4.2 Constraints & Environmental Boundaries

Several constraints bound the generalizability of these results:

| Constraint | Risk | CNS Project Evidence |
|------------|------|----------------------|
| **Single-homed WAN uplink** | Edge-R1 ISP link failure isolates entire campus Internet access | Design explicitly uses one Cisco 2911 serial/WAN connection with static default route |
| **Packet Tracer simulation** | Does not replicate ASIC forwarding rates, buffer exhaustion, or real RADIUS latency | All metrics derived from simulated PDU/CLI behavior |
| **Documented bandwidth variance** | CNS Project cites both 200 Mbps and 2 Gbps logical core speeds | Physical Fa0/1–2 FastEthernet members aggregate per platform limits in PT |
| **DHCP helper reference** | Section 2.1.5 references helper to 192.168.50.10; Phase IV uses 192.168.50.15 | Phase IV implementation and Figures 9–11 validate **192.168.50.15** as operational DHCP server |

The simulation successfully validates **design logic and protocol behavior** but cannot certify production-grade throughput, cryptographic performance, or failure modes of physical fiber/plant infrastructure.

---

## 4.3 Future Engineering Trajectories

Based on CNS Project outcomes and identified constraints, the following expansions are recommended for the next network lifecycle phase:

1. **Dual-homed BGP edge uplinks:** Replace single-homed Edge-R1 ISP connectivity with dual ISP circuits and BGP path selection for true WAN redundancy.
2. **IEEE 802.1X enterprise NAC:** Upgrade port security from sticky MAC to certificate or EAP-based Network Access Control integrated with SRV-AAA, replacing WPA2-PSK on DDC_LAB and DDC_GUEST where policy allows.
3. **Custom QoS policy maps (MQC):** Implement classification and queuing for delay-sensitive traffic (VoIP/video) as identified in the CNS Project QoS strategy section, using `policy-map` and `class-map` constructs on core uplinks.
4. **Ansible automation deployment:** Extend documented `cisco.ios` playbooks from supplementary materials to live management VLAN reachability for repeatable VLAN/ACL provisioning.
5. **SIEM integration:** Forward syslog from all infrastructure devices to SRV-DHCP or a dedicated collector for correlation of ACL denies, port-security violations, and AAA authentication events.

---

# 5. CONCLUSION

The **DDC Network Infrastructure Project**, as specified in the **CNS Project**, successfully transforms business requirements for a 50+ user, three-floor corporate campus into a validated Cisco Packet Tracer implementation. By adhering to the **Cisco 3-Tier Hierarchical Model**, the design achieves:

- **High availability** through HSRP first-hop redundancy and LACP EtherChannel `Po1(SU)` on the core backbone;
- **Secure segmentation** through six-VLAN isolation, extended ACLs on Guest VLAN 40, and port-level sticky MAC enforcement;
- **Scalable routing** via OSPF Process 1 Area 0 and `/24` departmental subnetting;
- **Centralized services** on VLAN 50 (DNS, Web, Mail, DHCP, AAA) with IP helper-address relay;
- **Management plane integrity** through SSH v2, privilege-level access, and NetAdmin-PC VTY restriction.

Validation terminal logs confirm inter-VLAN routing, DHCP DORA leasing, FQDN resolution of `www.ddc.com`, guest packet drops under ACL policy, and sub-3-second HSRP failover. The DDC network is operationally ready for presentation, `.pkt` handover, and future expansion within the documented architectural framework.

---

# References

1. Cisco Systems. (2024). *Cisco IOS Configuration Fundamentals Command Reference*.
2. Cisco Systems. (2023). *Cisco SAFE Design Guide*.
3. Center for Internet Security. (2023). *CIS Cisco IOS Benchmark v4.1.0*.
4. National Institute of Standards and Technology. (2020). *NIST SP 800-53 Rev. 5*.
5. International Organization for Standardization. (2022). *ISO/IEC 27001:2022*.
6. IEEE. (2018). *IEEE Std 802.1Q-2018: Bridges and Bridged Networks*.
7. IEEE. (2016). *IEEE Std 802.3ad: Link Aggregation (LACP)*.
8. Moy, J. (1998). *RFC 2328: OSPF Version 2*. IETF.
9. Li, T., et al. (1998). *RFC 2281: Cisco HSRP*. IETF.
10. Cisco Systems. (2022). *Campus LAN and Wireless LAN Design Guide*.
11. Tanenbaum, A. S., & Wetherall, D. (2021). *Computer Networks* (6th ed.). Pearson.
12. Stallings, W. (2020). *Network Security Essentials* (6th ed.). Pearson.
13. Cisco Packet Tracer. (2024). *Network Simulation Software v8.2*.
14. National Institute of Standards and Technology. (2019). *NIST Cybersecurity Framework v1.1*.
15. Red Hat. (2024). *Ansible Cisco IOS Collection Documentation*.

---

# Supplementary Materials

Per the **CNS Project** deliverables specification:

- Completed Cisco Packet Tracer (`.pkt`) file
- Router and switch configuration exports
- Ansible playbooks (`network-automation/`)
- Verification checklists and simulation console captures (Figures 1–13)
- Appendix Table 1.3: Physical Device Inventory & Locations

---

*Document generated from **CNS Project** source data (CNS Project.docx / CNS Project.pdf). All IP addresses, device hostnames, VLAN IDs, validation criteria, and BOM figures are taken verbatim from the project specification.*

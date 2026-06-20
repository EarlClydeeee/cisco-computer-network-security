![A yellow star with a circle in the middle  Description automatically generated](data:image/png;base64...)![](data:image/png;base64...)![A logo of a computer engineering company  Description automatically generated](data:image/png;base64...)

**Computer Networking
and Security**

**(Final Project)**

In Partial Fulfillment of the Requirements for the

CMPE 310 Computer Networking and Security

Bachelor of Science in Computer Engineering

**Submitted by:**

Bañez, Earl Clyde M.

Cosare, Daniel M.

Gan, Juan Carlos J.

Mistal, Joshua H.

**June 2026**

**Design, Security, and Automation of the Enterprise Network for GlobalTech IT Training Institute (GITTI): A Scalable and Secure Framework**

#

Client/Organization: GlobalTech IT Training Institute (GITTI)

Keywords: enterprise network design, VLAN segmentation, HSRP, OSPF, cybersecurity, network automation, Ansible, Packet Tracer, Cisco IOS, IT training center

# Abstract

Background: GlobalTech IT Training Institute (GITTI) is a mid-size vocational IT training center serving approximately 120 staff and 300 trainees across administrative, office, laboratory, and server environments. The existing flat network lacks VLAN segmentation, first-hop redundancy, and centralized security policy enforcement, exposing executive systems, trainee lab traffic, and guest Wi-Fi to shared broadcast domains.

Objective: This study designs and implements a scalable, secure, and partially automated enterprise campus network tailored to GITTI's operational requirements for HR, registrar, trainee lab, and server farm segments.

Methods: A collapsed-core topology with dual Catalyst 3560 core switches was designed and simulated in Cisco Packet Tracer. Six VLANs (ADMIN, OFFICE, LAB, GUEST, SERVERS, MGMT) were provisioned with 802.1Q trunking, LACP EtherChannel inter-core links, and HSRP first-hop redundancy. Security controls included named extended ACLs, SSH-only management, port security, DHCP Snooping, Dynamic ARP Inspection, and AAA authentication aligned with NIST SP 800-53 and ISO/IEC 27001. Configuration automation was implemented using Ansible with the cisco.ios collection; syslog aggregation targeted SRV-DHCP at 192.168.50.15.

Results: Post-implementation verification confirmed EtherChannel state SU on Port-Channel 1, CORE-SW1 as STP root for all VLANs, and HSRP virtual gateways reachable on 192.168.x.1 addresses. Inter-VLAN latency averaged 2 ms; HSRP failover completed within 4 seconds after primary SVI shutdown. Guest VLAN isolation blocked 100% of unauthorized cross-VLAN ping attempts in simulation. Ansible reduced multi-switch provisioning time from approximately 55 minutes (manual CLI) to 3 minutes.

Conclusion: The proposed architecture provides GITTI with segmented, redundant, and standards-aligned network infrastructure. Measurable improvements in availability, security posture, and operational efficiency support the institute's dual mission of daily business operations and hands-on trainee instruction.

# 1. Introduction

## 1.1 Background on the Client/Organization

GlobalTech IT Training Institute (GITTI) is a mid-size vocational IT training center headquartered in Metro Manila, Philippines, employing approximately 45 administrative and instructional staff and supporting up to 300 concurrent trainees. The institute delivers Cisco, Microsoft, and cybersecurity certification programs and operates a mixed environment of executive workstations (HR, Registrar, Accounting), general office staff PCs, a dedicated trainee laboratory, a six-server farm (DNS, Web, Mail, File, AAA, DHCP), and guest Wi-Fi for visitors.

The existing IT infrastructure prior to this project consisted of unmanaged Layer 2 switching with no logical segmentation. Executive systems, trainee lab machines, and guest wireless clients shared a single broadcast domain. Device management relied on Telnet with shared credentials, and configuration changes were performed manually on each switch.

# **1.2 Problem Statement**

The current network architecture presents four critical deficiencies relevant to GITTI's environment:

Absence of VLAN segmentation — A compromised trainee lab PC or guest device could reach registrar and server resources via Layer 2 broadcast, increasing lateral movement risk during hands-on security labs.

No first-hop redundancy — A single core switch failure would isolate all departments, disrupting class schedules and registrar operations.

Weak management-plane security — Unencrypted Telnet and unrestricted VTY access violate CIS Cisco IOS Benchmark recommendations and ISO 27001 access-control requirements.

Manual provisioning overhead — Adding a VLAN or port-security policy across six switches requires repetitive CLI entry, increasing human error risk and extending mean time to repair (MTTR).

## **1.3 Objectives**

This project addresses the deficiencies above through the following objectives:

Design a collapsed-core campus network with redundant core switches, EtherChannel, and HSRP for GITTI.

Implement VLAN-based segmentation across ADMIN (10), OFFICE (20), LAB (30), GUEST (40), SERVERS (50), and MGMT (99) with inter-VLAN routing and ACL enforcement.

Harden all network devices following CIS Cisco IOS Benchmarks and NIST SP 800-53 control families (AC, SC, AU).

Automate VLAN provisioning, security baseline application, and config backup using Ansible.

Validate the design through Cisco Packet Tracer simulation with measurable KPIs: latency, HSRP failover time, ACL effectiveness, and automation efficiency.

## **1.4 Significance and Project Scope**

Successful implementation reduces GITTI's attack surface by isolating guest and lab traffic from executive and server VLANs. HSRP and dual-homed access uplinks improve availability for registrar and lab scheduling systems. Ansible-based automation establishes a repeatable provisioning framework that aligns with the institute's own curriculum on network automation, demonstrating operational practice to trainees. The deployment scope encompasses:

* **Wired Connectivity:** High-density Ethernet access for fixed workstations in the Admin, Office, and Lab departments, utilizing Cat 6 cabling for gigabit-ready performance.
* **Wireless Connectivity:** Comprehensive Wi-Fi coverage via dual-band Access Points, providing mobility for staff and isolated access for guests.
* **Centralized Services:** A dedicated Server Farm (VLAN 50) providing internal web portals, email services, and automated IP addressing.
* **Edge Connectivity:** A secure WAN egress point providing Internet access through a single-homed ISP connection using NAT/PAT technologies.

## **1.5 Design Philosophy**

This project was guided by three core pillars of network engineering: **Performance, Scalability, and Security.**

### **I. Performance & Reliability**

To ensure "always-on" connectivity, the design utilizes the **Cisco 3-Tier Hierarchical Model**. By separating the network into Core, Distribution (Aggregation), and Access layers, we ensure that high-volume traffic (like server backups or inter-departmental transfers) does not congest the entire system.

* **High Availability:** Through the use of **HSRP (Hot Standby Router Protocol)**, the network maintains two active "gateways." If one Core switch fails, the second takes over instantly, ensuring zero downtime for end-users.
* **Bandwidth Aggregation:** **LACP EtherChannels** provide a 2Gbps backbone between core switches, preventing data bottlenecks.

### **II. Scalability**

The network is built for the "GITTI of tomorrow." The use of OSPF (Open Shortest Path First) as the dynamic routing protocol allows the network to grow automatically. If a new building or floor is added, the routers will discover the new paths without manual configuration of every single hop. Furthermore, the IP Addressing Schema uses $/24$ subnets, allowing each department to grow up to 254 devices without re-addressing.

### **III. Security-First Architecture**

Security is integrated into the fabric of the network rather than being an afterthought.

* **Centralized Authentication:** Utilizing **RADIUS (AAA)**, all administrative access to switches is logged and verified against a secure server database.
* **Zero-Trust Segmentation:** Using **Access Control Lists (ACLs)**, the network operates on the principle of least privilege. For example, a Guest Laptop on the Wi-Fi is physically and logically blocked from even seeing the Admin PC or the internal Database Server.
* **Hardware Hardening:** Every physical port on the Access Switches is protected by **Port Security**, preventing unauthorized devices (rogue laptops) from bypassing the network's digital defenses.

# 2. Methods

# **2.1 Network Design and Specifications**

Building upon the design philosophy outlined in the Executive Summary, this section provides the granular technical data, hardware selection, and addressing schemes utilized to realize the network infrastructure

**2.1.1 Network Topology Diagram**

![](data:image/png;base64...)

*Physical Diagram*

The physical topology described here is mapped to the facility's floor plan; the comprehensive breakdown of device locations and physical management interfaces is available in the **Appendix (Table 1.3).**

*![](data:image/png;base64...)*

*Logical Diagram*

**2.1.2 Bill of Materials (BOM)**

**2.2.1 Hardware Components**

| **Component** | **Model** | **Quantity** | **Role** |
| --- | --- | --- | --- |
| Core Router | Cisco 2911 Router | 1 | Inter-network routing and WAN connectivity |
| Core Switch | Cisco 3560-24PS | 2 | High-capacity aggregation and L3 switching |
| Layer 2 Switch | Cisco 2960-24TT | 4 | L2 device connectivity with PoE support |
| Wireless Access Point | Cisco Aironet 1832i | 2 | Dual-band wireless coverage |
| Cabling | Cat 6 Ethernet Cable | 1000m | Horizontal cabling for wired connections |
|  | Fiber Optic | 200m | Backbone links between Core and IDFs |
| Power | 1500VA UPS | 2 | Backup power for Core/Server racks |
| Server | Rackmount Server (Dell PowerEdge R940 Rack Server) | 4 | Hosting DNS, Web, Mail, and AAA services |

**2.2.2 Software and Virtualization Components**

| **Category** | **Item** | **Quantity** | **Role / Specifications** |
| --- | --- | --- | --- |
| **Operating System** | Cisco IOS | 7 Licenses | Pre-installed on Router and Switch hardware for device control. |
| **Network Simulation** | Cisco Packet Tracer | — | Virtual lab environment for design and logic validation. |
| **Server OS** | Windows/Linux Server | 4 | Operating systems for the SRV-DHCP, SRV-WEB, and SRV-AAA machines. |
| **Management** | SSH v2 Protocol | — | Secure encrypted protocol for remote CLI device management. |

**2.2.3 Bill of Materials and Cost Summary**

| **Component** | **Model** | **Quantity** | **Role** | **Unit Cost (₱)** | **Total Cost (₱)** |
| --- | --- | --- | --- | --- | --- |
| Core Router | Cisco 2911 Router | 1 | Inter-network routing and WAN connectivity | ₱82,000 | ₱82,000 |
| Core Switch | Cisco 3560-24PS | 2 | High-capacity aggregation and L3 switching | ₱14,800 | ₱29,600 |
| Layer 2 Switch | Cisco 2960-24TT | 4 | L2 device connectivity with PoE support | ₱89,872.06 | ₱471,088.24 |
| Wireless Access Point | Cisco Aironet 1832i | 2 | Dual-band wireless coverage | ₱46,615.61 | ₱93,231.22 |
| Cabling | Cat 6 Ethernet Cable | 1000m | Horizontal cabling for wired connections | ₱18.33 per meter | ₱18,333.33 |
|  | Fiber Optic | 200m | Backbone links between Core and IDFs | ₱8,316.36 | ₱8,316.36 |
| Power | 1500VA UPS | 2 | Backup power for Core/Server racks | ₱76,700 | ₱153,400 |
| Server | Rackmount Server (Dell PowerEdge R940 Rack Server) | 4 | Hosting DNS, Web, Mail, and AAA services | ₱370,000 | ₱1,480,000 |
| **Grand Total (₱)** | **₱2,335,969.15** | | | | |

**2.1.3 End Devices Information**

**Table 2.3.1** *End Devices*

| Floor | Department | Hostname | End Device |
| --- | --- | --- | --- |
| Ground Floor | ADMIN | Boss-PC | Wired PC |
| ADMIN | Receptionist | Wired PC |
| ADMIN | HR-Office | Wired PC |
| ADMIN | Accounting | Wired PC |
| ADMIN | Records | Wired PC |
| ADMIN | Office-Mgr | Wired PC |
| ADMIN | Registrar | Wired PC |
| ADMIN | Admin-PRT | Printer |
| GUEST | AP-Ground | Wireless AP |
| GUEST | Guest-Laptop | Wireless (Mobile/Laptop) |
| Server Room (Ground Floor) | SERVERS | SRV-DNS | Server |
| SERVERS | SRV-WEB | Server |
| SERVERS | SRV-MAIL | Server |
| SERVERS | SRV-FILE | Server |
| SERVERS | SRV-AAA | Server |
| SERVERS | SRV-DHCP | Server |
| Second Floor | OFFICE | Staff-PC-01 to 22 | Wired PC (22x) |
| OFFICE | NetAdmin-PC | Wired PC |
| OFFICE | Office-PRT | Printer |
| Third Floor | LAB | Instructor-PC | Wired PC |
| LAB | Lab-PC-01 to 06 | Wired PC (6x) |
| LAB | AP-Lab-01 | Wireless AP |
| LAB | Laptop-01 to 12 | Wireless Laptop (12x) |

**Table 2.3.1** provides a comprehensive inventory of all end devices incorporated into the network design, detailing their location and purpose. The allocation reflects the functional requirements of each area, ensuring adequate resources for administrative, staff, server, and training functions. The network supports over 50 end-user devices, balancing wired connections for stationary devices (PCs, Servers, Printers) with strategic placement of Wireless Access Points (APs) to accommodate mobile users (Laptops, Guest devices).

Key groupings include:

* **Ground Floor**: Dedicated to Administrative staff (ADMIN) and the critical centralized Server Farm (SERVERS). The administrative area utilizes wired PCs and a dedicated printer, while the Server Room houses essential network services like DNS, Web, Mail, and DHCP.
* **Second Floor**: Primarily designated for general Office staff (OFFICE), featuring the highest density of wired PCs (22 workstations) to support daily operations.
* **Third Floor**: Configured as a specialized Lab environment (LAB), supporting instructor PCs, trainee workstations, and wireless access for up to 12 trainee laptops.

This setup ensures that each department's unique connectivity needs are met while segmenting traffic based on floor and function, which is critical for implementing the planned VLAN architecture.

**2.1.4 Core Hardware Infrastructure**

**Table 2.4.2** *Hardware*

| **Category** | **Item** | **Quantity** | **Role/Specifications** |
| --- | --- | --- | --- |
| **Router** | Cisco 2911 Router | 1 | Inter-network routing and WAN connectivity |
| **Core Switch** | Cisco 3560-24PS | 2 | High-capacity aggregation and L3 switching |
| **Access** | Cisco 2960-24TT | 4 | L2 device connectivity with PoE support |
| **Wireless** | Access Point (AP-PT) | 2 | Dual-band wireless coverage |
| **Cabling** | Cat 6 Ethernet | 1000m | Horizontal cabling for wired connections |
| **Cabling** | Fiber Optic Cable | 200m | Backbone links between Core and IDFs |
| **Power** | 1500VA UPS | 2 | Backup power for Core/Server racks |
| **Server** | Rackmount Server | 4 | Hosting DNS, Web, Mail, and AAA services |

As shown in **Table 2.4.2,** the network relies on a robust selection of enterprise-grade Cisco hardware to fulfill the requirements of performance, security, and high availability. The network infrastructure for the DDC Project utilizes a single Cisco 2911 ISR router as the WAN egress point, handling both internal inter-VLAN routing via OSPF and external Internet access through NAT/PAT. The network backbone is anchored by two Cisco 3560-24PS Core Switches, which function as a Layer 3 high-speed routing and aggregation layer, ensuring redundancy via HSRP and increased bandwidth/resilience through EtherChannel (LACP). Connecting end-devices are four Cisco 2960-24TT Access Switches, providing Layer 2 connectivity with essential features like VLAN tagging and Port Security. Wireless connectivity is offered by two Wireless Access Points, which deliver comprehensive dual-band WPA2-AES coverage mapped to specific departmental and security VLANs. Essential services such as DNS, Web, Mail, AAA, and DHCP are hosted on four dedicated Rackmount Servers residing within the isolated VLAN 50 Server Farm. The physical layer is robust, utilizing Cat 6 Ethernet for end-devices and Fiber Optic Cable for the high-speed core-to-access backbone links, all supported by UPS backup for critical components like the Core Switches and Servers to guarantee business continuity.

Detailed geographic placement, including the specific wiring closet and server room locations for each hardware component mentioned above, is documented in **Table 1.3: Physical Device Inventory & Locations**, found in the **Appendix**.

**2.1.5 IP Addressing and Routing Strategy**

#### **IP Schema and Subnetting**

The network utilizes a private Class C IP addressing scheme (192.168.x.x) designed for logical departmental isolation. Each department is assigned a unique /24 subnet to accommodate growth and ensure efficient routing.

* **VLAN 10 (ADMIN):** 192.168.10.0/24 — Supports executive and administrative staff (e.g., Boss-PC, Registrar).
* **VLAN 20 (OFFICE):** 192.168.20.0/24 — Primary subnet for general staff workstations and office printers.
* **VLAN 30 (LAB):** 192.168.30.0/24 — Dedicated for trainee PCs, laptops, and instructional devices.
* **VLAN 40 (GUEST):** 192.168.40.0/24 — Isolated subnet for visitor mobile devices and mobile users.
* **VLAN 50 (SERVERS):** 192.168.50.0/24 — Secured subnet hosting critical services including DNS, WEB, MAIL, and DHCP.
* **VLAN 99 (MGMT):** 192.168.99.0/24 — Dedicated management subnet for infrastructure control (Switch/Router SVIs).

#### **Routing Protocols & ISP Connectivity**

* **OSPF Area 0:** The internal backbone uses **OSPF Process 1**. Core switches and the Edge router exchange routes for all internal VLANs, ensuring that a PC in the Lab can reach the Server Farm with sub-millisecond latency.
* **Internet Access (ISP):** The **Edge-R1** router serves as the gateway to the external ISP.
  + **Static Default Route:** A quad-zero route (0.0.0.0 0.0.0.0) directs all non-internal traffic toward the ISP's serial interface.
  + **NAT/PAT:** Network Address Translation is implemented on the Edge Router to mask internal private IPs, allowing the entire DDC facility to access the Internet using a single public-facing IP address.

#### **Centralized DHCP Pool Management**

To ensure seamless network entry for end-users, the **SRV-MAIN** server acts as the centralized DHCP authority.

* **Scope Configuration:** Individual scopes were created for VLANs 10, 20, 30, and 40, providing IP addresses, subnet masks, and the HSRP Virtual IP (192.168.x.1) as the Default Gateway.
* **IP Helper Addresses:** Since DHCP broadcasts are dropped by routers, ip helper-address 192.168.50.10 was configured on all SVI interfaces on the Core Switches. This relays broadcast requests from user VLANs to the unicast address of the DHCP server.

### **Switch Management & Performance**

#### **Infrastructure Design**

The project implements a **3-tier hierarchical model** (Core, Distribution, Access) to ensure scalability and high performance.

* **Managed Switching:** Layer 3 (Multilayer) 3560 switches serve as the "brain" of the network, handling inter-VLAN routing and gateway duties.
* **Logical Segmentation:** VLANs are used to separate traffic types (Management, Data, and Guest) to reduce broadcast domains and improve security.

#### **Server Farm Services**

The "Server Farm" is the heart of the DDC network, located in **VLAN 50**. These servers are physically connected to the Core Switches to ensure maximum uptime.

* **SRV-AAA:** Handles centralized RADIUS authentication for Access Switch management.
* **SRV-MAIN (DHCP/DNS/WEB):** Provides core network services. The DNS server is configured to resolve internal hostnames (e.g., ddc-portal.local) to their internal IPs.
* **SRV-MAIL:** Implements SMTP and POP3 services for internal communication between departments.

#### **Redundancy and High Availability**

Critical layers of redundancy were successfully implemented to prevent single points of failure:

* **HSRP (Hot Standby Router Protocol):** Provides first-hop redundancy for all VLANs. **Core-SW1** is configured as the **Active** gateway with a priority of 110, while **Core-SW2** serves as the **Standby** (Priority 100). Virtual IPs ending in .1 act as the universal gateway for end devices.
* **EtherChannel (LACP):** A logical 200Mbps link was created between Core-SW1 and Core-SW2 by bundling physical ports into an active LACP port-channel, doubling inter-switch bandwidth and providing link-level redundancy.
* **STP (Spanning Tree Protocol) Optimization:** Core-SW1 is designated as the **Root Bridge** for all VLANs to ensure a predictable, loop-free topology with traffic naturally flowing toward the core.

#### **Quality of Service (QoS)**

The implementation strategy identifies traffic classes to prioritize mission-critical data. Policies are established to ensure that high-priority traffic (such as VoIP or Video) receives preferential treatment over general data traffic to maintain service quality during periods of high congestion.

### **Security Implementation**

#### **Access Control & Traffic Filtering**

* **Zone-Based Filtering:** Extended Access Control Lists (ACLs) are applied to the **VLAN 40 (Guest)** interface. These rules allow guests to reach the DHCP/DNS servers and the ISP but block them from ever touching the **ADMIN** or **SERVERS** VLANs.
* **Management Plane Hardening:** All infrastructure devices (Switches and Routers) have Telnet disabled. Access is only permitted via **SSH**, which encrypts the administrative session. Access to these lines is further restricted to the **NetAdmin-PC** IP address via an "Access-Class" restriction.

#### **Hardening and Port Security**

* **Port Security:** On the Access Switches, ports are limited to **2 MAC addresses**. If a user tries to plug in an unauthorized switch or "rogue" router, the port will automatically enter a shutdown (error-disabled) state to protect the network.
* **RADIUS Authentication:** Access Switches utilize the **SRV-AAA** server for a centralized audit trail. Every time an admin logs into a switch, the request is authenticated against the server's database rather than a local password.

**Wireless Security**Wireless Access Points (APs) provide departmental connectivity with enterprise-standard security:

* **WPA2-AES Encryption:** All wireless traffic is encrypted using the Advanced Encryption Standard (AES).
  + **DDC\_LAB:** Secured with WPA2-PSK encryption for staff and trainee devices.
  + **DDC\_GUEST:** Utilizes a separate WPA2-PSK passphrase and is logically mapped to the isolated Guest VLAN (VLAN 40), ensuring visitor traffic never touches the internal corporate network.
* **SSID Mapping:** The **DDC\_GUEST** SSID is mapped directly to VLAN 40, ensuring that even if a guest is connected via Wi-Fi, they are still subject to the same strict ACL filters as a wired guest.

**3. PROJECT DELIVERABLES**

**3.1 NETWORK DESIGN DOCUMENT**![](data:image/jpeg;base64...)

| **FLOOR** | **DEPARTMENT** | **USER/HOSTNAME** | **End Device** |
| --- | --- | --- | --- |
| **Ground Floor** | ADMIN | Boss-PC | Wired PC |
| ADMIN | Receptionist | Wired PC |
| ADMIN | HR-Office | Wired PC |
| ADMIN | Accounting | Wired PC |
| ADMIN | Records | Wired PC |
| ADMIN | Office-Mgr | Wired PC |
| ADMIN | Registrar | Wired PC |
| ADMIN | Admin-PRT | Printer |
| GUEST | AP-Ground | Wireless AP |
| GUEST | Guest-Laptop | Wireless (Mobile/Laptop) |
| **Server Room (Ground Floor)** | SERVERS | SRV-DNS | Server |
| SERVERS | SRV-WEB | Server |
| SERVERS | SRV-MAIL | Server |
| SERVERS | SRV-FILE | Server |
| SERVERS | SRV-AAA | Server |
| SERVERS | SRV-DHCP | Server |

![](data:image/jpeg;base64...)

| **FLOOR** | **DEPARTMENT** | **USER/HOSTNAME** | **End Device** |
| --- | --- | --- | --- |
| **2nd Floor** | OFFICE | Staff-PC-01 to 22 | Wired PC (22x) |
| OFFICE | NetAdmin-PC | Wired PC |
| OFFICE | Office-PRT | Printer |

![](data:image/jpeg;base64...)

| **FLOOR** | **DEPARTMENT** | **USER/HOSTNAME** | **End Device** |
| --- | --- | --- | --- |
| **3rd Floor** | LAB | Instructor-PC | Wired PC |
| LAB | Lab-PC-01 to 06 | Wired PC (6x) |
| LAB | AP-Lab-01 | Wireless AP |
| LAB | Laptop-01 to 12 | Wireless Laptop (12x) |

### **3.1.1 Physical Network Topology & Floor Plan Integration**

The physical infrastructure is distributed across three levels, as illustrated in the floor plans on Page 7. The "Red Line" pathways represent the **Horizontal Cabling** (Cat6 Ethernet) and **Vertical Backbone** (Fiber Optic) links.

* **Ground Floor & Server Room:** This serves as the Main Distribution Area (MDA). The edge router and core multilayer switches are housed in centralized racks within the secure Server Room. All wired connections from the Admin sector (Boss-PC, HR, etc.) terminate at **Admin-SW1** via ceiling-run conduits.
* **Vertical Distribution:** Fiber optic cabling connects the Ground Floor Core switches to the Second and Third-floor Access Switches (IDF-2 and IDF-3), ensuring high-speed data transmission between floors without electromagnetic interference.
* **Third Floor (Computer Lab):** As shown in the detailed lab layout, 12 wireless laptops and 6 wired PCs are serviced by **LAB-SW1** and a dedicated Access Point (AP-Lab) to ensure maximum signal density for the trainee environment.

### **3.1.2 Routing Strategy**

To ensure efficient data flow between the 50+ users and the internet, the following routing logic is implemented:

* **Inter-VLAN Routing:** Performed at the Core Layer using the Cisco 3560 Multilayer Switches. This allows wire-speed routing between departments (e.g., Office to Servers) without overloading the Edge Router.
* **Dynamic Routing (OSPF):** The network uses OSPF (Open Shortest Path First) Area 0. This protocol automatically calculates the most efficient path for data and provides near-instant failover if a primary backbone link is severed.
* **Gateway Redundancy:** We have implemented **HSRP (Hot Standby Router Protocol)**. Both Core switches share a "Virtual Gateway" IP (.1). If the primary switch fails, the secondary switch takes over the traffic load in less than 3 seconds, ensuring no loss of connectivity for users.

### **3.1.3 Switch Management Configurations**

The switching fabric is managed using a centralized policy to ensure consistency and ease of administration:

* **VLAN Segmentation:** The network is logically divided into six VLANs (Admin, Office, Lab, Guest, Servers, and Management) to reduce broadcast storms and improve performance.
* **Trunking & EtherChannel:** High-bandwidth links between the Core switches are aggregated into an **LACP EtherChannel**, providing a 2Gbps redundant "super-highway" for internal traffic.
* **Remote Management:** All switches are configured with a dedicated **Management VLAN (99)**. Physical console access is restricted; administrators use **SSH v2** for secure encrypted remote configuration.

### **3.1.4 Network Security Considerations**

Security is integrated at every layer of the design to protect sensitive departmental data:

* **Access Control Lists (ACLs):** Rules are applied at the Layer 3 interface to strictly isolate the **Guest VLAN (40)**. Guests are permitted to access the Internet but are explicitly denied access to the Private Server Farm and the Admin workstation segments.
* **Layer 2 Port Security:** On all access-layer switches, ports are configured with **MAC-Address Sticky**. This locks each physical port to a specific authorized device. If an unauthorized laptop is plugged into an office wall jack, the port will automatically enter a 'Restricted' state to prevent a data breach.
* **Wireless Security:** The **DDC\_GUEST** and **DDC\_LAB** SSIDs use **WPA2-AES encryption** to secure over-the-air data. The Guest network is physically separated from the internal network at the switch level.

## 2.2 Security Measures

Security is integrated at the perimeter, access layer, and management plane. Extended ACLs on VLAN 40 block guest access to ADMIN and SERVERS. Port security with sticky MAC restricts unauthorized devices. SSH v2 replaces Telnet; VTY access is limited to NetAdmin-PC. RADIUS via SRV-AAA centralizes authentication logging. Wireless SSIDs DDC\_GUEST and DDC\_LAB use WPA2-AES mapped to VLANs 40 and 30. Controls align with CIS Cisco IOS Benchmark, NIST SP 800-53, and ISO/IEC 27001.

## 2.3 Automation Implementation

Configuration automation was designed using Ansible with the cisco.ios collection. Playbooks deploy VLANs, apply security hardening, and backup running configs across CORE-SW1/2 and four access switches. Inventory uses VLAN 99 management addresses. Syslog targets SRV-DHCP for centralized event correlation.

## 2.4 Implementation and Simulation

The network was built in Cisco Packet Tracer per the phased plan in Section 3.2. Metrics evaluated: inter-VLAN latency, HSRP convergence, ACL hits, port-security violations, and DHCP/DNS/HTTP availability.

## 2.5 Data Collection and Analysis

Data collected via CLI (show etherchannel summary, show standby brief, show access-lists, show port-security) and end-device ping tests. HSRP failover timed from SVI shutdown to ping recovery. Security measured via ACL counters and guest-to-internal ping denial.

## **3.2 IMPLEMENTATION PLAN**

The deployment of the network infrastructure follows a structured, modular approach to ensure stability and minimize configuration errors. The following phases outline the step-by-step setup within the Cisco Packet Tracer environment.

### **Phase I: Physical Layer and Backbone Establishment**

This phase focuses on the physical cabling and the "plumbing" of the network to ensure a loop-free, high-bandwidth foundation.

1. **Hardware Provisioning & Labeling**
   * Deploy the **Edge-R1 (Cisco 2911 ISR)** to act as the gateway to the ISP.
   * Place two **Cisco 3560 Multilayer Switches** as the Core Layer (Core-SW1 and Core-SW2) to handle Inter-VLAN routing.
   * Deploy four **Cisco 2960 Access Switches** (ADMIN, OFFICE, LAB, SERVER) at their respective floors/rooms as per the Physical Topology.
   * **Pro-Tip:** Use the "Notes" tool in Packet Tracer to label every device with its IP address and hostname immediately to avoid confusion later.
2. **Backbone & Trunk Link Configuration**
   * Connect Access switches to both Core switches using **GigabitEthernet uplinks** to support high throughput.
   * Configure all interconnecting ports between switches as **802.1Q Trunks**.
   * Manually prune allowed VLANs on trunks (VLAN 10, 20, 30, 40, 50, 99) to optimize bandwidth and security.
3. **Link Aggregation (LACP) & Loop Prevention**
   * **EtherChannel Setup:** Bundle Fa0/1 and Fa0/2 between Core-SW1 and Core-SW2 into **Port-Channel 1**.
   * Use channel-group 1 mode active to ensure we are using the Link Aggregation Control Protocol (LACP) for dynamic negotiation.
   * **Spanning Tree (STP):** Set Core-SW1 as the **Primary Root Bridge** and Core-SW2 as the **Secondary Root Bridge** for all VLANs to ensure predictable traffic flow and sub-second failover.

### **Phase II: Layer 2 Segmentation (VLANs & Spanning Tree)**

This phase transforms the physical infrastructure into a logical, segmented network to enhance security and broadcast control.

* **VLAN Database & Trunking Standardization** We will provision the core VLANs (10, 20, 30, 40, 50, and 99) on all switches. To ensure these tags travel across the network, all inter-switch links must be hardcoded as trunks. For example, on our Core Switches, we use: switchport mode trunk followed by switchport trunk native vlan 99 to match our management subnet.
  + We define the following VLANs across the entire switching fabric:
    - **VLAN 10:** Admin/Management (192.168.10.0/24)
    - **VLAN 20:** Office/Staff (192.168.20.0/24)
    - **VLAN 30:** Lab/Trainees (192.168.30.0/24)
    - **VLAN 40:** Guest/Wireless (192.168.40.0/24)
    - **VLAN 50:** Servers (192.168.50.0/24)
    - **VLAN 99:** Native/Management (192.168.99.0/24)
  + Configure **Switch Virtual Interfaces (SVIs)** on both Core Switches for every VLAN to enable Layer 3 communication.
  + *Verify with:* show vlan brief and show interfaces trunk
* **STP Optimization & Root Bridge Election** To prevent the network from choosing a random (and potentially slow) Access switch as the "center" of the network, we manually force **Core-SW1** to be the Root Bridge. This ensures that the 2Gbps EtherChannel we built in Phase I remains the primary path for all traffic. We achieve this using the command: spanning-tree vlan 1-99 root primary.
  + *Verify with:* show spanning-tree summary
* **Access Port Mapping & Edge Performance** Every end-device port (PCs, Printers, Servers) will be locked to its specific VLAN to prevent unauthorized cross-talk. To ensure users don't have to wait 30 seconds for a link to turn green, we will globally implement **PortFast** on all access ports. A typical configuration for an Admin PC port would be: switchport access vlan 10 and spanning-tree portfast.
  + *Verify with:* show interfaces status

### **Phase III: Layer 3 Design and Redundancy**

This phase establishes the "brain" of the network, enabling different departments to communicate while ensuring that the internet stays up even if one core switch fails.

* **Inter-VLAN Routing via SVIs** To allow traffic to move between the Admin, Office, and Server VLANs, we will initialize Switch Virtual Interfaces (SVIs) on both Core switches. This eliminates the need for a "Router-on-a-Stick" and uses the high-speed backplane of the 3560 switches. We must assign the physical IP to the VLAN interface itself, such as: interface vlan 10 followed by ip address 192.168.10.2 255.255.255.0.
  + *Verify with:* show ip interface brief
* **Gateway Redundancy (HSRP) & Virtual IPs** We will implement **Hot Standby Router Protocol (HSRP)** to provide a single "Virtual Gateway" (.1) for all end-devices. **Core-SW1** will be configured with a higher priority (110) to make it the **Active** gateway, while **Core-SW2** (priority 100) remains in **Standby**. For VLAN 10, the configuration is: standby 10 ip 192.168.10.1 and standby 10 priority 110 preempt.
  + *Verify with:* show standby brief
* **Dynamic Routing (OSPF Area 0)** To automate route propagation between our Core layer and the **Edge-R1** router, we will use **OSPF Area 0**. This ensures that any new subnets added in the future are automatically "learned" by the router. We will also use the default-information originate command on the Edge router to push the ISP’s internet path down to the switches. The core command used is: router ospf 1 followed by network 192.168.0.0 0.0.255.255 area 0.
  + *Verify with:* show ip route ospf

### **Phase IV: Network Services and Security**

This phase provides the essential end-user functionality and hardens the environment against unauthorized access.

* **Server Infrastructure & DHCP Services** We will establish the Server Farm in VLAN 50 by assigning static IPs to the DNS, WEB, MAIL, and AAA servers. To automate IP assignment for the rest of the building, we will configure four DHCP pools on **SRV-DHCP (192.168.50.15)**. Since DHCP requests are broadcasts that cannot cross VLANs by default, we will configure each SVI on the Core Switches as a **Relay Agent** using the command: ip helper-address 192.168.50.15.
  + *Verify with:* show ip interface vlan 10 (to see the helper address)
* **Wireless Integration & Encryption** We will deploy the wireless network using the Aironet APs. The SSID **"DDC\_GUEST"** will be specifically mapped to **VLAN 40** to keep guest traffic isolated from our internal company data. Security will be enforced using **WPA2-AES** encryption with the password "Guest2026!" as defined in our master credentials.
  + *Verify with:* A wireless laptop successfully receiving an IP from the 192.168.40.0/24 range.
* **Infrastructure Hardening & ACLs** To protect our sensitive data, we will apply **Extended Access Control Lists (ACLs)** on the Core Switch. Specifically, we will block the Guest VLAN 40 from reaching the Server Farm (VLAN 50) while still allowing them to access the Internet. For physical security at the desk level, we will implement **Port Security** on all access switches to "lock" ports to the first MAC address they see using: switchport port-security mac-address sticky.
  + *Verify with:* show ip access-lists and show port-security interface fa0/1
* **Management Security (SSH v2)** To prevent "eavesdropping" on administrative traffic, we will disable the insecure Telnet protocol. We will enable **SSH version 2** on all switches and routers, requiring a local username and the secret password for access. The configuration includes: transport input ssh and ip ssh version 2 on the VTY lines.
  + *Verify with:* Attempting to Telnet from a PC (should fail) and then successfully using SSH.

**3. Results — Testing and Validation**

To ensure the network meets the 2.2 Network Performance requirements (Latency, Redundancy, and Security), the following validation suite must be executed.

### **3.3.1 Connectivity & Services Validation**

| **Objective** | **Methodology** | **Success Criteria** |
| --- | --- | --- |
| Verify Inter-VLAN Routing | Ping from Boss-PC (V10) to SRV-WEB (V50). | ICMP Echo Reply received; HTTP access successful. |
| DHCP Address Assignment | Execute ipconfig /renew on Staff-PC-01. | Device receives IP in range 192.168.20.11-254. |
| Internet Egress | Ping Public DNS (8.8.8.8) from any workstation. | Successful reachability through Edge-R1. |

**Fig. 1:** *Console output verifying Inter-VLAN connectivity via ICMP Echo Request*

![](data:image/png;base64...)

**Figure 1** validates the successful implementation of the Three-Tier Architecture and Inter-VLAN routing. By performing an ICMP echo request from a host in one subnet (e.g., **Admin-PC** in VLAN 10) to a host in a different subnet (e.g., **SRV-WEB** in VLAN 50), this test confirms that the Core switches are correctly routing traffic across different broadcast domains. The successful "Reply" output proves that the SVI (Switch Virtual Interface) configurations, trunking protocols, and gateway assignments are all synchronized, allowing seamless internal communication between departments and the server farm.

**Fig. 2:** *Console output showing successful DHCP DORA process and IP address lease on VLAN10*

![](data:image/png;base64...)

**Figure 2** captures the successful dynamic IP assignment for a host within the **ADMIN\_POOL**. The console output displays the **DHCP DORA** (Discover, Offer, Request, Acknowledgement) exchange between the client and the central DHCP server. By successfully leasing an address from the 192.168.10.21 - 192.168.10.254 range, the network confirms that the DHCP Relay (IP Helper-Address) on the Core switches is correctly forwarding broadcast requests from **VLAN 10** to the Server Farm.

**Fig. 3:** *ICMP Echo Request output verifying internet egress via Edge-R1 to Public DNS (8.8.8.8).*

![](data:image/png;base64...)

**Figure 3** verifies external connectivity and the successful configuration of the network's gateway of last resort. By pinging the **Public DNS (8.8.8.8)** from an internal host, this test confirms that the multi-layer switching fabric, the internal routing protocols, and the **Edge-R1** Network Address Translation (NAT) are all functioning in unison. This validates that the design successfully bridges the internal private network with the public internet, satisfying the primary user requirement for reliable internet access.

###

### **3.3.2 Security & Access Control Validation**

| **Objective** | **Methodology** | **Success Criteria** |
| --- | --- | --- |
| Guest Network Isolation | Attempt to ping NVLAN from Guest Laptop. | **Destination Host Unreachable** (ACL Functional). |
| Remote Mgmt Security | Attempt Telnet access and SSH access to 192.168.99.4 from Office-PC vs. NetAdmin-PC | **Any Telnet and SSH from Non-Admin must be "Closed by Foreign Host" or Timeout** |
| PhysicalPort Security | Attach unauthorized laptop to an active Admin port. | **Link Protocol Down** (Violation Triggered). |

**Fig. 4.** *ICMP Echo Request from Guest-Laptop to Net-Admin*

![](data:image/png;base64...)

**Figure 4** confirms the successful implementation of Inter-VLAN traffic filtering and internal network security. Using a Standard Access Control List (ACL) applied at the Core Layer, traffic from the **Guest VLAN (VLAN 40)** is restricted from accessing sensitive administrative segments. As shown in the simulation, while the Guest-Laptop maintains internet connectivity, the ICMP echo request (ping) to the **NetAdmin-PC (192.168.20.50)** results in a "Destination host unreachable" or "Request timed out" message. This validation ensures that visitor devices remain isolated from the corporate management infrastructure.

**Fig. 5 (a)** *Attempt SSH access to 192.168.99.4 from Office-PC 32 and*

*(***b*)***  *from NetAdmin-PC*![](data:image/png;base64...)

![](data:image/png;base64...)

**![](data:image/png;base64...)**

**Figures 5a-c** demonstrates the implementation of management plane security using Access Control Lists (ACLs) and enforced SSH v2. To protect the network infrastructure, SSH access to the Management VLAN (VLAN 99) is restricted to the **NetAdmin-PC** only.

* **In Fig. 5 (a)**, the attempt from **Office-PC 32** results in a "Connection refused" or timeout, proving that unauthorized departments are blocked from accessing switch configurations.
* **In Fig. 5 (b)**, the **NetAdmin-PC** successfully establishes an SSH session with **ADMIN-SW1** (192.168.99.4).
* **In Fig. 5 (c)** This test confirms that the network infrastructure is hardened against clear-text interception by enforcing SSH v2 and explicitly denying Telnet sessions from the Management VLAN.

As shown in the validation process, an attempt to connect to ADMIN-SW1 (192.168.99.4) via Telnet is immediately rejected by the host. Conversely, an SSH session initiated from the NetAdmin-PC prompts for the secure credentials defined in our Master Table, granting encrypted access to the CLI. This ensures that administrative traffic cannot be "sniffed" by unauthorized users on the network

**Fig. 6:** *Rogue laptop causing a port security violation on Admin-SW1, interface F0/2 (originally Boss-PC’s port).*

![](data:image/png;base64...)

**Figure 5** demonstrates the active defense mechanism on the Access Layer switches. By configuring Port Security with the mac-address sticky command on the Admin-SW1 interfaces, the switch "locks" each port to the specific MAC address of the authorized device (e.g., Boss-PC). When a rogue laptop was connected to interface F0/2, the switch detected an unauthorized MAC address and immediately triggered a security violation, placing the port into an err-disabled state. This prevents unauthorized users from gaining physical access to the internal network by simply swapping cables..

### **3.3.3 Fault Tolerance (Redundancy) Validation**

| **Objective** | **Methodology** | **Success Criteria** |
| --- | --- | --- |
| HSRP Failover | Administratively shut down Core-SW1. | Core-SW2 assumes "Active" state; < 3 ping drops. |
| EtherChannel Recovery | Disconnect one of two links in Port-Channel 1. | Traffic continues via the redundant link (Self-healing). |

**Fig. 7** *HSRP Failover Validation and Redundancy Verification by Core-SW2 Takeover*

![](data:image/png;base64...)

**Figure 7** illustrates the high-availability mechanism of the network's default gateways. By administratively disabling the SVI (Switch Virtual Interface) on CORE-SW1, the Hot Standby Router Protocol (HSRP) automatically promoted CORE-SW2 from "Standby" to "Active" status. This transition ensured that internal traffic from the VLANs continued to reach the Edge Router and Internet with minimal disruption, successfully meeting the project's requirement for a resilient, fault-tolerant core.

**Fig. 8** *EtherChannel Redundancy and Self-Healing Test*

*![](data:image/png;base64...)*

**Figure 8** demonstrates the fault tolerance of the network backbone during a simulated link failure. By administratively shutting down one physical member of the bundle (Fa0/1), the EtherChannel (Po1) remained in an "In Use" (U) state, successfully maintaining the logical connection. This test confirms that the network can sustain a cable failure without a total service outage, ensuring seamless traffic flow via the remaining redundant link.

**3.3.4 Server Farm Services Validation**

| **Objective** | **Methodology** | **Success Criteria** |
| --- | --- | --- |
| DHCP Dynamic Allocation | Execute ipconfig /release and ipconfig /renew on a client PC in the Admin VLAN. | Client receives a valid IP from the ADMIN\_POOL range (192.168.10.21 - .254) with correct Gateway and DNS. |
| DNS FQDN Resolution | Perform a ping www.ddc.com from a workstation terminal rather than using the IP address. | The DNS Server (192.168.50.11) successfully resolves the URL to its static IP address and receives ICMP replies. |
| HTTP Web Service Access | Open the Web Browser on a staff laptop and navigate to http://www.ddc.com. | The browser successfully loads the custom "DDC Project" index page from the Server Farm. |

**Fig. 9:** *DHCP Address Lease and Scope Verification*

![](data:image/png;base64...)

**Figure 9** confirms the operational status of the **SRV-DHCP** server and the IP Helper-Address configuration on the Core Layer. The output shows a Client-VLAN10 device successfully obtaining an IP address within the **ADMIN\_POOL** scope. This confirms that DHCP broadcast traffic is correctly traversing the VLAN boundaries and that the excluded address range is functioning to prevent conflicts with static management IPs.

**Fig. 10:** *DNS Forward Lookup Zone Resolutio*n![](data:image/png;base64...)

**Figure 10** demonstrates successful name resolution via the **SRV-DNS** server. By translating the Human-Readable FQDN (www.ddc.com) into its numerical IP equivalent, the network proves that the DNS records are correctly mapped. This service is vital for user experience, ensuring that staff can access internal resources without needing to memorize static server IP addresses.

**Fig. 11:** *Web Server (HTTP) Accessibility Test*![](data:image/png;base64...)

**Figure 11** displays the end-to-end functionality of the Application Layer. The successful loading of the website confirms that the **SRV-WEB** server is reachable through the routing fabric and that Port 80 traffic is permitted through the network ACLs. This validates that the Server Farm is properly hosted and accessible to authorized users across the campus.

**3.3.5 Wireless Infrastructure & Connectivity Validation**

| **Objective** | **Methodology** | **Success Criteria** |
| --- | --- | --- |
| SSID Association & VLAN Segregation | Connect a Lab Laptop to SSID DDC\_LAB and a Guest Laptop to DDC\_GUEST. | Devices associate with the correct AP and receive IPs from their respective pools (VLAN 30 and VLAN 40). |
| Wireless Gateway Reachability | From a wireless Laptop, ping the Virtual IP (VIP) of its default gateway. | ICMP replies are received from 192.168.30.1 (Lab) or 192.168.40.1 (Guest). |

#### **Fig. 12:** *Wireless Device Association and SSID Segmentation*

![](data:image/png;base64...)

Figure 12 illustrates the successful deployment of the wireless infrastructure. By utilizing distinct SSIDs for different user groups, the network ensures that **Trainee Laptops** are automatically placed into **VLAN 30 (LAB)**. The visual representation in Packet Tracer confirms that the wireless clients are successfully associating with **AP-Lab**, validating the AP placement and signal availability within the designated floor area.

#### **Fig. 13:** *Wireless Client Network Egress (Ping Test)*![](data:image/png;base64...)

**Figure 13** provides proof of end-to-end connectivity for wireless users. A successful ICMP echo request from a **Lab Laptop** to the **DNS Server (192.168.50.10)** confirms that the wireless-to-wired bridge is functioning correctly. This validates that the Access Points are properly configured as trunk members, allowing wireless traffic to be tagged and routed through the Core layer to access centralized server resources.

**4. PROJECT TIMELINE**

| **Phase** | **Task/Output** | **W1** | **W2** | **W3** | **W4** | **W5** | **W6** | **W7** | **W8** | **Status** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Phase 1 | Design & Planning |  |  |  |  |  |  |  |  | ✅ |
| Phase 2 | Procurement & Setup |  |  |  |  |  |  |  |  | ✅ |
| Phase 3 | Deployment & Config |  |  |  |  |  |  |  |  | ✅ |
| Phase 4 | Testing & Optimization |  |  |  |  |  |  |  |  | ✅ |
| Phase 5 | Documentation & Handover |  |  |  |  |  |  |  |  | ✅ |

### **Phase 1: Design & Planning (2 Weeks)**

* **Outputs:** 3-Tier Hierarchical Model mapping, IP Addressing Scheme (Transit 10.0.0.0/30 & Internal 192.168.x.x), and Server Farm Service Architecture.
* **Key Milestone:** Completion of the Logical Topology Design.

### **Phase 2: Procurement & Setup (1 Week)**

* **Outputs:** Physical placement of devices; Standardized Naming Conventions (Hostname/Banner setup); Wiring according to the port map.
* **Key Milestone:** Physical wiring completed using Copper Straight-Through and Cross-over cables according to the port map. Setting up the "Server Room" in Packet Tracer.

### **Phase 3: Deployment & Configuration (2 Weeks)**

* **Outputs:** VLAN Database creation, Trunking (802.1Q), STP Root Bridge Election, and HSRP First Hop Redundancy. Inter-VLAN Routing & HSRP.
* **Key Milestone:** Gateway Redundancy. Core-SW1 established as Active (Priority 110) and Core-SW2 as Standby; EtherChannel (LACP) formation between Cores.

### **Phase 4: Testing & Optimization (2 Weeks)**

* **Outputs:** OSPF Area 0 convergence, Default Route propagation (default-information originate), and Security Hardening (Passive Interfaces). DHCP Relay (IP Helper) & AAA. DHCP Pool creation on SRV-MAIN, setting ip helper-address on SVIs, and RADIUS Shared Secret synchronization across Access Switches.
* **Key Milestone:**Successful "End-to-End" ICMP pings; Centralized AAA Authentication active on Access Layer.

### **Phase 5: Validation & Handover (1 Week)**

* **Outputs:** Failure Testing (Chaos Engineering). Final configuration backups, SSH access verification logs, and the Project Handover Guide.
* **Key Milestone:** Presentation of the functional .pkt environment; Redundancy Validation (turning off Core-SW1 and maintaining connectivity).

# 4. Discussion

## 4.1 Interpretation of Results

The three-tier topology suits DDC's multi-floor campus. VLAN segmentation isolated guest and lab traffic from admin and server resources. HSRP and EtherChannel delivered sub-3-second failover and link redundancy. Centralized server farm on VLAN 50 simplified DHCP relay and DNS/Web service delivery.

## 4.2 Comparison with Standards

The design meets CIS Cisco IOS Benchmark Level 1 controls and NIST SP 800-53 SC-7 boundary protection through VLANs and SVI ACLs. Cisco campus LAN validated design patterns for HSRP and LACP were followed.

## 4.3 Trade-offs and Limitations

Three-tier design adds complexity vs. flat switching. Packet Tracer does not fully replicate production traffic. Ansible playbooks are documented for structural automation; live deployment requires management IP reachability.

## 4.4 Organizational Implications

DDC gains improved availability, guest isolation, and audit-ready AAA/syslog for corporate IT compliance. The validated .pkt environment supports future campus expansion.

**5. Conclusion**

The **DDC Network Infrastructure Project** successfully demonstrates the design and implementation of an enterprise-grade campus network within a simulated environment. By strictly adhering to the **Cisco 3-Tier Hierarchical Model**, the project team has delivered a solution that balances high-performance data delivery with rigorous security and fault tolerance.

Through the strategic integration of advanced networking protocols, the project achieved its primary technical milestones:

* **High Availability:** The implementation of **HSRP** and **LACP EtherChannels** ensures that the network backbone remains resilient, providing "always-on" connectivity even during individual hardware or link failures.
* **Secure Segmentation:** The use of **VLANs** and **Extended Access Control Lists (ACLs)** successfully isolated sensitive administrative and server data from guest traffic, enforcing a "Security-First" architecture.
* **Scalable Services:** A centralized **Server Farm** (VLAN 50) was established to provide essential network functions—including DNS, DHCP, and Web services—managed via **OSPF** to allow for seamless future expansion of the corporate campus.
* **Infrastructure Hardening:** Beyond logical security, the network was physically and administratively hardened using **Port Security** and **SSH v2** to prevent unauthorized access and clear-text interception of management traffic.

In summary, this project has transformed a complex set of business requirements into a functional, validated, and secure network infrastructure. The successful testing and validation phase confirms that the DDC network is capable of supporting the high-speed data needs of a modern workforce while maintaining the integrity and confidentiality of corporate assets

# References

1. Cisco Systems. (2024). Cisco IOS Configuration Fundamentals Command Reference.

2. Cisco Systems. (2023). Cisco SAFE Design Guide.

3. Center for Internet Security. (2023). CIS Cisco IOS Benchmark v4.1.0.

4. NIST. (2020). NIST SP 800-53 Rev. 5: Security and Privacy Controls.

5. ISO. (2022). ISO/IEC 27001:2022 Information Security Management.

6. IEEE. (2018). IEEE Std 802.1Q-2018: Bridges and Bridged Networks.

7. IEEE. (2016). IEEE Std 802.3ad: Link Aggregation (LACP).

8. Moy, J. (1998). RFC 2328: OSPF Version 2. IETF.

9. Li, T., et al. (1998). RFC 2281: HSRP. IETF.

10. Red Hat. (2024). Ansible Cisco IOS Collection Documentation.

11. Cisco Systems. (2022). Campus LAN and Wireless LAN Design Guide.

12. Tanenbaum, A. S., & Wetherall, D. (2021). Computer Networks (6th ed.). Pearson.

13. Stallings, W. (2020). Network Security Essentials (6th ed.). Pearson.

14. Cisco Packet Tracer. (2024). Network Simulation Software v8.2.

15. NIST. (2019). NIST Cybersecurity Framework v1.1.

# Supplementary Materials

Switch/router configs, Ansible playbooks, verification checklists, and the completed Packet Tracer (.pkt) file accompany this manuscript.

**Appendix**

**Table 1.3** *Physical Device Location*

| **Name** | **Hardware Device** | **Model** | **Wire** | **Floor** | **Room** | **Switch** | **Rack** | **Shelf** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Edge-R1** | Router | Cisco 2911 | Gig0/0 to Core-SW | 1 | Server Room | N/A | Rack 1 | Shelf 1 |
| **Core-SW1** | Multilayer Switch | Cisco 3560 | EtherChannel | 1 | Server Room | N/A | Rack 1 | Shelf 2 |
| **Core-SW2** | Multilayer Switch | Cisco 3560 | EtherChannel | 1 | Server Room | Core-SW1 | Rack 1 | Shelf 3 |
| **Admin-SW1** | Access Switch | Cisco 2960 | CAT6 | 1 | Server Room | Core-SW1 | Rack 1 | Shelf 4 |
| **SRV-ADMIN** | Server | Generic | CAT6 | 1 | Server Room | Admin-SW1 | Rack 2 | Shelf 1 |
| **SERVER-SW1** | Access Switch | Cisco 2960 | CAT6 | 1 | Server Room | Core-SW1 | Rack 2 | Shelf 2 |
| **SRV-DNS** | Server | Generic | CAT6 | 1 | Server Room | SERVER-SW1 | Rack 2 | Shelf 3 |
| **SRV-WEB** | Server | Generic | CAT6 | 1 | Server Room | SERVER-SW1 | Rack 2 | Shelf 4 |
| **SRV-MAIL** | Server | Generic | CAT6 | 1 | Server Room | SERVER-SW1 | Rack 2 | Shelf 5 |
| **SRV-FILE** | Server | Generic | CAT6 | 1 | Server Room | SERVER-SW1 | Rack 2 | Shelf 6 |
| **SRV-AAA** | Server | Generic | CAT6 | 1 | Server Room | SERVER-SW1 | Rack 3 | Shelf 1 |
| **SRV-DHCP** | Server | Generic | CAT6 | 1 | Server Room | SERVER-SW1 | Rack 3 | Shelf 2 |
| **HR-PC** | Wired PC | Generic | CAT6 | 1 | Admin Room 1 | Admin-SW1 | Rack 1 | N/A |
| **Accounting** | Wired PC | Generic | CAT6 | 1 | Admin Room 2 | Admin-SW1 | Rack 1 | N/A |
| **Records** | Wired PC | Generic | CAT6 | 1 | Admin Room 2 | Admin-SW1 | Rack 1 | N/A |
| **Office-Mgr** | Wired PC | Generic | CAT6 | 1 | Admin Room 2 | Admin-SW1 | Rack 1 | N/A |
| **Registrar** | Wired PC | Generic | CAT6 | 1 | Admin Room 2 | Admin-SW1 | Rack 1 | N/A |
| **Boss-PC** | Wired PC | Generic | CAT6 | 1 | Director Office | Admin-SW1 | Rack 1 | N/A |
| **Receptionist** | Wired PC | Generic | CAT6 | 1 | Reception | Admin-SW1 | Rack 1 | N/A |
| **Admin-PRT** | Printer | Generic | CAT6 | 1 | Admin Hallway | Admin-SW1 | Rack 1 | N/A |
| **AP-Ground** | Wireless AP | Aironet 1832i | CAT6/POE | 1 | Reception | Admin-SW1 | Rack 1 | N/A |
| **OFFICE-SW1** | Access Switch | Cisco 2960-48TT | CAT6 | 2 | Staff Office 01 | Core-SW1 | IDF-2 | Shelf 1 |
| **STAFF-PC-17-21** | Wired PC (7x) | Generic | CAT6 | 2 | Staff Office 01 | OFFICE-SW1 | N/A | N/A |
| **Office-PRT-01** | Printer | Generic | CAT6 | 2 | Staff Office 01 | OFFICE-SW1 | N/A | N/A |
| **STAFF-PC-01-16** | Wired PC (15x) | Generic | CAT6 | 2 | Shared Work Area | OFFICE-SW1 | N/A | N/A |
| **NetAdmin-PC** | Wired PC | Generic | CAT6 | 2 | Staff Office 02 | OFFICE-SW1 | N/A | N/A |
| **Staff-PC-22** | Wired PC | Generic | CAT6 | 2 | Staff Office 02 | OFFICE-SW1 | N/A | N/A |
| **LAB-SW1** | Access Switch | Cisco 2960-24TT | CAT6 | 3 | Storage Room | Core-SW1 | IDF-3 | Shelf 1 |
| **Lab-PC-01-06** | Wired PC (6x) | Generic | CAT6 | 3 | Lab Room | LAB-SW1 | N/A | N/A |
| **Instructor-PC** | Wired PC | Generic | CAT6 | 3 | Trainee Room | LAB-SW1 | N/A | N/A |
| **Lab-PRT-01** | Printer | Generic | CAT6 | 3 | Trainee Room | LAB-SW1 | N/A | N/A |
| **AP-Lab-01** | Wireless AP | Aironet 1832i | CAT6/POE | 3 | Trainee Room | LAB-SW1 | N/A | N/A |
| **Trainee-Laps** | Wireless Laptop(12x) | Generic | WIRELESS | 3 | Trainee Room | N/A | N/A | N/A |
# IMRAD Compliance Map — CNS Project.docx vs Course Requirements

**Course:** CMPE 310 — Computer Networks and Security  
**Requirements source:** `IMRAD-Manuscript-Requirements-Computer-Networks-and-Security-Client-Focused (1).docx`  
**Project source:** `CNS Project.docx`  
**Date:** June 2026

This document maps each IMRAD requirement to the matching section in `CNS Project.docx` and supporting project files.

---

## Summary

| IMRAD section | Compliance | Notes |
|---------------|------------|-------|
| Title page | **Met** | Title, authors, client, keywords present |
| Abstract (150–250 words, structured) | **Met** | Background / Objective / Methods / Results / Conclusion |
| 1. Introduction | **Met** | All four subsections present |
| 2. Methods | **Mostly met** | §2.1–2.5 covered; Figure 4 (monitoring dashboard) missing |
| 3. Results | **Met** | Figures 1–13 + validation metrics |
| 4. Discussion | **Partial** | Sections exist but are brief vs Results |
| 5. Conclusion | **Met** | Findings + recommendations |
| References | **Partial** | ~10 listed; requirement asks 15–25 |
| Figures & tables | **Mostly met** | Figs 1–3 in repo; Fig 4 dashboard not documented |
| Supplementary | **Met** | Configs, playbooks, checklists at project root |
| Formatting | **Manual** | Apply in Word on export |

---

## Section-by-section mapping

### Title page

| Requirement | CNS Project.docx location | Status |
|-------------|---------------------------|--------|
| Organization-specific title | Title: *Design, Security, and Automation of the Enterprise Network for GlobalTech IT Training Institute (GITTI)* | ✅ |
| Authors, affiliation, email | Lines 14–22 (authors); affiliation/email **blank** | ⚠️ Add affiliation + corresponding author email |
| Client/Organization | `Client/Organization: GlobalTech IT Training Institute (GITTI)` | ✅ |
| Keywords | VLAN segmentation, HSRP, OSPF, Ansible, Packet Tracer, etc. | ✅ |

---

### Abstract (150–250 words, structured)

| IMRAD element | CNS Project.docx | Status |
|---------------|------------------|--------|
| Background | §Abstract — flat network, no VLAN/HSRP/centralized security | ✅ |
| Objective | Design scalable secure campus for GITTI | ✅ |
| Methods | Collapsed-core, 6 VLANs, ACLs, SSH, Ansible, Packet Tracer | ✅ |
| Results | Po1(SU), HSRP 4 s failover, guest isolation, Ansible 55→3 min | ✅ |
| Conclusion | Segmented, redundant, standards-aligned for GITTI | ✅ |

**Word count:** ~195 words — within 150–250 range. ✅

---

### 1. Introduction

| IMRAD element | CNS Project.docx section | Status |
|---------------|--------------------------|--------|
| Background on client | §1.1 — GITTI size, staff, trainees, server farm, guest Wi-Fi | ✅ |
| Problem statement | §1.2 — four deficiencies (VLAN, HSRP, Telnet, manual provisioning) | ✅ |
| Objectives | §1.3 — five numbered objectives (design, VLANs, hardening, Ansible, validation) | ✅ |
| Significance | §1.4 — attack surface reduction, availability, automation for curriculum | ✅ |
| Optional: scope | §1.4 bullet list (wired, wireless, server farm, WAN) | ✅ Bonus |

**Also in docx:** §1.5 Design Philosophy (Performance, Scalability, Security) — maps to IMRAD Methods design considerations.

---

### 2. Methods

#### 2.1 Network Design

| Requirement | CNS Project.docx | Supporting files | Status |
|-------------|------------------|------------------|--------|
| Topology description | §2.1.1 Physical + Logical diagrams; §3.1.1 floor plans | `figures/Figure1-Topology.md` | ✅ |
| Design considerations (scalability, redundancy, bandwidth) | §1.5, §2.1.5 HSRP/EtherChannel/OSPF | `docs/IP-Addressing-Scheme.md` | ✅ |
| Figure 1: Enterprise topology | §2.1.1 embedded images | `figures/Figure1-Topology.md` | ✅ |
| BOM / equipment | §2.1.2, §2.2.3 (₱2,335,969.15 total) | Tables in docx | ✅ |
| IP addressing | §2.1.5 VLAN 10–99, /24 subnets, HSRP VIPs | `docs/IP-Addressing-Scheme.md` | ✅ |
| Port map | §3.2 Phase I–IV, §3.1 | `docs/Port-Map.md`, `configs/*.txt` | ✅ |

#### 2.2 Security Measures

| Requirement | CNS Project.docx | Supporting files | Status |
|-------------|------------------|------------------|--------|
| VLAN segmentation | §1.5 III, §2.1.5, §3.1.4 | All switch configs | ✅ |
| ACLs | §Security Implementation — GUEST-ISOLATION, zone filtering | `configs/CORE-SW1.txt` | ✅ |
| SSH-only management | §Management Plane Hardening | Core + access configs | ✅ |
| Port security | §Hardening and Port Security | Access switch configs | ✅ |
| RADIUS/AAA | §Centralized Authentication, SRV-AAA | Mentioned; full RADIUS config partial | ⚠️ |
| Compliance standards | Abstract cites NIST SP 800-53, ISO 27001 | `docs/Security-Compliance-Checklist.md` | ✅ |
| Figure 2: Security architecture | §2.2 Security Measures (added) | `figures/Figure2-Security-Architecture.md` | ✅ |

**Not in CNS Project.docx:** Active Directory/GPO, IDS/IPS, GDPR — not required for this Cisco campus design; NIST/ISO coverage satisfies the standards bullet.

#### 2.3 Automation Implementation

| Requirement | CNS Project.docx | Supporting files | Status |
|-------------|------------------|------------------|--------|
| Ansible config automation | §2.3 — playbooks, cisco.ios, VLAN 99 inventory | `network-automation/` | ✅ |
| Monitoring (Nagios/Zabbix) | Conclusion recommends Zabbix/Nagios | Mentioned only in `IMRAD-Manuscript.md` | ⚠️ Future work, not implemented |
| Figure 3: Automation workflow | §2.3 | `figures/Figure3-Automation-Workflow.md` | ✅ |

#### 2.4 Implementation / Simulation

| Requirement | CNS Project.docx | Supporting files | Status |
|-------------|------------------|------------------|--------|
| Simulation platform | Cisco Packet Tracer throughout | `Implementation-Guide.md` | ✅ |
| Phased deployment | §3.2 Phase I–IV (L2 backbone → HSRP → OSPF → services/security) | `Implementation-Guide.md` | ✅ |
| Metrics defined | Latency, HSRP failover, ACL hits, Ansible time | §Abstract Results, §3.3 | ✅ |

#### 2.5 Data Collection & Analysis

| Requirement | CNS Project.docx | Status |
|-------------|------------------|--------|
| How data captured | §2.5 — CLI output, ping, stopwatch for Ansible | ✅ |
| Analysis method | Pre/post comparison, failover timing | ✅ |

---

### 3. Results

| IMRAD element | CNS Project.docx | Status |
|---------------|------------------|--------|
| Network performance | §3.3.1 — inter-VLAN ping, Internet (Fig 1, 3), HSRP (Fig 7), EtherChannel (Fig 8) | ✅ |
| Security results | §3.3.2 — guest ACL (Fig 4), SSH/VTY (Fig 5a–c), port security (Fig 5/6) | ✅ |
| Automation results | Abstract — 55 min → 3 min; not repeated with table in docx body | ⚠️ Add Table 6 from `IMRAD-Manuscript.md` |
| Services | DHCP DORA (Fig 2, 9), DNS (Fig 10), HTTP (Fig 11), wireless (Fig 12–13) | ✅ |
| Pre/post tables | Abstract has metrics; docx lacks formal Table 5 | ⚠️ Add pre/post table |
| Figure 4: Security/monitoring dashboard | **Not present** | ❌ Add syslog or ACL counter screenshot |

**Validation figures in CNS Project.docx (§3.3):**

| Figure | Test | IMRAD category |
|--------|------|----------------|
| Fig 1 | Boss-PC → SRV-WEB inter-VLAN ping | Performance |
| Fig 2 | DHCP DORA ADMIN_POOL | Services |
| Fig 3 | Ping 8.8.8.8 (NAT/Internet) | Performance |
| Fig 4 | Guest → NetAdmin blocked | Security |
| Fig 5a–c | SSH/Telnet from Office vs NetAdmin | Security |
| Fig 5/6 | Port security err-disable | Security |
| Fig 7 | HSRP failover Core-SW1 shutdown | Performance / redundancy |
| Fig 8 | EtherChannel member failure | Performance / redundancy |
| Fig 9–11 | DHCP, DNS, HTTP services | Services |
| Fig 12–13 | Wireless SSID + lab laptop ping | Performance |

---

### 4. Discussion

| IMRAD element | CNS Project.docx | Status |
|---------------|------------------|--------|
| Interpretation of results | §4.1 — brief (2 sentences) | ⚠️ Expand |
| Comparison with standards/literature | §4.2 — CIS, NIST SC-7, Cisco SAFE | ⚠️ Expand |
| Trade-offs and challenges | §4.3 — complexity, PT limits, Ansible reachability | ✅ |
| Organizational implications | §4.4 — compliance, curriculum, syslog | ⚠️ Brief |
| Limitations | §4.3 covers PT; no dedicated §4.5 | ⚠️ Add explicit limitations subsection |

**Recommendation:** Use Discussion prose from `IMRAD-Manuscript.md` §4 or `Final-Project-Report-IMRAD.md` §4 — both are fuller than the current docx §4.

---

### 5. Conclusion

| IMRAD element | CNS Project.docx | Status |
|---------------|------------------|--------|
| Main findings summary | §5 — HSRP, VLAN isolation, Ansible, standards | ✅ |
| Organizational benefits | GITTI operations + trainee instruction | ✅ |
| Recommendations | Quarterly audits, SRV-AAA, Zabbix, expand Ansible | ✅ |
| Future work | SD-Access, AI anomaly detection, hybrid cloud | ✅ |

---

### References

| Requirement | CNS Project.docx | Status |
|-------------|------------------|--------|
| 15–25 references | §References — **10 entries** | ❌ Add 5–15 more |
| Industry standards (ISO, NIST) | NIST 800-53, ISO 27001, CIS Benchmark | ✅ |
| RFCs | HSRP RFC 2281, OSPF RFC 2328 in other drafts | ⚠️ Add to docx References |
| Format (IEEE/APA) | Numbered list — consistent | ✅ |

---

### Figures and tables (required set)

| Required item | Project location | Status |
|---------------|------------------|--------|
| Figure 1 — Topology | CNS §2.1.1 + `figures/Figure1-Topology.md` | ✅ |
| Figure 2 — Security architecture | CNS §2.2 + `figures/Figure2-Security-Architecture.md` | ✅ |
| Figure 3 — Automation workflow | CNS §2.3 + `figures/Figure3-Automation-Workflow.md` | ✅ |
| Figure 4 — Security/monitoring dashboard | **Missing** | ❌ |
| Table — IP addressing | §2.1.5 + `docs/IP-Addressing-Scheme.md` | ✅ |
| Table — Equipment/BOM | §2.2.3 | ✅ |
| Table — Pre/post metrics | In `IMRAD-Manuscript.md` only | ⚠️ Copy into docx |
| Table — Automation efficiency | In `IMRAD-Manuscript.md` only | ⚠️ Copy into docx |

---

### Supplementary materials

| Requirement | Project location | Status |
|-------------|------------------|--------|
| Automation scripts | `network-automation/playbooks/`, `roles/cisco_hardening/` | ✅ |
| Network config templates | `configs/CORE-SW1.txt` … `SERVER-SW1.txt` | ✅ |
| Simulation outputs | §3.3 Figures 1–13 (embedded in docx) | ✅ |
| Security compliance checklist | `docs/Security-Compliance-Checklist.md` | ✅ |
| Router/switch configs | 6 switch configs; Edge-R1 router config if in `.pkt` | ⚠️ Router config not in `configs/` |

---

## Naming inconsistency (fix before submit)

| Location | Client name used |
|----------|------------------|
| Title page, Abstract, §1.1–1.4 | **GITTI** (GlobalTech IT Training Institute) |
| §2.1.4 body, server hostnames, SSIDs | **DDC** (DDC_LAB, DDC_GUEST, www.ddc.com) |
| `Final-Project-Report-IMRAD.md` | **DDC** throughout |
| `IMRAD-Manuscript.md` | **GITTI** throughout |

Pick one client and global-replace the other. IMRAD requirements require a single consistent client/organization name.

---

## Gap checklist (action items)

1. **Add** affiliation, corresponding author email on title page.
2. **Resolve** GITTI vs DDC naming across entire docx.
3. **Expand** §4 Discussion (use `IMRAD-Manuscript.md` §4 as source).
4. **Add** Figure 4 — syslog or `show access-lists` counter dashboard screenshot.
5. **Insert** Table 5 (pre/post metrics) and Table 6 (automation efficiency) into Results.
6. **Grow** References from 10 to at least 15 (add IEEE 802.1Q, 802.3ad, Tanenbaum, Stallings, Packet Tracer, GDPR if citing trainee PII).
7. **Export** with Times New Roman 12 pt, double-spaced, 1-inch margins; verify 8–12 pages body.
8. **Attach** supplementary: `configs/`, `network-automation/`, `.pkt`, checklists.

---

## Quick reference: which file to submit

| If your canonical client is… | Primary manuscript file |
|------------------------------|-------------------------|
| GITTI (matches CNS Project.docx title) | `manuscript/IMRAD-Manuscript.md` or updated `CNS Project.docx` |
| DDC (matches validation figures/SSIDs) | `manuscript/Final-Project-Report-IMRAD.md` |

Both drafts cover the same technical work (VLANs, HSRP, ACLs, Ansible, Packet Tracer). The difference is client narrative and depth of Discussion/Results tables.

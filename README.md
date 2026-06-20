# CNS Project — GlobalTech IT Training Institute (GITTI)

Enterprise network design, security hardening, and automation for the Computer Networks and Security IMRAD project. Implementation follows `CNS Project.pdf` (Packet Tracer phases) and IMRAD manuscript requirements, using the **cisco-network** skill workflow.

## Client

**GlobalTech IT Training Institute (GITTI)** — vocational IT training center with ADMIN, OFFICE, LAB, GUEST, and SERVER segments.

## Project Structure

```
CNS-Project/
├── manuscript/           # IMRAD submission package (start here)
│   ├── IMRAD-Manuscript.md
│   ├── COMPLIANCE-MAP.md
│   ├── figures/, docs/, supplementary/
│   └── CNS-Project.docx
├── configs/              # Full CLI configs for all 6 switches
├── docs/                 # IP scheme, port map, verification, security checklist
├── figures/              # Mermaid diagrams for Figures 1–3
├── network-automation/   # Ansible playbooks + inventory
└── cns-project-guide.md  # Extracted PDF implementation guide
```

See `manuscript/README.md` for the full submission index and IMRAD compliance mapping.

## Packet Tracer Implementation — Step by Step

**Full guide:** `manuscript/Packet-Tracer-Implementation-Plan.md` (Phases 0–5 with all CLI commands).  
**PKT todo list:** `manuscript/PKT-Update-Checklist.md` (what to fix/add in your `.pkt`).

### Phase 0: Physical + transit links

1. Cable per port map; Edge-R1 Gi0/1/Gi0/2 to core Gi0/1 as routed /30 links.
2. Apply transit IPs from `docs/Transit-Addressing.md` and `configs/Edge-R1.txt`.
3. **Verify:** ping between Edge-R1 and both cores.

### Phase 1: Switching and VLANs

1. Open your `.pkt` file (or create topology per `figures/Figure1-Topology.md`).
2. On **all six switches**, paste VLAN block from `configs/*.txt` (vlan 10–50, 99).
3. On **CORE-SW1 and CORE-SW2**:
   - EtherChannel Fa0/1–2 → `channel-group 1 mode active`
   - Trunks Fa0/3–6 → native VLAN 99, allowed 10,20,30,40,50,99
   - STP: primary on CORE-SW1, secondary on CORE-SW2
4. On **access switches**: trunk Gig0/1 and Gig0/2, native VLAN 99.
5. **Verify:** `show etherchannel summary`, `show interfaces trunk`, `show spanning-tree summary`

### Phase 2: Layer 3 and HSRP

1. On both cores: `ip routing`
2. Configure SVIs for VLANs 10, 20, 30, 40, 50, 99 with HSRP (see `configs/CORE-SW1.txt` and `CORE-SW2.txt`).
3. Add `ip helper-address 192.168.50.15` on user VLAN SVIs.
4. Set access switch Vlan99 management IPs (see implementation plan §2.5).
5. Set PC default gateways to 192.168.x.1 per `docs/IP-Addressing-Scheme.md`.
6. **Verify:** `show standby brief`, ping across VLANs from Boss-PC to SRV-DNS.

### Phase 3: OSPF and Internet

1. Apply OSPF on Edge-R1 and both cores (`configs/Edge-R1.txt`, implementation plan §3).
2. **Verify:** `show ip ospf neighbor`, ping 8.8.8.8 from Boss-PC.

### Phase 4: Servers and DHCP

1. Static IPs and services on VLAN 50 servers (see `docs/DHCP-Pools.md`).
2. Configure DHCP pools on SRV-DHCP; DNS A-records for www.ddc.com.
3. **Verify:** Boss-PC DHCP lease 192.168.10.21; browser to www.ddc.com.

### Phase 5: Security and wireless

1. SSIDs DDC_GUEST (V40) and DDC_LAB (V30); SSH hardening; port security; ACLs.
2. **Verify:** Guest cannot ping Boss-PC; NetAdmin SSH to 192.168.99.4 only.

### Phase 6: Failover test

1. `interface vlan 10` → `shutdown` on CORE-SW1.
2. Ping 192.168.10.1 from Boss-PC — should recover in ~4 sec.
3. Document results for manuscript §3.

## Ansible (optional / supplementary)

```bash
pip install ansible
ansible-galaxy collection install cisco.ios
cd network-automation
ansible-playbook playbooks/site.yml
```

Requires network connectivity from control node to switch management IPs (192.168.99.11–24). In Packet Tracer-only labs, use playbooks as documented automation evidence.

## Manuscript Submission

1. Open `manuscript/IMRAD-Manuscript.md`.
2. Replace author names, affiliation, email.
3. Export to Word — Times New Roman 12 pt, double-spaced, 1-inch margins.
4. Insert topology/security screenshots from Packet Tracer as Figures 1–4.
5. Attach `configs/` as supplementary materials.

## Verification Quick Reference

See `docs/Verification-Checklist.md` for full command list.

| Goal | Command |
|------|---------|
| EtherChannel OK | `show etherchannel summary` → Po1(SU) |
| Trunks OK | `show interfaces trunk` |
| HSRP OK | `show standby brief` |
| ACL hits | `show access-lists` |
| VLAN ports | `show vlan brief` |

## Source Documents

- Implementation guide: `C:\Users\earlc\Downloads\CNS Project.pdf`
- IMRAD requirements: `C:\Users\earlc\Downloads\IMRAD-Manuscript-Requirements-Computer-Networks-and-Security-Client-Focused (1).docx`
- Cisco skill references: `C:\Users\earlc\.agents\skills\cisco-network\`

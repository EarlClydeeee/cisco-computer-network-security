# Manuscript Package — CMPE 310 Computer Networks and Security

All IMRAD submission materials for the CNS project are consolidated here.

## Primary submission files

| File | Role |
|------|------|
| [Packet-Tracer-Implementation-Plan.md](Packet-Tracer-Implementation-Plan.md) | **Master PKT guide** — Phases 0–5 with full CLI commands |
| [PKT-Update-Checklist.md](PKT-Update-Checklist.md) | **What to fix/add in your `.pkt`** — prioritized checklist |
| [CNS-Project-Implementation.md](CNS-Project-Implementation.md) | Raw team implementation log (verification output included) |
| [IMRAD-Manuscript.md](IMRAD-Manuscript.md) | Main IMRAD draft (GITTI client) — use for Word export |
| [Final-Project-Report-IMRAD.md](Final-Project-Report-IMRAD.md) | Full report mapped section-by-section to CNS Project.docx (DDC client) |
| [CNS-Project-source.md](CNS-Project-source.md) | Markdown export of `CNS Project.docx` |
| [CNS-Project.docx](CNS-Project.docx) | Original project document (if present) |
| [COMPLIANCE-MAP.md](COMPLIANCE-MAP.md) | IMRAD requirements ↔ CNS Project mapping |

## Course requirements

| File | Role |
|------|------|
| [IMRAD-Requirements.md](IMRAD-Requirements.md) | Official IMRAD manuscript requirements (client-focused) |

## Supporting content (in this folder)

| Folder / file | Role | IMRAD section |
|---------------|------|---------------|
| [figures/](figures/) | Figures 1–3 (topology, security, automation) | Methods §2.1–2.3 |
| [docs/IP-Addressing-Scheme.md](docs/IP-Addressing-Scheme.md) | VLAN/subnet table | Tables |
| [docs/Transit-Addressing.md](docs/Transit-Addressing.md) | Edge-R1 ↔ Core /30 links, OSPF | Methods §2.1 |
| [docs/DHCP-Pools.md](docs/DHCP-Pools.md) | DHCP scopes on SRV-DHCP | Methods §2.4 |
| [docs/Port-Map.md](docs/Port-Map.md) | Access port assignments | Methods §2.1 |
| [docs/Verification-Checklist.md](docs/Verification-Checklist.md) | CLI verification commands | Results §3 |
| [docs/Security-Compliance-Checklist.md](docs/Security-Compliance-Checklist.md) | NIST/ISO/CIS mapping | Methods §2.2 |
| [Implementation-Guide.md](Implementation-Guide.md) | Packet Tracer phase-by-phase guide | Methods §2.4 |
| [CNS-Docx-Export.md](CNS-Docx-Export.md) | Prior Word export snapshot | Reference |

## Supplementary materials (project root)

These stay at repo root for Ansible/Packet Tracer use but are cited in the manuscript:

| Path | Role |
|------|------|
| `../configs/*.txt` | Full switch CLI configs (6 devices) |
| `../network-automation/` | Ansible playbooks, inventory, hardening role |
| `../apply_gitti_background.py` | DOCX formatting helper |
| `../update_imrad_docx.py` | DOCX IMRAD structure updater |

## Recommended submission workflow

1. Read [COMPLIANCE-MAP.md](COMPLIANCE-MAP.md) for gaps.
2. Edit [IMRAD-Manuscript.md](IMRAD-Manuscript.md) — fill authors, affiliation, email.
3. Insert Packet Tracer screenshots as Figures 1–4 (validation figures from CNS Project §3.3).
4. Export to Word: Times New Roman 12 pt, double-spaced, 1-inch margins, 8–12 pages.
5. Attach supplementary: `configs/`, verification checklists, `.pkt` file.

## Client naming note

`CNS Project.docx` title page uses **GITTI**; some body sections still reference **DDC**. Pick one client name and align all sections before submission. See COMPLIANCE-MAP.md §Naming.

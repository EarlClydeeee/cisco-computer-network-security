# Supplementary Materials Index

Referenced from the IMRAD manuscript per course requirements.

## Switch and router configurations

| File | Device |
|------|--------|
| [../../configs/Edge-R1.txt](../../configs/Edge-R1.txt) | Edge router — OSPF, NAT, WAN |
| [../../configs/CORE-SW1.txt](../../configs/CORE-SW1.txt) | Core switch (HSRP active) |
| [../../configs/CORE-SW2.txt](../../configs/CORE-SW2.txt) | Core switch (HSRP standby) |
| [../../configs/ADMIN-SW1.txt](../../configs/ADMIN-SW1.txt) | Ground floor access |
| [../../configs/OFFICE-SW1.txt](../../configs/OFFICE-SW1.txt) | Second floor access |
| [../../configs/LAB-SW1.txt](../../configs/LAB-SW1.txt) | Third floor lab |
| [../../configs/SERVER-SW1.txt](../../configs/SERVER-SW1.txt) | Server farm access |

## Ansible automation

| Path | Purpose |
|------|---------|
| [../../network-automation/inventory/hosts.yml](../../network-automation/inventory/hosts.yml) | Switch inventory (VLAN 99) |
| [../../network-automation/playbooks/01_deploy_vlans.yml](../../network-automation/playbooks/01_deploy_vlans.yml) | VLAN deployment |
| [../../network-automation/playbooks/02_apply_security.yml](../../network-automation/playbooks/02_apply_security.yml) | Security baseline |
| [../../network-automation/playbooks/03_backup_configs.yml](../../network-automation/playbooks/03_backup_configs.yml) | Config backup |
| [../../network-automation/playbooks/site.yml](../../network-automation/playbooks/site.yml) | Full site playbook |
| [../../network-automation/roles/cisco_hardening/](../../network-automation/roles/cisco_hardening/) | Hardening role |

## Simulation artifact

- Completed Cisco Packet Tracer `.pkt` file (attach at submission; not stored in repo)

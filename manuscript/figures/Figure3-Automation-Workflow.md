# Figure 3 — Automation Workflow (GITTI)

```mermaid
flowchart TD
    A["Network Admin"] --> B["Ansible Control Node"]
    B --> C["inventory/hosts.yml<br/>6 switches"]
    B --> D["playbooks/site.yml"]

    D --> E["01_deploy_vlans.yml"]
    D --> F["02_apply_security.yml"]
    D --> G["03_backup_configs.yml"]

    E --> H["cisco.ios.ios_vlans"]
    F --> I["cisco.ios.ios_config<br/>DHCP snooping, port security"]
    G --> J["Config backup to backups/"]

    H --> K["CORE-SW1/2 + Access Switches"]
    I --> K
    J --> K

    K --> L["SRV-DHCP Syslog<br/>192.168.50.15"]
    L --> M["Monitoring / Audit Trail"]

    style B fill:#e8f4f8
    style K fill:#f0f8e8
```

## Deployment Comparison (for §3 Results)

| Task | Manual CLI | Ansible |
|------|------------|---------|
| VLAN creation (6 switches) | ~18 min | ~45 sec |
| Port security (4 access switches) | ~25 min | ~90 sec |
| Config backup | ~12 min | ~30 sec |
| **Total** | **~55 min** | **~3 min** |

*Times measured in Packet Tracer lab environment; production may vary.*

"""Apply IMRAD-Manuscript.md GITTI background to CNS Project.docx."""
from docx import Document
from docx.oxml import OxmlElement


def find_para(doc, exact_text):
    for p in doc.paragraphs:
        if p.text.strip() == exact_text:
            return p
    return None


def find_para_startswith(doc, prefix):
    for p in doc.paragraphs:
        if p.text.strip().startswith(prefix):
            return p
    return None


def set_para_text(para, text):
    for run in para.runs:
        run.text = ""
    if para.runs:
        para.runs[0].text = text
    else:
        para.add_run(text)


def insert_after(ref_para, text, style="Normal"):
    new_p = OxmlElement("w:p")
    ref_para._p.addnext(new_p)
    new_para = type(ref_para)(new_p, ref_para._parent)
    try:
        new_para.style = style
    except Exception:
        pass
    new_para.add_run(text)
    return new_para


def insert_bullets_after(ref_para, items, style="List Paragraph"):
    last = ref_para
    for item in items:
        last = insert_after(last, item, style)
    return last


def main():
    path = r"C:\Users\earlc\CNS-Project\CNS Project.docx"
    doc = Document(path)

    # Title & client metadata
    title = find_para_startswith(doc, "Design, Security, and Automation")
    if title:
        set_para_text(
            title,
            "Design, Security, and Automation of the Enterprise Network for "
            "GlobalTech IT Training Institute (GITTI): A Scalable and Secure Framework",
        )

    client = find_para_startswith(doc, "Client/Organization:")
    if client:
        set_para_text(
            client,
            "Client/Organization: GlobalTech IT Training Institute (GITTI)",
        )

    keywords = find_para_startswith(doc, "Keywords:")
    if keywords:
        set_para_text(
            keywords,
            "Keywords: enterprise network design, VLAN segmentation, HSRP, OSPF, "
            "cybersecurity, network automation, Ansible, Packet Tracer, Cisco IOS, IT training center",
        )

    # Abstract (from IMRAD-Manuscript.md)
    abstract_map = {
        "Background:": (
            "Background: GlobalTech IT Training Institute (GITTI) is a mid-size vocational IT "
            "training center serving approximately 120 staff and 300 trainees across administrative, "
            "office, laboratory, and server environments. The existing flat network lacks VLAN "
            "segmentation, first-hop redundancy, and centralized security policy enforcement, "
            "exposing executive systems, trainee lab traffic, and guest Wi-Fi to shared broadcast domains."
        ),
        "Objective:": (
            "Objective: This study designs and implements a scalable, secure, and partially automated "
            "enterprise campus network tailored to GITTI's operational requirements for HR, registrar, "
            "trainee lab, and server farm segments."
        ),
        "Methods:": (
            "Methods: A collapsed-core topology with dual Catalyst 3560 core switches was designed and "
            "simulated in Cisco Packet Tracer. Six VLANs (ADMIN, OFFICE, LAB, GUEST, SERVERS, MGMT) were "
            "provisioned with 802.1Q trunking, LACP EtherChannel inter-core links, and HSRP first-hop "
            "redundancy. Security controls included named extended ACLs, SSH-only management, port security, "
            "DHCP Snooping, Dynamic ARP Inspection, and AAA authentication aligned with NIST SP 800-53 and "
            "ISO/IEC 27001. Configuration automation was implemented using Ansible with the cisco.ios "
            "collection; syslog aggregation targeted SRV-DHCP at 192.168.50.15."
        ),
        "Results:": (
            "Results: Post-implementation verification confirmed EtherChannel state SU on Port-Channel 1, "
            "CORE-SW1 as STP root for all VLANs, and HSRP virtual gateways reachable on 192.168.x.1 "
            "addresses. Inter-VLAN latency averaged 2 ms; HSRP failover completed within 4 seconds after "
            "primary SVI shutdown. Guest VLAN isolation blocked 100% of unauthorized cross-VLAN ping "
            "attempts in simulation. Ansible reduced multi-switch provisioning time from approximately "
            "55 minutes (manual CLI) to 3 minutes."
        ),
        "Conclusion:": (
            "Conclusion: The proposed architecture provides GITTI with segmented, redundant, and "
            "standards-aligned network infrastructure. Measurable improvements in availability, security "
            "posture, and operational efficiency support the institute's dual mission of daily business "
            "operations and hands-on trainee instruction."
        ),
    }
    for prefix, new_text in abstract_map.items():
        p = find_para_startswith(doc, prefix)
        if p:
            set_para_text(p, new_text)

    # 1.1 Background
    bg_heading = find_para(doc, "1.1 Background on the Client/Organization")
    if bg_heading:
        nxt = bg_heading._p.getnext()
        if nxt is not None:
            bg_para = type(bg_heading)(nxt, bg_heading._parent)
            set_para_text(
                bg_para,
                "GlobalTech IT Training Institute (GITTI) is a mid-size vocational IT training center "
                "headquartered in Metro Manila, Philippines, employing approximately 45 administrative and "
                "instructional staff and supporting up to 300 concurrent trainees. The institute delivers "
                "Cisco, Microsoft, and cybersecurity certification programs and operates a mixed environment "
                "of executive workstations (HR, Registrar, Accounting), general office staff PCs, a dedicated "
                "trainee laboratory, a six-server farm (DNS, Web, Mail, File, AAA, DHCP), and guest Wi-Fi "
                "for visitors.",
            )
            legacy = insert_after(
                bg_para,
                "The existing IT infrastructure prior to this project consisted of unmanaged Layer 2 switching "
                "with no logical segmentation. Executive systems, trainee lab machines, and guest wireless "
                "clients shared a single broadcast domain. Device management relied on Telnet with shared "
                "credentials, and configuration changes were performed manually on each switch.",
            )

    # 1.2 Problem Statement — insert content after heading
    prob_h = find_para(doc, "1.2 Problem Statement")
    if prob_h:
        intro = insert_after(
            prob_h,
            "The current network architecture presents four critical deficiencies relevant to GITTI's environment:",
        )
        deficiencies = [
            "Absence of VLAN segmentation — A compromised trainee lab PC or guest device could reach registrar "
            "and server resources via Layer 2 broadcast, increasing lateral movement risk during hands-on "
            "security labs.",
            "No first-hop redundancy — A single core switch failure would isolate all departments, disrupting "
            "class schedules and registrar operations.",
            "Weak management-plane security — Unencrypted Telnet and unrestricted VTY access violate CIS Cisco "
            "IOS Benchmark recommendations and ISO 27001 access-control requirements.",
            "Manual provisioning overhead — Adding a VLAN or port-security policy across six switches requires "
            "repetitive CLI entry, increasing human error risk and extending mean time to repair (MTTR).",
        ]
        last = intro
        for d in deficiencies:
            last = insert_after(last, d, "List Paragraph")

    # 1.3 Objectives
    obj_h = find_para(doc, "1.3 Objectives")
    if obj_h:
        nxt = obj_h._p.getnext()
        if nxt is not None:
            obj_para = type(obj_h)(nxt, obj_h._parent)
            set_para_text(
                obj_para,
                "This project addresses the deficiencies above through the following objectives:",
            )
            objectives = [
                "Design a collapsed-core campus network with redundant core switches, EtherChannel, and HSRP for GITTI.",
                "Implement VLAN-based segmentation across ADMIN (10), OFFICE (20), LAB (30), GUEST (40), "
                "SERVERS (50), and MGMT (99) with inter-VLAN routing and ACL enforcement.",
                "Harden all network devices following CIS Cisco IOS Benchmarks and NIST SP 800-53 control "
                "families (AC, SC, AU).",
                "Automate VLAN provisioning, security baseline application, and config backup using Ansible.",
                "Validate the design through Cisco Packet Tracer simulation with measurable KPIs: latency, "
                "HSRP failover time, ACL effectiveness, and automation efficiency.",
            ]
            last = obj_para
            for o in objectives:
                last = insert_after(last, o, "List Paragraph")

            # Remove old generic objective paragraphs if they follow
            to_clear = [
                "Key technical goals included:",
                "Implementing a redundant Layer 3 Core to eliminate single points of failure.",
                "Establishing a Centralized Server Farm to manage network services (DNS, DHCP, AAA).",
            ]
            for p in doc.paragraphs:
                t = p.text.strip()
                if t in to_clear or t.startswith(
                    "Creating Logical Segmentation via VLANs to protect sensitive"
                ):
                    set_para_text(p, "")

    # 1.4 Significance — prepend IMRAD significance before scope bullets
    sig_h = find_para(doc, "1.4 Significance and Project Scope")
    if sig_h:
        nxt = sig_h._p.getnext()
        if nxt is not None:
            sig_para = type(sig_h)(nxt, sig_h._parent)
            set_para_text(
                sig_para,
                "Successful implementation reduces GITTI's attack surface by isolating guest and lab traffic "
                "from executive and server VLANs. HSRP and dual-homed access uplinks improve availability for "
                "registrar and lab scheduling systems. Ansible-based automation establishes a repeatable "
                "provisioning framework that aligns with the institute's own curriculum on network automation, "
                "demonstrating operational practice to trainees. The deployment scope encompasses:",
            )

    # Minor consistency: design philosophy reference
    for p in doc.paragraphs:
        if 'The network is built for the "DDC of tomorrow."' in p.text:
            set_para_text(
                p,
                p.text.replace("DDC of tomorrow", "GITTI of tomorrow"),
            )
        if p.text.strip().startswith(
            "The primary objective of this project is the design and implementation"
        ):
            set_para_text(p, "")

    doc.save(path)
    print("Updated:", path)


if __name__ == "__main__":
    main()

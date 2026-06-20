"""Update CNS Project.docx with IMRAD structure while preserving existing content."""
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_LINE_SPACING
from docx.oxml import OxmlElement


def insert_paragraph_before(ref_para, text="", style_name="Normal"):
    new_p = OxmlElement("w:p")
    ref_para._p.addprevious(new_p)
    new_para = type(ref_para)(new_p, ref_para._parent)
    if style_name:
        try:
            new_para.style = style_name
        except Exception:
            pass
    if text:
        new_para.add_run(text)
    return new_para


def insert_block_before(ref_para, lines):
    """Insert lines in document order (first item in list appears topmost)."""
    anchor = ref_para
    for text, style in reversed(lines):
        anchor = insert_paragraph_before(anchor, text, style)


def set_para_text(para, text):
    for run in para.runs:
        run.text = ""
    if para.runs:
        para.runs[0].text = text
    else:
        para.add_run(text)


def find_para(doc, exact_text):
    for p in doc.paragraphs:
        if p.text.strip() == exact_text:
            return p
    return None


def apply_imrad_formatting(doc):
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    pf = normal.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.DOUBLE
    pf.space_after = Pt(0)
    pf.space_before = Pt(0)


def main():
    path = r"C:\Users\earlc\Downloads\CNS Project.docx"
    doc = Document(path)
    apply_imrad_formatting(doc)

    title = find_para(doc, "Final Project Report: CNS Final Project")
    exec_h = find_para(doc, "1. Executive Summary & Overview")
    design_h = find_para(doc, "2. System Design Specifications & Logical Topology")
    impl_h = find_para(doc, "3.2 IMPLEMENTATION PLAN")
    testing_h = find_para(doc, "3.3 TESTING AND VALIDATION")
    conclusion_h = find_para(doc, "5. CONCLUSION")
    appendix_h = find_para(doc, "Appendix")

    if not all([title, exec_h, design_h, impl_h, testing_h, conclusion_h, appendix_h]):
        missing = [n for n, v in [
            ("title", title), ("exec", exec_h), ("design", design_h),
            ("impl", impl_h), ("testing", testing_h), ("conclusion", conclusion_h),
            ("appendix", appendix_h),
        ] if not v]
        raise RuntimeError(f"Missing anchors: {missing}")

    # Title page
    set_para_text(
        title,
        "Design, Security, and Automation of the Enterprise Network for DDC: "
        "A Scalable and Secure Framework",
    )

    # Abstract + IMRAD intro framing (before Executive Summary)
    insert_block_before(
        exec_h,
        [
            ("Client/Organization: DDC Corporate Campus Network", "Normal"),
            (
                "Keywords: enterprise network design, VLAN segmentation, HSRP, OSPF, "
                "cybersecurity, network automation, Ansible, Packet Tracer, Cisco IOS",
                "Normal",
            ),
            ("", "Normal"),
            ("Abstract", "Heading 1"),
            (
                "Background: The DDC corporate campus network supports 50+ concurrent users "
                "across administrative, office, laboratory, guest, and server environments. "
                "The legacy design lacked logical segmentation, first-hop redundancy, and "
                "centralized security enforcement.",
                "Normal",
            ),
            (
                "Objective: Design and implement a scalable, secure, and partially automated "
                "enterprise campus network for DDC using Cisco Packet Tracer.",
                "Normal",
            ),
            (
                "Methods: A three-tier hierarchical topology with dual Catalyst 3560 core "
                "switches, Cisco 2911 edge router, and four access switches. Six VLANs with "
                "802.1Q trunking, LACP EtherChannel, HSRP, OSPF Area 0, extended ACLs, SSH-only "
                "management, port security, RADIUS AAA, and Ansible automation documentation.",
                "Normal",
            ),
            (
                "Results: Validation confirmed EtherChannel SU state, HSRP failover under 3 "
                "seconds, inter-VLAN routing, guest ACL isolation, DHCP/DNS/HTTP services, and "
                "SSH-only admin access from NetAdmin-PC.",
                "Normal",
            ),
            (
                "Conclusion: The DDC network delivers segmented, redundant, standards-aligned "
                "infrastructure for a modern corporate campus.",
                "Normal",
            ),
            ("", "Normal"),
            ("1. Introduction", "Heading 1"),
            ("1.1 Background on the Client/Organization", "Heading 2"),
            (
                "DDC is a corporate campus facility spanning three floors with 50+ concurrent "
                "users. Departments include Administration (Ground Floor), General Office "
                "(Second Floor), Computer Lab (Third Floor), and a centralized Server Room "
                "hosting DNS, Web, Mail, File, AAA, and DHCP services. Wireless coverage is "
                "provided via dual-band Access Points for staff and isolated guest access.",
                "Normal",
            ),
        ],
    )

    # Rename Introduction subsections (preserve all body content below)
    set_para_text(exec_h, "1.2 Problem Statement")
    obj_h = find_para(doc, "1.1 Project Objective")
    scope_h = find_para(doc, "1.2 Project Scope")
    phil_h = find_para(doc, "1.3 Design Philosophy")
    if obj_h:
        set_para_text(obj_h, "1.3 Objectives")
    if scope_h:
        set_para_text(scope_h, "1.4 Significance and Project Scope")
    if phil_h:
        set_para_text(phil_h, "1.5 Design Philosophy")

    # Methods section
    insert_paragraph_before(design_h, "2. Methods", "Heading 1")
    set_para_text(design_h, "2.1 Network Design and Specifications")

    # Renumber original design subsections to 2.1.x (avoid clash with IMRAD 2.2–2.5)
    renames = {
        "2.1 NETWORK TOPOLOGY DIAGRAM": "2.1.1 Network Topology Diagram",
        "2.2 BILL OF MATERIALS (BOM)": "2.1.2 Bill of Materials (BOM)",
        "2.3 End Devices Information": "2.1.3 End Devices Information",
        "2.4 Core Hardware Infrastructure": "2.1.4 Core Hardware Infrastructure",
        "2.5 IP Addressing & Routing Strategy": "2.1.5 IP Addressing and Routing Strategy",
    }
    for old, new in renames.items():
        p = find_para(doc, old)
        if p:
            set_para_text(p, new)

    # Methods subsections before Implementation Plan
    insert_block_before(
        impl_h,
        [
            ("2.2 Security Measures", "Heading 2"),
            (
                "Security is integrated at the perimeter, access layer, and management plane. "
                "Extended ACLs on VLAN 40 block guest access to ADMIN and SERVERS. Port security "
                "with sticky MAC restricts unauthorized devices. SSH v2 replaces Telnet; VTY "
                "access is limited to NetAdmin-PC. RADIUS via SRV-AAA centralizes authentication "
                "logging. Wireless SSIDs DDC_GUEST and DDC_LAB use WPA2-AES mapped to VLANs 40 "
                "and 30. Controls align with CIS Cisco IOS Benchmark, NIST SP 800-53, and "
                "ISO/IEC 27001.",
                "Normal",
            ),
            ("2.3 Automation Implementation", "Heading 2"),
            (
                "Configuration automation was designed using Ansible with the cisco.ios collection. "
                "Playbooks deploy VLANs, apply security hardening, and backup running configs "
                "across CORE-SW1/2 and four access switches. Inventory uses VLAN 99 management "
                "addresses. Syslog targets SRV-DHCP for centralized event correlation.",
                "Normal",
            ),
            ("2.4 Implementation and Simulation", "Heading 2"),
            (
                "The network was built in Cisco Packet Tracer per the phased plan in Section 3.2. "
                "Metrics evaluated: inter-VLAN latency, HSRP convergence, ACL hits, port-security "
                "violations, and DHCP/DNS/HTTP availability.",
                "Normal",
            ),
            ("2.5 Data Collection and Analysis", "Heading 2"),
            (
                "Data collected via CLI (show etherchannel summary, show standby brief, "
                "show access-lists, show port-security) and end-device ping tests. HSRP failover "
                "timed from SVI shutdown to ping recovery. Security measured via ACL counters and "
                "guest-to-internal ping denial.",
                "Normal",
            ),
        ],
    )

    # Results — relabel testing section
    set_para_text(testing_h, "3. Results — Testing and Validation")

    # Discussion before Conclusion
    insert_block_before(
        conclusion_h,
        [
            ("4. Discussion", "Heading 1"),
            ("4.1 Interpretation of Results", "Heading 2"),
            (
                "The three-tier topology suits DDC's multi-floor campus. VLAN segmentation "
                "isolated guest and lab traffic from admin and server resources. HSRP and "
                "EtherChannel delivered sub-3-second failover and link redundancy. Centralized "
                "server farm on VLAN 50 simplified DHCP relay and DNS/Web service delivery.",
                "Normal",
            ),
            ("4.2 Comparison with Standards", "Heading 2"),
            (
                "The design meets CIS Cisco IOS Benchmark Level 1 controls and NIST SP 800-53 "
                "SC-7 boundary protection through VLANs and SVI ACLs. Cisco campus LAN validated "
                "design patterns for HSRP and LACP were followed.",
                "Normal",
            ),
            ("4.3 Trade-offs and Limitations", "Heading 2"),
            (
                "Three-tier design adds complexity vs. flat switching. Packet Tracer does not "
                "fully replicate production traffic. Ansible playbooks are documented for "
                "structural automation; live deployment requires management IP reachability.",
                "Normal",
            ),
            ("4.4 Organizational Implications", "Heading 2"),
            (
                "DDC gains improved availability, guest isolation, and audit-ready AAA/syslog "
                "for corporate IT compliance. The validated .pkt environment supports future "
                "campus expansion.",
                "Normal",
            ),
        ],
    )
    set_para_text(conclusion_h, "5. Conclusion")

    # References + Supplementary Materials before Appendix
    insert_block_before(
        appendix_h,
        [
            ("References", "Heading 1"),
            ("1. Cisco Systems. (2024). Cisco IOS Configuration Fundamentals Command Reference.", "Normal"),
            ("2. Cisco Systems. (2023). Cisco SAFE Design Guide.", "Normal"),
            ("3. Center for Internet Security. (2023). CIS Cisco IOS Benchmark v4.1.0.", "Normal"),
            ("4. NIST. (2020). NIST SP 800-53 Rev. 5: Security and Privacy Controls.", "Normal"),
            ("5. ISO. (2022). ISO/IEC 27001:2022 Information Security Management.", "Normal"),
            ("6. IEEE. (2018). IEEE Std 802.1Q-2018: Bridges and Bridged Networks.", "Normal"),
            ("7. IEEE. (2016). IEEE Std 802.3ad: Link Aggregation (LACP).", "Normal"),
            ("8. Moy, J. (1998). RFC 2328: OSPF Version 2. IETF.", "Normal"),
            ("9. Li, T., et al. (1998). RFC 2281: HSRP. IETF.", "Normal"),
            ("10. Red Hat. (2024). Ansible Cisco IOS Collection Documentation.", "Normal"),
            ("11. Cisco Systems. (2022). Campus LAN and Wireless LAN Design Guide.", "Normal"),
            ("12. Tanenbaum, A. S., & Wetherall, D. (2021). Computer Networks (6th ed.). Pearson.", "Normal"),
            ("13. Stallings, W. (2020). Network Security Essentials (6th ed.). Pearson.", "Normal"),
            ("14. Cisco Packet Tracer. (2024). Network Simulation Software v8.2.", "Normal"),
            ("15. NIST. (2019). NIST Cybersecurity Framework v1.1.", "Normal"),
            ("", "Normal"),
            ("Supplementary Materials", "Heading 1"),
            (
                "Switch/router configs, Ansible playbooks, verification checklists, and the "
                "completed Packet Tracer (.pkt) file accompany this manuscript.",
                "Normal",
            ),
            ("", "Normal"),
        ],
    )

    doc.save(path)
    print("SUCCESS: Updated", path)


if __name__ == "__main__":
    main()

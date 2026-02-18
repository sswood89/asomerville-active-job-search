#!/usr/bin/env python3
"""
Generate industry-tailored resumes for Alisha Somerville.
Creates professionally formatted PDFs using ReportLab.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
import os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

# ─── Color Palettes per Industry ───────────────────────────────────────────────
THEMES = {
    "environmental": {"primary": "#1B5E20", "accent": "#2E7D32", "line": "#4CAF50"},
    "sustainability": {"primary": "#00695C", "accent": "#00897B", "line": "#26A69A"},
    "renewable_energy": {"primary": "#E65100", "accent": "#EF6C00", "line": "#FF9800"},
    "transportation": {"primary": "#1565C0", "accent": "#1976D2", "line": "#42A5F5"},
    "federal": {"primary": "#283593", "accent": "#303F9F", "line": "#5C6BC0"},
}

# ─── Shared Contact / Education / Certs ────────────────────────────────────────
CONTACT = {
    "name": "ALISHA SOMERVILLE, PMP, CSM",
    "location": "Atlanta, GA",
    "phone": "(404) 562-9025",
    "email": "Asomerville05@gmail.com",
    "linkedin": "linkedin.com/in/a-alisha-somerville-2938503b",
}

EDUCATION = "Bachelor of Science, Chemistry — Spelman College, Atlanta, GA"

CERTIFICATIONS = [
    "Project Management Professional (PMP) — 2018",
    "Certified Scrum Master (CSM) — 2019",
    "Lean Six Sigma Green Belt — 2020",
    "Emotional Intelligence Training — 2018",
]

AWARDS = [
    "Bronze Medal for Commendable Service — NEPA Climate Action Team, 2023",
    "Bronze Medal for Commendable Service — Interagency Agreements Team, 2016",
    "Atlanta Federal Executive Board Employee of the Year Finalist, 2014",
    "Superior Accomplishment Award — ARRA Diesel Emission Reduction Grants, 2009",
]


# ─── Industry-Specific Content ─────────────────────────────────────────────────
VERSIONS = {
    "environmental": {
        "filename": "Alisha-Somerville-Resume-Environmental-PM.pdf",
        "headline": "SENIOR ENVIRONMENTAL PROJECT MANAGER",
        "summary": (
            "Results-driven environmental project manager with 10+ years of experience "
            "at EPA Region 4 leading complex environmental initiatives from inception "
            "through completion. Proven expertise in NEPA compliance, environmental impact "
            "assessment, regulatory coordination, and cross-functional team leadership. "
            "Track record of managing multi-million-dollar environmental programs, reducing "
            "environmental justice impacts, and delivering measurable improvements in "
            "project performance through data-driven methodologies and stakeholder engagement."
        ),
        "core_competencies": [
            "Environmental Impact Assessment",
            "NEPA Compliance & Documentation",
            "Environmental Regulatory Compliance",
            "Cross-Functional Team Leadership",
            "Environmental Site Assessment",
            "Risk Assessment & Mitigation",
            "Stakeholder & Agency Coordination",
            "Data Analysis & Decision Making",
            "Grant Portfolio Management",
            "Process Improvement (Lean Six Sigma)",
            "Environmental Justice Analysis",
            "Project Budgeting & Controls",
        ],
        "experience": [
            {
                "title": "Physical Scientist / Environmental Project Manager",
                "org": "Environmental Protection Agency (EPA) Region 4 — Regional Environmental Partnerships",
                "location": "Atlanta, GA",
                "dates": "2017 – Present",
                "bullets": [
                    "Lead end-to-end environmental project management for 5+ cross-functional initiatives, aligning with senior stakeholders to deliver solutions that improved environmental outcomes and human health across the Southeast region.",
                    "Identified and managed key project risks across 10+ environmental initiatives by applying advanced project management methodologies; achieved a 20% improvement in project performance metrics through KPI monitoring and workflow optimization.",
                    "Developed and implemented data analysis frameworks to streamline compliance with environmental regulations, enhancing decision-making processes and improving project outcomes for regulatory review.",
                    "As Lead Project Manager for the Kinston Bypass Project, successfully redefined the project scope and reduced environmental justice impacts by 30% through data-driven analysis and stakeholder engagement.",
                    "Built and maintained strategic partnerships with State and Federal agencies, applying best practices in environmental planning to minimize environmental and community impacts.",
                ],
            },
            {
                "title": "Physical Scientist / Environmental Program Manager",
                "org": "Environmental Protection Agency (EPA) Region 4 — Mobile Sources & Diesel Emission Reduction",
                "location": "Atlanta, GA",
                "dates": "2015 – 2017",
                "bullets": [
                    "Managed stakeholder engagement across 25 internal and external teams on diesel emission reduction initiatives, successfully overseeing the management of $8M+ Diesel Reduction Act Grants.",
                    "Conducted comprehensive environmental compliance reviews on major infrastructure projects including the Cincinnati/Northern Kentucky International Airport, Fort Gordon Visitor Center, and Downtown Atlanta Streetcar Project.",
                    "Designed and implemented process improvements that streamlined project organization, enhanced team efficiency, work prioritization, and overall operational effectiveness.",
                    "Executed program oversight for $250K interagency budgets, ensuring successful grant agreement completion and effective fund distribution.",
                ],
            },
            {
                "title": "Environmental Scientist",
                "org": "Environmental Protection Agency (EPA) Region 4 — Air Quality & Mobile Sources",
                "location": "Atlanta, GA",
                "dates": "2012 – 2015",
                "bullets": [
                    "Directed technical project oversight managing $12M+ in voluntary diesel emission reduction grants, driving strategic investments in environmental sustainability.",
                    "Led project management for high-profile events, orchestrating 10 SEDC annual partner meetings with 100+ attendees, ensuring seamless logistics and operations.",
                    "Provided Mobile Emissions Modeling Training for State and local representatives across 3 states, fostering cross-functional partnerships and shared understanding of deliverables.",
                ],
            },
        ],
    },
    "sustainability": {
        "filename": "Alisha-Somerville-Resume-Sustainability-Manager.pdf",
        "headline": "SUSTAINABILITY & ENVIRONMENTAL PROGRAM MANAGER",
        "summary": (
            "Strategic sustainability leader with 10+ years of experience driving "
            "environmental program management and organizational sustainability initiatives "
            "at EPA Region 4. Expert in developing data-driven sustainability frameworks, "
            "managing multi-million-dollar grant portfolios for emission reduction, and "
            "building cross-functional partnerships to achieve measurable environmental "
            "outcomes. Combines deep environmental science expertise with PMP-certified "
            "project management discipline and Lean Six Sigma process optimization."
        ),
        "core_competencies": [
            "Sustainability Strategy & Planning",
            "Environmental Program Management",
            "KPI Development & Tracking",
            "Cross-Functional Team Leadership",
            "Stakeholder Engagement",
            "Change Management & Adoption",
            "Data-Driven Decision Making",
            "Grant Portfolio Oversight ($20M+)",
            "Regulatory Compliance",
            "Process Transformation (Lean Six Sigma)",
            "Environmental Justice & Equity",
            "Strategic Partnership Building",
        ],
        "experience": [
            {
                "title": "Physical Scientist / Sustainability Program Lead",
                "org": "Environmental Protection Agency (EPA) Region 4 — Regional Environmental Partnerships",
                "location": "Atlanta, GA",
                "dates": "2017 – Present",
                "bullets": [
                    "Lead end-to-end sustainability-focused project management for 5+ cross-functional initiatives, aligning environmental outcomes with organizational goals and delivering measurable improvements in human health and community wellbeing.",
                    "Developed and implemented data analysis frameworks to track sustainability KPIs and streamline environmental compliance, enhancing organizational decision-making and program outcomes by 20%.",
                    "As Lead Project Manager for the Kinston Bypass Project, applied sustainability-centered analysis to redefine project scope, reducing environmental justice impacts by 30% and achieving community stakeholder buy-in.",
                    "Built and maintained strategic partnerships with State and Federal agencies to advance sustainability objectives, applying best practices to minimize environmental and community impacts across the Southeast.",
                    "Identified and managed risks across 10+ cross-functional sustainability initiatives through advanced project management methodologies, KPI monitoring, and workflow optimization.",
                ],
            },
            {
                "title": "Physical Scientist / Environmental Program Manager",
                "org": "Environmental Protection Agency (EPA) Region 4 — Mobile Sources & Diesel Emission Reduction",
                "location": "Atlanta, GA",
                "dates": "2015 – 2017",
                "bullets": [
                    "Managed $8M+ Diesel Reduction Act Grant portfolio supporting clean diesel and emission reduction initiatives aligned with national sustainability objectives across 25 internal and external stakeholder teams.",
                    "Conducted environmental compliance reviews on major infrastructure projects, ensuring sustainability considerations were integrated into planning and execution phases.",
                    "Designed process improvements that streamlined sustainability reporting, enhanced operational efficiency, and improved cross-team collaboration on emission reduction targets.",
                    "Executed program oversight for interagency budgets, ensuring grant milestones and sustainability deliverables were met on time and within scope.",
                ],
            },
            {
                "title": "Environmental Scientist",
                "org": "Environmental Protection Agency (EPA) Region 4 — Air Quality & Mobile Sources",
                "location": "Atlanta, GA",
                "dates": "2012 – 2015",
                "bullets": [
                    "Directed $12M+ in voluntary diesel emission reduction grants, driving strategic investments in environmental sustainability and clean air initiatives.",
                    "Led sustainability engagement events including 10 SEDC annual partner meetings (100+ attendees), building coalition support for regional environmental programs.",
                    "Delivered Mobile Emissions Modeling Training across 3 states, building partner capacity for sustainability measurement and reporting.",
                ],
            },
        ],
    },
    "renewable_energy": {
        "filename": "Alisha-Somerville-Resume-Renewable-Energy-PM.pdf",
        "headline": "RENEWABLE ENERGY & CLEAN ENERGY PROJECT MANAGER",
        "summary": (
            "Accomplished project manager with 10+ years of experience leading environmental "
            "and clean energy initiatives at EPA Region 4. Proven ability to manage "
            "multi-million-dollar emission reduction portfolios, coordinate cross-agency "
            "stakeholders, and deliver data-driven solutions for energy and environmental "
            "programs. Combines deep expertise in regulatory compliance and environmental "
            "science with PMP-certified project delivery, Lean Six Sigma process optimization, "
            "and a passion for advancing clean energy and sustainability outcomes."
        ),
        "core_competencies": [
            "Clean Energy Program Management",
            "Emission Reduction Strategy",
            "Multi-Million Dollar Portfolio Oversight",
            "Cross-Functional Team Leadership",
            "Regulatory Compliance & Permitting",
            "Stakeholder & Agency Coordination",
            "Data-Driven Decision Making",
            "Risk Assessment & Mitigation",
            "Grant Management & Fund Distribution",
            "Process Optimization (Lean Six Sigma)",
            "Environmental Impact Assessment",
            "Strategic Planning & Roadmapping",
        ],
        "experience": [
            {
                "title": "Physical Scientist / Clean Energy Program Manager",
                "org": "Environmental Protection Agency (EPA) Region 4 — Regional Environmental Partnerships",
                "location": "Atlanta, GA",
                "dates": "2017 – Present",
                "bullets": [
                    "Lead project management for 5+ cross-functional environmental and energy initiatives, aligning with senior stakeholders to deliver clean energy solutions that improved environmental outcomes across the Southeast.",
                    "Achieved a 20% improvement in project performance metrics by applying advanced project management methodologies, monitoring KPIs, and optimizing energy program workflows across 10+ initiatives.",
                    "Developed data analysis frameworks to streamline regulatory compliance for energy and environmental programs, enhancing decision-making and accelerating project delivery timelines.",
                    "As Lead PM for the Kinston Bypass Project, reduced environmental justice impacts by 30% through data-driven methodologies and alternative energy-conscious solutions that balanced community needs with infrastructure goals.",
                    "Built strategic partnerships with State and Federal agencies to advance clean energy objectives and minimize environmental impacts of energy infrastructure projects.",
                ],
            },
            {
                "title": "Physical Scientist / Diesel Emission Reduction Program Manager",
                "org": "Environmental Protection Agency (EPA) Region 4 — Mobile Sources & Diesel Emission Reduction",
                "location": "Atlanta, GA",
                "dates": "2015 – 2017",
                "bullets": [
                    "Managed $8M+ Diesel Reduction Act Grant portfolio supporting clean diesel technology adoption and emission reduction initiatives across the Southeast region.",
                    "Coordinated 25 internal and external stakeholder teams on emission reduction and clean energy transition programs, driving measurable air quality improvements.",
                    "Conducted environmental compliance reviews on energy-related infrastructure projects including major airport, military, and transit developments.",
                    "Designed process improvements for energy program reporting and oversight, streamlining grant management and improving operational efficiency.",
                ],
            },
            {
                "title": "Environmental Scientist / Energy Program Lead",
                "org": "Environmental Protection Agency (EPA) Region 4 — Air Quality & Mobile Sources",
                "location": "Atlanta, GA",
                "dates": "2012 – 2015",
                "bullets": [
                    "Directed $12M+ in voluntary diesel emission reduction grants, driving strategic investments in clean energy technology and environmental sustainability.",
                    "Led 10 annual SEDC partner meetings (100+ attendees), building coalition support for regional clean energy and emission reduction programs.",
                    "Delivered emissions modeling training across 3 states, building partner capacity for energy program measurement and clean technology assessment.",
                ],
            },
        ],
    },
    "transportation": {
        "filename": "Alisha-Somerville-Resume-Transportation-Planning-PM.pdf",
        "headline": "TRANSPORTATION PLANNING & ENVIRONMENTAL PROJECT MANAGER",
        "summary": (
            "Experienced project manager with 10+ years at EPA Region 4 leading "
            "transportation-related environmental initiatives, infrastructure compliance "
            "reviews, and community impact assessments. Demonstrated success managing "
            "complex transportation projects that balance infrastructure goals with "
            "environmental justice, regulatory compliance, and stakeholder needs. "
            "PMP-certified with Lean Six Sigma process optimization expertise and a "
            "proven track record of delivering data-driven solutions for multi-agency "
            "transportation and environmental programs."
        ),
        "core_competencies": [
            "Transportation Project Management",
            "Environmental Impact Assessment",
            "NEPA Compliance & Documentation",
            "Environmental Justice Analysis",
            "Infrastructure Compliance Review",
            "Cross-Agency Stakeholder Coordination",
            "Community Engagement & Outreach",
            "Risk Assessment & Mitigation",
            "Data-Driven Decision Making",
            "Process Improvement (Lean Six Sigma)",
            "Grant Portfolio Management",
            "Multi-Disciplinary Team Leadership",
        ],
        "experience": [
            {
                "title": "Physical Scientist / Transportation Environmental PM",
                "org": "Environmental Protection Agency (EPA) Region 4 — Regional Environmental Partnerships",
                "location": "Atlanta, GA",
                "dates": "2017 – Present",
                "bullets": [
                    "Lead end-to-end project management for 5+ cross-functional transportation and environmental initiatives, coordinating with DOTs, Federal agencies, and community stakeholders to deliver compliant infrastructure solutions.",
                    "As Lead Project Manager for the Kinston Bypass Project, successfully redefined the transportation project scope and reduced environmental justice impacts by 30% through rigorous analysis, alternative routing studies, and community stakeholder engagement.",
                    "Achieved a 20% improvement in project performance metrics across 10+ transportation-environmental initiatives by applying advanced PM methodologies, monitoring KPIs, and optimizing interagency workflows.",
                    "Built and maintained strategic partnerships with State DOTs, FHWA, and Federal agencies, applying best practices in transportation planning to minimize environmental and community impacts.",
                    "Conducted comprehensive reviews of environmental documents for transportation projects, synthesizing complex analyses into structured insights for transportation and environmental leaders.",
                ],
            },
            {
                "title": "Physical Scientist / Infrastructure Environmental Reviewer",
                "org": "Environmental Protection Agency (EPA) Region 4 — Mobile Sources & Diesel Emission Reduction",
                "location": "Atlanta, GA",
                "dates": "2015 – 2017",
                "bullets": [
                    "Conducted comprehensive environmental compliance reviews on major transportation infrastructure projects including the Cincinnati/Northern Kentucky International Airport, Fort Gordon Visitor Center, and Downtown Atlanta Streetcar Project.",
                    "Managed $8M+ Diesel Reduction Act Grants supporting clean transportation initiatives and emission reduction programs across 25 stakeholder teams.",
                    "Designed process improvements for transportation project review and environmental compliance, enhancing team efficiency and regulatory adherence.",
                    "Executed program oversight for interagency transportation budgets, ensuring grant milestones and environmental compliance deliverables were met.",
                ],
            },
            {
                "title": "Environmental Scientist",
                "org": "Environmental Protection Agency (EPA) Region 4 — Air Quality & Mobile Sources",
                "location": "Atlanta, GA",
                "dates": "2012 – 2015",
                "bullets": [
                    "Directed $12M+ in voluntary diesel emission reduction grants, driving strategic investments in clean transportation technology and mobile source emission reduction.",
                    "Provided Mobile Emissions Modeling Training for State and local transportation representatives across 3 states, building capacity for transportation air quality analysis.",
                    "Led project management for 10 annual SEDC partner meetings (100+ attendees), coordinating logistics across transportation and environmental stakeholders.",
                ],
            },
        ],
    },
    "federal": {
        "filename": "Alisha-Somerville-Resume-Federal-Government.pdf",
        "headline": "MANAGEMENT & PROGRAM ANALYST / PHYSICAL SCIENTIST",
        "summary": (
            "Dedicated federal employee with 10+ years of progressive experience at "
            "EPA Region 4, leading cross-functional environmental programs, managing "
            "multi-million-dollar grant portfolios, and driving process transformation "
            "across interagency partnerships. Expertise in NEPA compliance, environmental "
            "regulatory oversight, program analysis, and stakeholder coordination. "
            "PMP-certified project management professional with Lean Six Sigma Green Belt "
            "and Certified Scrum Master credentials. Recipient of two Bronze Medals for "
            "Commendable Service."
        ),
        "core_competencies": [
            "Federal Program Management",
            "NEPA Compliance & Oversight",
            "Interagency Coordination",
            "Grant Portfolio Management ($20M+)",
            "Environmental Regulatory Compliance",
            "Cross-Functional Team Leadership",
            "Data Analysis & Reporting",
            "Budget Management & Fund Distribution",
            "Stakeholder Engagement (25+ teams)",
            "Process Improvement (Lean Six Sigma)",
            "Risk Assessment & Performance",
            "Change Management & Adoption",
        ],
        "experience": [
            {
                "title": "Physical Scientist (GS-equivalent)",
                "org": "Environmental Protection Agency (EPA) Region 4 — Regional Environmental Partnerships",
                "location": "Atlanta, GA",
                "dates": "2017 – Present",
                "bullets": [
                    "Lead end-to-end project management for 5+ cross-functional federal environmental initiatives, aligning with senior leadership and interagency stakeholders to deliver solutions improving environmental outcomes and human health.",
                    "Identified and managed project risks across 10+ cross-functional initiatives using advanced federal project management methodologies; achieved a 20% improvement in program performance metrics through KPI monitoring and workflow optimization.",
                    "As Lead Project Manager for the Kinston Bypass Project, redefined project scope and reduced environmental justice impacts by 30%, demonstrating data-driven federal decision-making and interagency coordination.",
                    "Developed and implemented data analysis frameworks to streamline federal environmental regulatory compliance, enhancing decision-making and improving program outcomes.",
                    "Built and maintained strategic partnerships with State and Federal agencies, ensuring adherence to federal environmental planning standards and interagency protocols.",
                ],
            },
            {
                "title": "Physical Scientist (GS-equivalent)",
                "org": "Environmental Protection Agency (EPA) Region 4 — Mobile Sources & Diesel Emission Reduction",
                "location": "Atlanta, GA",
                "dates": "2015 – 2017",
                "bullets": [
                    "Managed stakeholder engagement across 25 internal and external teams on federal diesel emission reduction programs, overseeing $8M+ Diesel Reduction Act Grant portfolio.",
                    "Conducted federal environmental compliance reviews on major infrastructure projects: Cincinnati/Northern Kentucky International Airport, Fort Gordon Visitor Center, Downtown Atlanta Streetcar Project.",
                    "Executed program oversight for $250K interagency budgets, ensuring grant agreement compliance, fund distribution, and inter-bureau coordination.",
                    "Designed and implemented federal process improvements that streamlined project organization, work prioritization, and operational effectiveness.",
                ],
            },
            {
                "title": "Environmental Scientist (GS-equivalent)",
                "org": "Environmental Protection Agency (EPA) Region 4 — Air Quality & Mobile Sources",
                "location": "Atlanta, GA",
                "dates": "2012 – 2015",
                "bullets": [
                    "Directed technical oversight managing $12M+ in federal voluntary diesel emission reduction grants, driving strategic environmental investments.",
                    "Led logistics and project management for 10 SEDC annual partner meetings (100+ attendees), ensuring seamless interagency coordination.",
                    "Fostered cross-functional federal partnerships, providing Mobile Emissions Modeling Training for State and local representatives across 3 states.",
                    "Led large-scale federal program management initiatives through adoption and change management, ensuring fiscal management and framework compliance.",
                ],
            },
        ],
    },
}


def build_styles(theme):
    """Create paragraph styles themed to the industry."""
    styles = getSampleStyleSheet()
    primary = HexColor(theme["primary"])
    accent = HexColor(theme["accent"])

    styles.add(ParagraphStyle(
        "ResumeName", fontName="Helvetica-Bold", fontSize=15,
        textColor=primary, alignment=TA_CENTER, spaceAfter=4, leading=18,
    ))
    styles.add(ParagraphStyle(
        "ResumeHeadline", fontName="Helvetica", fontSize=9.5,
        textColor=accent, alignment=TA_CENTER, spaceAfter=3,
        tracking=2, leading=12,
    ))
    styles.add(ParagraphStyle(
        "ContactLine", fontName="Helvetica", fontSize=8,
        textColor=HexColor("#444444"), alignment=TA_CENTER, spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        "SectionHead", fontName="Helvetica-Bold", fontSize=9.5,
        textColor=primary, spaceBefore=4, spaceAfter=2,
        tracking=1.5,
    ))
    styles.add(ParagraphStyle(
        "Summary", fontName="Helvetica", fontSize=8.5,
        textColor=HexColor("#333333"), alignment=TA_JUSTIFY,
        leading=11, spaceAfter=1,
    ))
    styles.add(ParagraphStyle(
        "JobTitle", fontName="Helvetica-Bold", fontSize=9,
        textColor=HexColor("#222222"), spaceBefore=3, spaceAfter=0,
    ))
    styles.add(ParagraphStyle(
        "JobOrg", fontName="Helvetica-Oblique", fontSize=8,
        textColor=HexColor("#555555"), spaceAfter=0, leading=10,
    ))
    styles.add(ParagraphStyle(
        "JobMeta", fontName="Helvetica", fontSize=7.5,
        textColor=HexColor("#777777"), spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        "ResumeBullet", fontName="Helvetica", fontSize=8,
        textColor=HexColor("#333333"), leftIndent=14, firstLineIndent=-10,
        leading=10, spaceAfter=1, alignment=TA_JUSTIFY,
    ))
    styles.add(ParagraphStyle(
        "CompSmall", fontName="Helvetica", fontSize=7.5,
        textColor=HexColor("#444444"), leading=9.5,
    ))
    styles.add(ParagraphStyle(
        "SmallItem", fontName="Helvetica", fontSize=8,
        textColor=HexColor("#333333"), leading=10, spaceAfter=1,
    ))
    return styles


def section_hr(theme):
    return HRFlowable(
        width="100%", thickness=0.5, color=HexColor(theme["line"]),
        spaceBefore=0, spaceAfter=2,
    )


def build_resume(key, version):
    theme = THEMES[key]
    styles = build_styles(theme)
    filepath = os.path.join(OUTPUT_DIR, version["filename"])

    doc = SimpleDocTemplate(
        filepath, pagesize=letter,
        topMargin=0.35 * inch, bottomMargin=0.35 * inch,
        leftMargin=0.55 * inch, rightMargin=0.55 * inch,
    )

    story = []

    # ── Header ──────────────────────────────────────────────────────────────
    story.append(Paragraph(CONTACT["name"], styles["ResumeName"]))
    story.append(Paragraph(version["headline"], styles["ResumeHeadline"]))
    contact_line = (
        f'{CONTACT["location"]}  ·  {CONTACT["phone"]}  ·  '
        f'{CONTACT["email"]}  ·  {CONTACT["linkedin"]}'
    )
    story.append(Paragraph(contact_line, styles["ContactLine"]))
    story.append(section_hr(theme))

    # ── Professional Summary ────────────────────────────────────────────────
    story.append(Paragraph("PROFESSIONAL SUMMARY", styles["SectionHead"]))
    story.append(Paragraph(version["summary"], styles["Summary"]))
    story.append(section_hr(theme))

    # ── Core Competencies (two-column table) ────────────────────────────────
    story.append(Paragraph("CORE COMPETENCIES", styles["SectionHead"]))
    comps = version["core_competencies"]
    half = (len(comps) + 1) // 2
    col1 = comps[:half]
    col2 = comps[half:]
    table_data = []
    for i in range(half):
        left = f"•  {col1[i]}" if i < len(col1) else ""
        right = f"•  {col2[i]}" if i < len(col2) else ""
        table_data.append([
            Paragraph(left, styles["CompSmall"]),
            Paragraph(right, styles["CompSmall"]),
        ])
    comp_table = Table(table_data, colWidths=[3.3 * inch, 3.3 * inch])
    comp_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
    ]))
    story.append(comp_table)
    story.append(section_hr(theme))

    # ── Professional Experience ─────────────────────────────────────────────
    story.append(Paragraph("PROFESSIONAL EXPERIENCE", styles["SectionHead"]))
    for job in version["experience"]:
        story.append(Paragraph(job["title"], styles["JobTitle"]))
        story.append(Paragraph(job["org"], styles["JobOrg"]))
        story.append(Paragraph(
            f'{job["location"]}  |  {job["dates"]}', styles["JobMeta"]
        ))
        for bullet in job["bullets"]:
            story.append(Paragraph(f"▸  {bullet}", styles["ResumeBullet"]))

    story.append(section_hr(theme))

    # ── Education + Certifications + Awards (combined compact block) ──────
    story.append(Paragraph("EDUCATION", styles["SectionHead"]))
    story.append(Paragraph(EDUCATION, styles["SmallItem"]))

    left_col = [Paragraph("CERTIFICATIONS & TRAINING", styles["SectionHead"])]
    for cert in CERTIFICATIONS:
        left_col.append(Paragraph(f"▸  {cert}", styles["SmallItem"]))

    right_col = [Paragraph("AWARDS & RECOGNITION", styles["SectionHead"])]
    for award in AWARDS:
        right_col.append(Paragraph(f"▸  {award}", styles["SmallItem"]))

    bottom_table = Table(
        [[left_col, right_col]],
        colWidths=[3.3 * inch, 3.6 * inch],
    )
    bottom_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("LEFTPADDING", (0, 0), (0, -1), 0),
        ("RIGHTPADDING", (-1, 0), (-1, -1), 0),
    ]))
    story.append(bottom_table)

    # ── Build ───────────────────────────────────────────────────────────────
    doc.build(story)
    print(f"  ✓ {version['filename']}")


def main():
    print("Generating industry-tailored resumes for Alisha Somerville...\n")
    for key, version in VERSIONS.items():
        build_resume(key, version)
    print(f"\nDone — {len(VERSIONS)} resumes saved to {OUTPUT_DIR}/")


if __name__ == "__main__":
    main()

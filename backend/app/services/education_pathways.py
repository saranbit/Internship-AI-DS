"""
Education Pathways & High-Frequency Career Query Engine
Handles cross-discipline switches, entrance exam regulations, alternative pathways,
and complex career transitions with 100% legal precision and student-friendly clarity.
"""

import re
from typing import Optional, Dict, Any

def get_specialized_pathway_response(query: str) -> Optional[Dict[str, Any]]:
    q = query.lower().strip()

    # Case 1: Dermatologist without NEET / Medicine without NEET
    if ("dermatolog" in q or "skin" in q) and ("neet" in q or "without" in q or "alternative" in q):
        return {
            "intent": "education_pathway",
            "career": "Dermatologist",
            "message": (
                "### 🩺 Becoming a Dermatologist Without NEET: The Legal Truth & Alternative Pathways\n\n"
                "#### ⚠️ 1. The Regulated Medical Truth\n"
                "In India and most countries, **you CANNOT become a licensed medical Dermatologist without clearing NEET**.\n\n"
                "- A **Dermatologist** is a licensed medical doctor who treats pathological skin diseases (melanoma, severe eczema, psoriasis, autoimmune disorders), performs invasive skin surgeries, and prescribes prescription drugs.\n"
                "- Under the **National Medical Commission (NMC) Act**, this strictly requires:\n"
                "  1. **NEET-UG** -> **MBBS Degree** (5.5 years with hospital internship)\n"
                "  2. **NEET-PG / NExT** -> **MD in Dermatology, Venereology & Leprosy (DVL)** (3 years residency)\n"
                "- *Any claim that a short diploma qualifies you to legally practice as a medical dermatologist is inaccurate and unlawful.*\n\n"
                "---\n\n"
                "#### ✨ 2. Legitimate High-Growth Alternative Skincare Careers (No NEET Required)\n"
                "If your passion is skin health, aesthetic enhancements, and beauty wellness, you can pursue thriving careers **without NEET**:\n\n"
                "| Pathway | Degree / Certification | Duration | What You Can Do | What You Cannot Do |\n"
                "| :--- | :--- | :--- | :--- | :--- |\n"
                "| **Clinical Aesthetician** | B.Sc in Aesthetic Science / CIDESCO / CIBTAC Diploma | 1–3 Years | Chemical peels, hydrafacials, skin analysis, operating non-ablative cosmetic machines | Cannot prescribe medical drugs or perform surgical biopsies |\n"
                "| **Cosmetic Formulator / Chemist** | B.Sc / B.Tech / M.Sc in Cosmetic Technology | 3–4 Years | Formulate skincare products (serums, sunscreens, moisturizers) for beauty brands | Does not treat clinical patients |\n"
                "| **Laser & Beauty Therapist** | Diploma in Cosmetology & Laser Therapy | 6–12 Months | Work in medical spas, conduct laser hair reduction, microdermabrasion | Operates under dermatologist supervision |\n"
                "| **Trichologist (Non-Medical)** | Certified Trichology Diploma | 6–12 Months | Hair & scalp analysis, recommending topical wellness routines | Cannot perform surgical hair transplants |\n\n"
                "#### 🚀 Actionable Recommendation:\n"
                "1. If you want to diagnose diseases, prescribe medication, and perform medical surgery: **Prepare dedicatedly for NEET-UG and pursue MBBS + MD Dermatology**.\n"
                "2. If you are passionate about aesthetic treatments, skin wellness, or launching a skincare clinic/brand: **Enroll in a B.Sc in Cosmetology or CIDESCO International Diploma**."
            ),
            "speech_text": "In India, you cannot become a licensed medical dermatologist without NEET and an MBBS degree. However, you can pursue flourishing alternative skincare careers without NEET, such as becoming a Clinical Aesthetician, Laser Therapist, or Cosmetic Formulator through B.Sc Cosmetology or CIDESCO diplomas."
        }

    # Case 2: Commerce to Software Engineering / Coding
    if ("commerce" in q or "b.com" in q or "bcom" in q or "arts" in q or "non-cs" in q or "non cs" in q) and ("software" in q or "coding" in q or "developer" in q or "tech" in q):
        return {
            "intent": "career_transition",
            "career": "Software Engineer",
            "message": (
                "### 💻 Can a Commerce Student Become a Software Engineer? (Yes, Absolutely!)\n\n"
                "**Yes!** The tech industry prioritizes problem-solving ability, algorithmic thinking, and real code portfolios over a formal engineering degree.\n\n"
                "#### 🛣️ 3 Proven Pathways into Tech for Commerce Students:\n\n"
                "1. **Academic Degree Route (BCA -> MCA):**\n"
                "   - Enroll in a **BCA (Bachelor of Computer Applications)** or **B.Sc IT** (most universities accept 10+2 from any stream, often requiring Mathematics).\n"
                "   - Follow up with an **MCA (Master of Computer Applications)** to gain parity with B.Tech graduates in tier-1 enterprise campus placements.\n\n"
                "2. **Skills & Portfolio-First Route (Fastest - 6 to 9 Months):**\n"
                "   - **Step 1:** Master one core language: **Python** or **JavaScript / TypeScript**.\n"
                "   - **Step 2:** Learn modern full-stack web development: **React, Node.js, Express, PostgreSQL**.\n"
                "   - **Step 3:** Build 3 production-grade deployed applications with GitHub code repos.\n"
                "   - **Step 4:** Contribute to open-source and apply for startups as a Junior Full Stack or Frontend Developer.\n\n"
                "3. **FinTech Niche Route (High Value Blend):**\n"
                "   - Combine your commerce knowledge (banking, ledger systems, trading, tax) with coding.\n"
                "   - Build FinTech analytics, automated trading bots, or financial dashboards using Python and SQL."
            ),
            "speech_text": "Yes, absolutely! Commerce students can become software engineers either through a BCA and MCA degree, or through a skills-first route by mastering JavaScript or Python, building GitHub projects, and applying for developer roles."
        }

    # Case 3: High Salary with Less Coding / Low Coding Careers
    if ("less coding" in q or "no coding" in q or "without coding" in q or "less code" in q) and ("salary" in q or "career" in q or "high" in q or "good" in q):
        return {
            "intent": "career_recommendation",
            "career": "Product Manager",
            "message": (
                "### 💼 Top High-Paying Careers with Little to No Coding\n\n"
                "You do not need to write thousands of lines of code to earn top-tier tech or corporate salaries. Here are the leading high-earning low-code paths:\n\n"
                "| Career | Average Compensation | What You Do | Coding Level |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| **Product Manager (PM)** | ₹14–40+ LPA ($120k–$200k) | Define product strategy, roadmaps, customer research, and coordinate engineers | **Zero to Minimal** (Understanding tech concepts) |\n"
                "| **UI/UX Designer** | ₹8–28 LPA ($85k–$150k) | Design interactive user experiences, wireframes, and prototypes in Figma | **Zero Coding** (Visual & user psychology) |\n"
                "| **Cybersecurity GRC Analyst** | ₹9–30 LPA ($95k–$160k) | Governance, risk management, regulatory compliance (ISO 27001, SOC2), security auditing | **Minimal to No Coding** (Policy & networks) |\n"
                "| **Management Consultant** | ₹16–50+ LPA ($130k–$250k) | Advise corporate executives on strategy, cost reduction, and market entry | **No Coding** (Financial & business modeling) |\n"
                "| **Investment Banker** | ₹18–60+ LPA ($140k–$300k) | Structure IPOs, mergers and acquisitions, capital raising | **No Coding** (Excel financial valuation) |\n"
                "| **Data / Business Analyst** | ₹7–22 LPA ($75k–$130k) | Create executive business dashboards and extract insights using SQL & Power BI | **Low Coding** (SQL queries & BI formulas) |\n\n"
                "#### 💡 Top Recommendation:\n"
                "If you enjoy tech and user experience, look into **UI/UX Design** or **Product Management**. If you enjoy finance and analytical strategy, explore **Investment Banking** or **Management Consulting**."
            ),
            "speech_text": "Top high-paying careers with little to no coding include Product Management, UI/UX Design, Cybersecurity Governance and Compliance, Management Consulting, and Investment Banking. These roles focus on business strategy, design, or analytical modeling rather than software programming."
        }

    # Case 4: Will AI Replace Data Analysts / Tech Jobs
    if ("replace" in q or "job loss" in q or "future" in q or "threat" in q) and ("ai" in q or "artificial intelligence" in q) and ("data" in q or "analyst" in q or "coder" in q or "developer" in q):
        return {
            "intent": "concept_explanation",
            "career": "Data Analyst",
            "message": (
                "### 🤖 Is AI Going to Replace Data Analysts & Developers?\n\n"
                "**The Short Answer:** AI will **not replace Data Analysts**, but **Data Analysts who use AI will replace those who don't**.\n\n"
                "#### 📊 What AI Automates Today:\n"
                "- Routine SQL query syntax generation\n"
                "- Automated cleaning of standard missing values\n"
                "- Basic boilerplate charts and dashboard visualization code\n\n"
                "#### 🧠 What AI CANNOT Replace (Human Moat):\n"
                "1. **Business Context & Problem Formulation:** Asking the right commercial questions (e.g., *'Why did customer churn spike in the southern region despite price discounts?'*).\n"
                "2. **Data Truth & Hallucination Auditing:** Verifying whether corporate data pipelines have upstream errors or schema drifts.\n"
                "3. **Cross-Functional Stakeholder Influence:** Presenting insights to non-technical CEOs and negotiating operational changes.\n\n"
                "#### 🛠️ How to Future-Proof Your Career:\n"
                "- Shift from basic syntax memorization to **Storytelling with Data** and **Domain Understanding**.\n"
                "- Master AI-assisted workflows: Learn to use LLM copilots, automated forecasting, and predictive analytics.\n"
                "- Build high-level strategic reasoning and communication skills."
            ),
            "speech_text": "AI will not replace Data Analysts, but analysts who use AI will replace those who do not. AI handles repetitive SQL syntax and basic charts, while human analysts provide business context, strategic problem formulation, and stakeholder communication."
        }

    # Case 5: Becoming a Pilot after 12th
    if ("pilot" in q or "aviation" in q) and ("12th" in q or "after school" in q or "how to become" in q or "cpl" in q):
        return {
            "intent": "education_pathway",
            "career": "Commercial Pilot",
            "message": (
                "### ✈️ How to Become a Commercial Pilot After 12th\n\n"
                "#### 📋 1. Essential Eligibility Requirements:\n"
                "- **Academic:** Passed 10+2 with **Physics & Mathematics** (minimum 50% aggregate).\n"
                "  *(Note: If you took Commerce or Biology, you can clear Physics & Math via NIOS open school on-demand exams).*\n"
                "- **Age:** Minimum 17 years to join flying school; 18 years for Commercial Pilot License (CPL) issuance.\n"
                "- **Medical Fitness:** Must clear **DGCA Class 2 Medical** followed by **DGCA Class 1 Medical Examination**.\n\n"
                "---\n\n"
                "#### 🛣️ 2. The Two Primary Pathways:\n\n"
                "**Option A: Cadet Pilot Program (Pre-Selected by Airline - Recommended)**\n"
                "- Programs offered by airlines like **IndiGo, Air India, and SpiceJet** in partnership with certified flight schools.\n"
                "- **Advantage:** You receive a Letter of Intent (LOI) ensuring job placement as a Junior First Officer upon completing training.\n"
                "- **Investment:** Approximately ₹80 Lakhs – ₹1.1 Crore.\n\n"
                "**Option B: Conventional Flying School Route (Flexible)**\n"
                "1. **DGCA Ground Exams:** Clear 5 theory exams (Air Regulations, Meteorology, Air Navigation, Technical General, Technical Specific).\n"
                "2. **Flying Hours:** Complete **200 flight hours** (solo, dual, instrument, cross-country, night) at a DGCA-approved Flying Training Organization (FTO).\n"
                "3. **CPL Issuance:** Receive your Commercial Pilot License.\n"
                "4. **Type Rating:** Complete Type Rating on Airbus A320 or Boeing 737 (~₹20–25 Lakhs).\n"
                "- **Investment:** Approximately ₹45–65 Lakhs."
            ),
            "speech_text": "To become a commercial pilot after 12th, you must have Physics and Math and clear DGCA Class 1 medicals. You can either join an airline Cadet Pilot Program with guaranteed job placement, or take the conventional route by logging 200 flight hours, clearing DGCA ground exams, obtaining your CPL, and completing an airline type rating."
        }

    # Case 6: Careers Available After B.Com
    if ("b.com" in q or "bcom" in q or "commerce graduate" in q) and ("career" in q or "after" in q or "scope" in q or "what next" in q or "options" in q):
        return {
            "intent": "career_recommendation",
            "career": "Chartered Accountant (CA)",
            "message": (
                "### 📊 Top Career Options After B.Com (Commerce Degree)\n\n"
                "A B.Com degree opens doors across high finance, corporate management, technology analytics, and law:\n\n"
                "| Pathway | Course / Qualification | Target Roles | Salary Outlook |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| **Elite Professional Finance** | Chartered Accountant (CA via Direct Entry) / US CPA | Statutory Auditor, Tax Partner, Financial Controller | ₹9–35+ LPA |\n"
                "| **Global Capital Markets** | CFA (Chartered Financial Analyst) | Portfolio Manager, Equity Research Analyst, Investment Banker | ₹12–40+ LPA |\n"
                "| **Corporate Management** | MBA (Finance, Marketing, Business Analytics) via CAT/GMAT | Management Consultant, Product Manager, Brand Manager | ₹14–32+ LPA |\n"
                "| **FinTech & Analytics** | Data Analytics Certification (SQL, Power BI, Python) | Financial Data Analyst, Business Intelligence Specialist | ₹6–18 LPA |\n"
                "| **Legal & Governance** | 3-Year LLB (Corporate Law) | In-House Legal Counsel, Compliance Officer | ₹8–25 LPA |\n"
                "| **Public Administration** | UPSC Civil Services / RBI Grade B / SBI PO | Banking PO, Civil Services Officer (IAS/IPS) | ₹9–20 LPA + Perks |\n\n"
                "#### 🎯 Next Step Advice:\n"
                "- If you love numbers and auditing: **Register for CA Intermediate under the direct entry scheme** or pursue **CFA**.\n"
                "- If you want executive leadership: **Prepare for CAT/XAT for top IIMs or business schools**."
            ),
            "speech_text": "After B.Com, your top pathways include pursuing Chartered Accountancy (CA) through direct entry, taking the CFA for investment banking and equity research, preparing for an MBA via CAT, pivoting to Business Analytics with SQL and Power BI, or pursuing a 3-year LLB for corporate law."
        }

    # Case 7: Cybersecurity Without CS Degree
    if ("cybersecurity" in q or "cyber security" in q or "ethical hacking" in q) and ("without" in q or "degree" in q or "non-cs" in q or "arts" in q):
        return {
            "intent": "career_transition",
            "career": "Cybersecurity Analyst",
            "message": (
                "### 🛡️ Breaking into Cybersecurity Without a Computer Science Degree\n\n"
                "**Yes, you can!** Cybersecurity is one of the most meritocratic fields in technology. Employers care far more about what vulnerabilities you can find and defend against than what degree is on your wall.\n\n"
                "#### 🪜 The Step-by-Step 6-Month Roadmap:\n\n"
                "1. **Build Networking Fundamentals (Month 1):**\n"
                "   - Master OSI model, TCP/IP, DNS, Subnetting, Firewalls, and Linux command line.\n"
                "   - *Resource:* Professor Messer's Network+ & Security+ video series (Free).\n\n"
                "2. **Hands-On Cyber Labs (Months 2–4):**\n"
                "   - Register on **TryHackMe** and complete the *Pre-Security* and *Junior Penetration Tester* paths.\n"
                "   - Practice defensive operations on **HackTheBox (Sherlocks)** and analyze PCAP packet captures in Wireshark.\n\n"
                "3. **Industry Respected Certifications (Months 4–5):**\n"
                "   - Target **CompTIA Security+** (industry gold standard entry-level certification).\n"
                "   - For hands-on defense: **Blue Team Level 1 (BTL1)** or **Certified AppSec Practitioner (CAP)**.\n\n"
                "4. **Target Entry Roles (Month 6):**\n"
                "   - Apply for **Junior SOC (Security Operations Center) Analyst**, **Vulnerability Assessment Specialist**, or **Information Security Associate**."
            ),
            "speech_text": "You can definitely get into cybersecurity without a computer science degree. Focus on networking fundamentals, hands-on practice on TryHackMe and HackTheBox, and earn recognized certifications like CompTIA Security+ to qualify for junior SOC analyst roles."
        }

    return None

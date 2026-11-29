import json
from pathlib import Path

DATA_FILE = Path("backend/app/data/careers.json")

ADDITIONAL_CAREERS = [
    {
        "id": "surgeon",
        "name": "General & Specialized Surgeon",
        "category": "Medical & Healthcare",
        "aliases": ["surgeon", "general surgeon", "orthopedic surgeon", "cardiac surgeon", "neurosurgeon", "surgical specialist", "surgery doctor"],
        "description": "Medical specialist who treats diseases, injuries, and deformities by invasive, minimally invasive, or robotic surgical operations.",
        "responsibilities": [
            "Perform emergency and elective operations (laparoscopic, open, and robotic)",
            "Review pre-operative diagnostic imaging and plan surgical approaches",
            "Direct operating room team and manage post-operative surgical ICU care",
            "Prescribe post-surgical wound care, pain management, and rehabilitation regimens"
        ],
        "skills": ["Surgical Technique", "Laparoscopy", "Patient Resuscitation", "Sterile Protocol", "High Manual Dexterity", "Trauma Management"],
        "technical_skills": {
            "beginner": ["Surgical Anatomy", "Wound Suturing", "Sterility Maintenance", "Pre-op Triage"],
            "intermediate": ["Laparoscopic Trocar Insertion", "Appendectomy / Cholecystectomy", "Vascular Hemostasis"],
            "advanced": ["Robotic Surgery (da Vinci)", "Microvascular Reconstruction", "Major Trauma Laparotomy"]
        },
        "soft_skills": ["Unshakable Composure", "Stamina", "Decisiveness Under Pressure", "High Hand-Eye Coordination"],
        "tools": ["Surgical Scalpels", "da Vinci Robotic Console", "Electrocautery Diathermy", "Laparoscopic Tower", "Surgical Staplers"],
        "education": "10+2 PCB -> Clear NEET-UG -> MBBS (5.5 years) -> Clear NEET-PG -> MS in General Surgery (3 years) -> M.Ch / DNB Super-specialty (3 years) for neuro, cardiac, or plastic surgery.",
        "certifications": ["MS General Surgery (NMC / Royal College FRCS)", "Fellowship in Minimal Access Surgery (FMAS)"],
        "projects": {"beginner": [{"title": "Post-Operative Wound Infection Audit", "description": "Assess surgical site infection rates across 100 elective general surgery cases."}]},
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "NEET-UG & MBBS Degree", "description": "Qualify NEET-UG, complete 4.5 years MBBS plus 1 year rotating hospital internship.", "duration": "5.5 Years"},
            {"phase": "Phase 2", "level": "Intermediate", "title": "NEET-PG & MS General Surgery", "description": "Complete 3 years residency in general surgery handling emergency trauma, appendectomies, and hernias.", "duration": "3 Years"},
            {"phase": "Phase 3", "level": "Advanced", "title": "Super-specialization (M.Ch / Fellowship)", "description": "3-year fellowship in Surgical Oncology, Neurosurgery, or Minimal Access Surgery.", "duration": "3 Years"}
        ],
        "job_titles": ["Junior Resident Surgery", "Senior Resident Surgeon", "Consultant Surgeon", "Chief of Surgery"],
        "career_progression": ["Surgical Resident (0-3 yrs)", "Senior Resident (3-6 yrs)", "Consultant Surgeon (6-12 yrs)", "Chief of Surgery (12+ yrs)"],
        "salary": {"range_inr": "₹15 LPA – ₹70+ LPA", "range_usd": "$320,000 – $600,000+", "experience_breakdown": {"entry": "₹15–22 LPA", "mid": "₹25–45 LPA", "senior": "₹50–80+ LPA"}, "disclaimer": "Surgical earnings depend heavily on operating volume and specialization."},
        "market_outlook": "Perennially strong demand worldwide for skilled general and super-specialty surgeons.",
        "related_careers": ["General Physician", "Dermatologist", "Anesthesiologist", "Dentist"],
        "faqs": [{"question": "How long does it take to become a surgeon in India?", "answer": "Approximately 8.5 to 11.5 years: 5.5 years MBBS + 3 years MS General Surgery + optional 3 years M.Ch super-specialization."}]
    },
    {
        "id": "dentist",
        "name": "Dentist (Dental Surgeon)",
        "category": "Medical & Healthcare",
        "aliases": ["dentist", "dental surgeon", "orthodontist", "endodontist", "periodontist", "oral surgeon", "bds doctor"],
        "description": "Doctor of dental medicine who diagnoses, prevents, and treats conditions, infections, and diseases of the teeth, gums, and oral maxillofacial region.",
        "responsibilities": [
            "Perform dental restorations, root canal treatments (RCT), crown placements, and extractions",
            "Examine intraoral radiographs, OPGs, and CBCT scans to identify caries and bone loss",
            "Administer local dental anesthesia and manage anxious pediatric and adult dental patients",
            "Design cosmetic smile makeovers using porcelain veneers and orthodontic aligners"
        ],
        "skills": ["Endodontics", "Prosthodontics", "Oral Surgery", "Local Anesthesia", "Rotary RCT", "Dental Radiography"],
        "technical_skills": {
            "beginner": ["Dental Anatomy", "Conservative Dentistry", "Scaling & Polishing", "Cavity Preparation"],
            "intermediate": ["Rotary Root Canal Treatment", "Crown & Bridge Impressions", "Dental Extractions"],
            "advanced": ["Dental Implantology", "Invisalign Orthodontic Planning", "Impacted Wisdom Tooth Surgery"]
        },
        "soft_skills": ["Delicate Touch", "Patience", "Aesthetic Eye", "Interpersonal Communication"],
        "tools": ["Dental Chair Unit", "Rotary Handpiece", "Apex Locator", "Dental RVG Sensor", "Autoclave Sterilizer"],
        "education": "10+2 PCB -> Qualify NEET-UG -> BDS (Bachelor of Dental Surgery, 5 years including 1-year internship) -> State Dental Council Registration. Optional: MDS (Master of Dental Surgery, 3 years).",
        "certifications": ["BDS (Dental Council of India / ADA)", "MDS in Orthodontics / Endodontics (Optional)", "Fellowship in Oral Implantology"],
        "projects": {"beginner": [{"title": "Rotary Endodontics Clinical Study", "description": "Compare instrumentation time and canal shaping efficacy between manual and rotary NiTi files on extracted molars."}]},
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "NEET-UG & BDS Degree", "description": "Clear NEET-UG and complete 4 years academic BDS + 1 year compulsory paid rotatory internship.", "duration": "5 Years"},
            {"phase": "Phase 2", "level": "Intermediate", "title": "Clinical Practice or MDS", "description": "Work in established dental clinics or clear NEET-MDS for 3 years master's residency in Orthodontics, Prosthodontics, or Endodontics.", "duration": "2-3 Years"},
            {"phase": "Phase 3", "level": "Advanced", "title": "Independent Dental Clinic Ownership", "description": "Set up a multi-chair digital dental clinic offering cosmetic dentistry, implants, and laser treatments.", "duration": "Ongoing"}
        ],
        "job_titles": ["Associate Dentist", "Senior Dental Surgeon", "Consultant Orthodontist", "Chief Dental Director"],
        "career_progression": ["Intern Dentist", "Associate Dentist (0-2 yrs)", "Consultant MDS (2-5 yrs)", "Dental Clinic Owner (5+ yrs)"],
        "salary": {"range_inr": "₹4.5 LPA – ₹25+ LPA", "range_usd": "$150,000 – $260,000", "experience_breakdown": {"entry": "₹4–6 LPA", "mid": "₹8–15 LPA", "senior": "₹16–30+ LPA"}, "disclaimer": "Dentist earnings grow significantly through private clinic ownership and implant procedures."},
        "market_outlook": "Rapidly growing demand driven by cosmetic smile aesthetics, clear aligners, and dental tourism.",
        "related_careers": ["General Physician", "Surgeon", "Dermatologist"],
        "faqs": [{"question": "Does BDS require NEET in India?", "answer": "Yes. Admission to BDS in all government and private dental colleges in India strictly requires qualifying NEET-UG."}]
    },
    {
        "id": "pharmacist",
        "name": "Pharmacist & Pharmaceutical Scientist",
        "category": "Medical & Healthcare",
        "aliases": ["pharmacist", "clinical pharmacist", "pharmacy", "drug inspector", "formulation scientist", "b.pharm", "pharm.d"],
        "description": "Healthcare and pharmaceutical professional specialized in drug compounding, clinical pharmacology, medication therapy management, and pharmaceutical manufacturing.",
        "responsibilities": [
            "Review prescription orders for drug-drug interactions, contraindications, and therapeutic dosage",
            "Dispense regulated prescription medicines and counsel patients on adverse effects",
            "Oversee drug synthesis, granulation, tablet coating, and aseptic injectable filling in pharma manufacturing",
            "Conduct clinical drug trials, pharmacovigilance adverse event reporting, and FDA regulatory filings"
        ],
        "skills": ["Pharmacology", "Pharmacokinetics", "Clinical Drug Dispensing", "Quality Assurance (QA/QC)", "Good Manufacturing Practice (GMP)", "Pharmacovigilance"],
        "technical_skills": {
            "beginner": ["Pharmaceutical Chemistry", "Dosage Calculations", "Pharmacognosy", "Drug Formulations"],
            "intermediate": ["HPLC / Spectrophotometry", "Clinical Pharmacology", "Pharmacovigilance Databases (Argus)", "ICH Guidelines"],
            "advanced": ["Bioavailability & Bioequivalence Studies", "Monoclonal Antibody Formulations", "Regulatory Submissions (US FDA IND/NDA)"]
        },
        "soft_skills": ["Precision Accuracy", "Ethical Responsibility", "Patient Communication", "Scientific Rigor"],
        "tools": ["HPLC Chromatography", "Dissolution Apparatus", "Tablet Compression Machine", "Argus Safety Software", "Electronic Dispensing Systems"],
        "education": "10+2 PCB/PCM -> B.Pharm (Bachelor of Pharmacy, 4 years) or Pharm.D (Doctor of Pharmacy, 6 years) -> State Pharmacy Council Registration. Optional: M.Pharm in Pharmacology/Pharmaceutics.",
        "certifications": ["Registered Pharmacist License (PCI / Board of Pharmacy)", "Certified Regulatory Affairs Professional (RAC)", "Certified Pharmacovigilance Professional"],
        "projects": {"beginner": [{"title": "Tablet Dissolution & Stability Profiling", "description": "Formulate paracetamol tablets and measure dissolution profiles across differing pH buffers using USP dissolution tester."}]},
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "B.Pharm / Pharm.D Degree", "description": "Complete 4-year B.Pharm or 6-year Pharm.D studying medicinal chemistry, pharmacology, and pharmaceutics.", "duration": "4-6 Years"},
            {"phase": "Phase 2", "level": "Intermediate", "title": "Hospital or Industrial Immersion", "description": "Join pharmaceutical R&D, clinical trials CRO, or hospital pharmacy.", "duration": "1-3 Years"},
            {"phase": "Phase 3", "level": "Advanced", "title": "R&D Scientist / Drug Regulatory Manager", "description": "Lead global regulatory filings, clinical pharmacology studies, or manage regional pharmaceutical operations.", "duration": "4+ Years"}
        ],
        "job_titles": ["Clinical Pharmacist", "Quality Control Chemist", "Drug Inspector", "Regulatory Affairs Specialist", "Formulation R&D Manager"],
        "career_progression": ["Trainee Pharmacist (0-1 yr)", "Clinical / QC Pharmacist (1-3 yrs)", "Senior Formulation Scientist (3-7 yrs)", "Regulatory Affairs Director (8+ yrs)"],
        "salary": {"range_inr": "₹3.8 LPA – ₹16 LPA", "range_usd": "$85,000 – $145,000", "experience_breakdown": {"entry": "₹3.5–5.5 LPA", "mid": "₹6–10 LPA", "senior": "₹12–20+ LPA"}, "disclaimer": "Pharmacists in US/UK earn substantial six-figure salaries; in India, industrial R&D and regulatory affairs offer the highest compensation."},
        "market_outlook": "High growth in India ('Pharmacy of the World') and globally due to generic drug manufacturing, biosimilars, and clinical research.",
        "related_careers": ["Biotechnologist", "General Physician", "Chemical Engineer"],
        "faqs": [{"question": "Can I do Pharmacy without NEET?", "answer": "Yes! B.Pharm and Pharm.D admissions in most Indian states do NOT require NEET; admissions are based on state CETs (e.g., MHT-CET, KCET, WBJEE) or 12th board marks."}]
    },
    {
        "id": "clinical-psychologist",
        "name": "Clinical Psychologist",
        "category": "Medical & Healthcare",
        "aliases": ["clinical psychologist", "psychologist", "counseling psychologist", "therapist", "mental health counselor", "psychotherapist"],
        "description": "Mental health professional trained to assess, diagnose, and treat behavioral, emotional, cognitive, and psychiatric disorders through psychotherapy and psychometric assessments.",
        "responsibilities": [
            "Administer clinical psychometric tests (WAIS, Rorschach, MMPI) to evaluate cognitive and psychological conditions",
            "Conduct structured psychotherapy sessions (Cognitive Behavioral Therapy - CBT, Dialectical Behavior Therapy - DBT)",
            "Diagnose conditions according to DSM-5 / ICD-11 criteria (depression, anxiety disorders, PTSD, bipolar, ADHD)",
            "Collaborate with psychiatrists in hospital psychiatric units to coordinate combined therapy and medication care",
            "Develop community suicide prevention, trauma rehabilitation, and corporate stress reduction programs"
        ],
        "skills": ["Cognitive Behavioral Therapy (CBT)", "Psychometric Testing", "Clinical Interviewing", "Crisis Intervention", "Trauma Counseling", "DSM-5 Diagnostics"],
        "technical_skills": {
            "beginner": ["General Psychology", "Developmental Psychology", "Research Methods & Statistics", "Active Listening"],
            "intermediate": ["Psychopathology", "Psychological Assessment Administration", "CBT & Mindfulness Techniques"],
            "advanced": ["Neuropsychological Assessment", "DBT & Schema Therapy", "Severe Psychiatric Rehabilitation", "Clinical Forensic Assessment"]
        },
        "soft_skills": ["Unconditional Positive Regard", "Deep Empathy", "Emotional Resilience", "Confidentiality & Ethics"],
        "tools": ["WAIS-IV Intelligence Scales", "MMPI-3 Personality Inventory", "BDI-II Depression Inventory", "DSM-5 Clinical Manual"],
        "education": "10+2 (any stream) -> B.A. / B.Sc. in Psychology (3 years) -> M.A. / M.Sc. in Clinical Psychology (2 years) -> M.Phil in Clinical Psychology (2 years from an RCI recognized institution) or Psy.D -> Rehabilitation Council of India (RCI) License. Note: Does NOT require NEET.",
        "certifications": ["RCI Registered Clinical Psychologist License", "Certified Cognitive Behavioral Therapist (Beck Institute)", "EMDR Certified Therapist"],
        "projects": {"beginner": [{"title": "Psychometric Validity of Adolescent Anxiety Screening", "description": "Administer GAD-7 screening on 100 high school students and analyze psychometric reliability and test-retest correlations."}]},
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "B.A. / B.Sc. in Psychology", "description": "Study cognitive psychology, physiological psychology, social psychology, and statistics.", "duration": "3 Years"},
            {"phase": "Phase 2", "level": "Intermediate", "title": "M.A. / M.Sc. Clinical Psychology", "description": "Master psychopathology, psychological testing, and complete hospital observational internships.", "duration": "2 Years"},
            {"phase": "Phase 3", "level": "Advanced", "title": "M.Phil Clinical Psychology (RCI Accredited)", "description": "Complete 2 years of rigorous clinical hospital residency treating psychiatric outpatients and inpatients to earn your RCI license.", "duration": "2 Years"},
            {"phase": "Phase 4", "level": "Advanced", "title": "Independent Clinical Practice", "description": "Establish private psychotherapy practice or serve as Consultant Clinical Psychologist in hospital psychiatric centers.", "duration": "Ongoing"}
        ],
        "job_titles": ["Counseling Psychologist", "Junior Clinical Psychologist", "Licensed Clinical Psychologist", "Consultant Neuropsychologist"],
        "career_progression": ["Trainee Psychologist", "Licensed Clinical Psychologist (0-3 yrs)", "Senior Psychologist (3-7 yrs)", "Clinical Director / Practice Owner (7+ yrs)"],
        "salary": {"range_inr": "₹4.5 LPA – ₹18 LPA", "range_usd": "$80,000 – $150,000", "experience_breakdown": {"entry": "₹4–6.5 LPA", "mid": "₹7–12 LPA", "senior": "₹14–22+ LPA"}, "disclaimer": "Psychologist earnings in private practice increase markedly based on hourly therapy rates (₹1,500–₹4,000/session) and reputation."},
        "market_outlook": "Explosive surge in demand due to rising global mental health awareness, workplace burnout support, and destigmatization of therapy.",
        "related_careers": ["General Physician", "Dermatologist", "Human Resources Manager", "School Counselor"],
        "faqs": [
            {"question": "What is the difference between a Psychiatrist and a Psychologist?", "answer": "A Psychiatrist is a medical doctor (MBBS + MD Psychiatry) who can prescribe medications and electroconvulsive therapy. A Clinical Psychologist holds a Master's + M.Phil/Psy.D in Clinical Psychology and treats mental disorders using psychotherapy, counseling, and psychometric assessments without prescribing drugs."},
            {"question": "Can I become a Clinical Psychologist without NEET?", "answer": "Yes! Clinical Psychology does NOT require NEET. You take BA/BSc in Psychology, MA/MSc in Psychology, and an RCI-recognized M.Phil/Psy.D to become a licensed clinical psychologist."}
        ]
    },
    {
        "id": "defense-officer",
        "name": "Defense Officer (Army, Navy & Air Force)",
        "category": "Aviation & Defense",
        "aliases": ["defense officer", "army officer", "navy officer", "air force officer", "nda officer", "cds officer", "military officer", "lieutenant", "flying officer", "sub-lieutenant"],
        "description": "Commissioned military officer in the Armed Forces entrusted with tactical troop leadership, national border defense, strategic weapon operations, and high-stakes combat command.",
        "responsibilities": [
            "Lead tactical combat platoons, naval warships, or military fighter combat aircraft during defense missions",
            "Plan and execute joint tri-service military exercises, border surveillance, and counter-insurgency operations",
            "Operate advanced military defense hardware (missile systems, radar electronic warfare, armored tanks, submarines)",
            "Maintain troop operational readiness, physical combat conditioning, and high military morale",
            "Coordinate humanitarian assistance and disaster relief (HADR) during national natural emergencies"
        ],
        "skills": ["Tactical Leadership", "Weapon Systems Operation", "Combat Strategy", "Physical Conditioning", "Crisis Management", "Radio Communications"],
        "technical_skills": {
            "beginner": ["Military Map Reading", "Small Arms Marksmanship", "Field Craft & Battle Drill", "Service Etiquette"],
            "intermediate": ["Combined Arms Tactics", "Military Law & Geneva Conventions", "Electronic Warfare Countermeasures"],
            "advanced": ["Operational Level War Gaming", "Strategic Air Defense Architecture", "Joint Tri-Service Amphibious Doctrine"]
        },
        "soft_skills": ["Service Before Self", "Unflinching Courage", "Split-Second Battle Decisiveness", "Subordinate Mentorship"],
        "tools": ["Military Combat Radars", "Radio Encryption Transceivers", "GPS Defense Navigators", "Battle Management Systems"],
        "education": "After 12th: Clear NDA (National Defence Academy) entrance exam + 5-day SSB (Services Selection Board) interview + Medicals. After Graduation (any stream): Clear CDS (Combined Defence Services) or AFCAT (Air Force) + SSB interview -> Training at IMA / INA / AFA / OTA.",
        "certifications": ["Commissioned Officer Scroll (President of India)", "Special Forces / Paratrooper Wings (Optional)", "Staff College PSC (Defense Services Staff College)"],
        "projects": {"beginner": [{"title": "Tactical Field Exercise: Mountain Platoon Defense", "description": "Command a 30-soldier simulated defense perimeter with fields of fire, mortar coordinates, and night patrol relays."}]},
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "NDA / CDS Exam & SSB Interview", "description": "Clear UPSC NDA (after 12th) or CDS (after college). Clear the intense 5-day psychological, ground task, and personal interview at Services Selection Board (SSB).", "duration": "1 Year"},
            {"phase": "Phase 2", "level": "Intermediate", "title": "Military Academy Training", "description": "Complete 3 years at NDA (Khadakwasla) + 1 year at IMA/INA/AFA, or 1-1.5 years direct at IMA Dehradun / OTA Chennai.", "duration": "1-4 Years"},
            {"phase": "Phase 3", "level": "Intermediate", "title": "Commissioning as Lieutenant / Sub-Lieutenant / Flying Officer", "description": "Assume command of an operational troop platoon, naval ship department, or fighter aircraft squadron.", "duration": "2-6 Years"},
            {"phase": "Phase 4", "level": "Advanced", "title": "Major / Colonel -> General Command", "description": "Command a Battalion / Warship / Air Base, clear Staff College, and advance to strategic defense leadership.", "duration": "10+ Years"}
        ],
        "job_titles": ["Lieutenant / Flying Officer", "Captain / Flight Lieutenant", "Major / Squadron Leader", "Colonel / Group Captain", "Brigadier / Air Commodore", "General / Air Chief Marshal"],
        "career_progression": ["Lieutenant (Entry)", "Captain (2 yrs)", "Major (6 yrs)", "Lt Colonel (13 yrs)", "Colonel / Brigadier / General (Selection grade)"],
        "salary": {"range_inr": "₹12 LPA – ₹32 LPA (+ Comprehensive Rations, High-Altitude Allowance, Free Housing, Lifetime Medical)", "range_usd": "$50,000 – $95,000", "experience_breakdown": {"entry": "₹56,100 basic + Military Service Pay + Allowances (~₹12 LPA gross)", "mid": "₹1,21,200 basic + Allowances (~₹18–24 LPA gross)", "senior": "₹2,05,400+ basic (~₹30 LPA gross)"}, "disclaimer": "Defense pay includes military service pay, free military hospital medical care for life, CSD canteen subsidies, and field allowances."},
        "market_outlook": "Elite career offering unparalleled honor, national service, leadership development, and job security.",
        "related_careers": ["Commercial Pilot", "Civil Services Officer (IAS/IPS)", "Aerospace Engineer"],
        "faqs": [{"question": "What is the age limit for NDA and CDS?", "answer": "For NDA (after 12th), the age limit is 16.5 to 19.5 years. For CDS (after graduation), the age limit is typically 19 to 24 years (up to 25 for OTA)."}]
    },
    {
        "id": "space-scientist",
        "name": "Space Scientist & Astrophysicist",
        "category": "Science, Research & Life Sciences",
        "aliases": ["space scientist", "astrophysicist", "astronomer", "isro scientist", "nasa scientist", "planetary scientist", "cosmologist"],
        "description": "Scientific researcher who studies celestial phenomena, planetary geology, stellar evolution, dark matter, and develops scientific payloads for space exploration missions.",
        "responsibilities": [
            "Analyze observational data from space telescopes (James Webb, Hubble, Astrosat) and radio telescope arrays",
            "Formulate mathematical models of stellar nucleosynthesis, black hole accretion discs, and gravitational waves",
            "Design scientific sensor payloads, spectrometers, and magnetometers for interplanetary probes and lunar orbiters",
            "Publish peer-reviewed research papers in astrophysics journals and present findings at global space conferences",
            "Collaborate with ISRO, NASA, ESA, and international astronomical observatories on mission architecture"
        ],
        "skills": ["Astrophysics", "Computational Physics", "Data Reduction", "Spectroscopy", "Orbital Mechanics", "Python/NumPy", "Scientific Modeling"],
        "technical_skills": {
            "beginner": ["Classical Mechanics", "Electromagnetism", "Calculus & Linear Algebra", "Python Programming"],
            "intermediate": ["Quantum Mechanics", "Stellar Structure & Evolution", "Astronomical Image Processing (AstroPy)", "Thermodynamics"],
            "advanced": ["General Relativity & Cosmology", "Radio Astronomy Interferometry", "Hydrodynamic Astrophysical Simulations", "Spacecraft Instrument Calibration"]
        },
        "soft_skills": ["Intellectual Rigor", "Patience for Long-Term Research", "Scientific Curiosity", "Global Team Collaboration"],
        "tools": ["AstroPy", "SAOImage DS9", "TOPCAT", "IRAF", "Python / SciPy", "JupyterLab", "Hubble & JWST Public Archives"],
        "education": "10+2 PCM -> B.Sc / B.Tech in Physics, Mathematics, or Aerospace Engineering -> M.Sc / M.Tech in Physics / Astronomy / Space Science -> Ph.D. in Astrophysics or Planetary Sciences -> Postdoctoral Fellowships.",
        "certifications": ["Ph.D. in Astrophysics / Astronomy / Planetary Science", "Astronomical Society of India / International Astronomical Union (IAU) Member"],
        "projects": {"beginner": [{"title": "Exoplanet Transit Light Curve Modeling", "description": "Analyze NASA Kepler / TESS photometric transit data to determine exoplanet radius and orbital period using AstroPy."}]},
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "B.Sc Physics / B.Tech Engineering", "description": "Establish deep mathematical and physical foundations at institutes like IISc, IISERs, IIST, or top universities.", "duration": "3-4 Years"},
            {"phase": "Phase 2", "level": "Intermediate", "title": "M.Sc / M.Tech in Astronomy / Physics", "description": "Master observational astrophysics, celestial mechanics, and complete a master's astronomical research thesis.", "duration": "2 Years"},
            {"phase": "Phase 3", "level": "Advanced", "title": "Ph.D. in Space Science / Astrophysics", "description": "Conduct 4-5 years of groundbreaking doctoral research using space telescope or radio telescope data.", "duration": "4-5 Years"},
            {"phase": "Phase 4", "level": "Advanced", "title": "Scientist / Professor at ISRO, NASA, or Research Institutes", "description": "Join research bodies (ISRO, PRL, IIA, TIFR, IUCAA, NASA) as a Staff Scientist or University Faculty.", "duration": "Ongoing"}
        ],
        "job_titles": ["Research Scholar", "Postdoctoral Fellow", "Scientist / Engineer 'SC'", "Staff Astrophysicist", "Mission Scientist", "Principal Investigator"],
        "career_progression": ["Doctoral Researcher", "Postdoc Researcher (2-4 yrs)", "Scientist Grade SC/SD (3-8 yrs)", "Senior Scientist / Professor (8+ yrs)"],
        "salary": {"range_inr": "₹8 LPA – ₹26 LPA", "range_usd": "$80,000 – $165,000", "experience_breakdown": {"entry": "₹8–12 LPA ($75k–$95k)", "mid": "₹13–18 LPA ($100k–$130k)", "senior": "₹20–28+ LPA ($135k–$175k+)"}, "disclaimer": "Academic and government space agency pay scales include generous research grants, housing quarters, and international conference travel subsidies."},
        "market_outlook": "High prestige; growing rapidly due to lunar exploration (Artemis, Chandrayaan), commercial space sciences, and mega ground observatories (SKA, TMT).",
        "related_careers": ["Aerospace Engineer", "Data Scientist", "Commercial Pilot", "AI Engineer"],
        "faqs": [{"question": "How to join ISRO as a Space Scientist?", "answer": "You can join ISRO via: 1) IIST (Indian Institute of Space Science and Technology) campus placements through JEE Advanced, 2) ICRB (ISRO Centralised Recruitment Board) exam after B.Tech in Mechanical/Electrical/ECE/CS, or 3) Direct research scientist recruitment after M.Sc/M.Tech/Ph.D. in Space Physics."}]
    },
    {
        "id": "film-director",
        "name": "Film Director & Creative Producer",
        "category": "Creative, Media & Arts",
        "aliases": ["film director", "director", "filmmaker", "creative director", "cinematic director", "movie director", "video producer"],
        "description": "Creative visionary who visualizes, directs, and controls the artistic and dramatic aspects of films, OTT series, music videos, and commercial advertisements.",
        "responsibilities": [
            "Translate written screenplays into visual shot lists, storyboards, and stylistic mood boards",
            "Direct actors during rehearsals and on-set takes to elicit nuanced emotional performances",
            "Collaborate with the Director of Photography (DoP) on camera framing, lenses, lighting, and camera movement",
            "Oversee post-production editing, sound design, color grading (DI), and musical score composition",
            "Pitch cinematic concepts to film production studios, OTT platforms (Netflix, Prime), and brand executives"
        ],
        "skills": ["Cinematic Storytelling", "Visual Composition", "Actor Direction", "Screenwriting", "Editing Rhythm", "Lighting Aesthetics", "Sound Design"],
        "technical_skills": {
            "beginner": ["Screenplay Formatting", "3-Point Lighting Basics", "Camera Focal Lengths", "Premiere Pro / DaVinci Resolve"],
            "intermediate": ["Blocking & Staging", "Continuity & Match Cutting", "Color Grading (LUTs & Curves)", "Multi-Camera Setups"],
            "advanced": ["Visual Effects (VFX) Supervision", "High-Concept World Building", "Dolby Atmos Spatial Sound Direction", "Virtual Production (Unreal Engine LED Volumes)"]
        },
        "soft_skills": ["Uncompromising Creative Vision", "Empathetic Leadership", "Crisis Adaptability on Set", "Persuasive Pitching"],
        "tools": ["DaVinci Resolve Studio", "Adobe Premiere Pro", "Final Draft", "Shot Designer", "RED / ARRI Cinema Cameras", "Unreal Engine"],
        "education": "Degree or Diploma in Film Direction / Cinematography from renowned film institutes (FTII Pune, SRFTI Kolkata, NYU Tisch, USC Cinema) or hands-on path through assistant directorship and indie short films.",
        "certifications": ["Diploma in Film Direction / Screenplay Writing (FTII / Whistling Woods / SRFTI)", "DaVinci Resolve Certified Editor"],
        "projects": {"beginner": [{"title": "5-Minute Narrative Short Film", "description": "Direct, shoot, and edit a dialogue-driven 5-minute dramatic short film with controlled lighting and sound design."}]},
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Film Theory & Short Projects", "description": "Study world cinema, screenwriting structure, and direct multiple low-budget student short films.", "duration": "2-3 Years"},
            {"phase": "Phase 2", "level": "Intermediate", "title": "Assistant Director (AD) on Commercial Sets", "description": "Work as 2nd AD and 1st AD on feature films, OTT web series, and advertising TV commercials.", "duration": "3-5 Years"},
            {"phase": "Phase 3", "level": "Advanced", "title": "Debut Feature / Series Directorship", "description": "Pitch script, secure producer backing, and direct an independent feature film or OTT limited series.", "duration": "Ongoing"}
        ],
        "job_titles": ["Assistant Director (AD)", "First AD", "Commercial Director", "Film Director", "Showrunner / Creative Producer"],
        "career_progression": ["Trainee / 2nd AD (0-3 yrs)", "1st Assistant Director (3-6 yrs)", "Independent Director (Commercials/Shorts)", "Feature Film / OTT Director (7+ yrs)"],
        "salary": {"range_inr": "₹6 LPA – ₹1 Cr+ per project", "range_usd": "$65,000 – $500,000+", "experience_breakdown": {"entry": "₹5–9 LPA ($50k–$75k)", "mid": "₹12–35 LPA ($85k–$160k)", "senior": "₹50 LPA – ₹2 Cr+ per project"}, "disclaimer": "Director remuneration is project-based; top commercial and feature film directors earn high fees plus profit participation."},
        "market_outlook": "Exploding demand driven by global streaming platforms (Netflix, Amazon Prime, Disney+, Apple TV+) constantly commissioning original series and regional content.",
        "related_careers": ["UI/UX Designer", "Content Creator", "Animator & 3D Artist"],
        "faqs": [{"question": "Do I need a film degree to be a director?", "answer": "No. While prestigious institutes like FTII offer networking and equipment mastery, many celebrated directors (like Christopher Nolan, Quentin Tarantino, and Anurag Kashyap) learned filmmaking purely by making shorts, watching films, and working as assistants on sets."}]
    },
    {
        "id": "university-professor",
        "name": "University Professor & Academic Researcher",
        "category": "Education & Academia",
        "aliases": ["university professor", "professor", "college lecturer", "assistant professor", "associate professor", "academic researcher", "faculty"],
        "description": "Scholarly educator and researcher who instructs undergraduate and graduate university students, mentors doctoral candidates, and conducts pioneering academic research.",
        "responsibilities": [
            "Deliver university lectures, seminars, and laboratory practical sessions",
            "Formulate and update university academic curricula aligned with industry and research frontiers",
            "Supervise master's theses and Ph.D. dissertations in specialized research fields",
            "Author and publish research papers in high-impact Scopus/SCI peer-reviewed journals",
            "Write research grant proposals to secure funding from government bodies (DST, UGC, NSF, Horizon Europe)"
        ],
        "skills": ["Higher Education Pedagogy", "Academic Research", "Curriculum Design", "Grant Proposal Writing", "Peer Review", "Public Speaking"],
        "technical_skills": {
            "beginner": ["Literature Review Methodology", "Curriculum Drafting", "LMS (Moodle/Canvas)", "Academic Presentation"],
            "intermediate": ["Statistical Data Analysis (SPSS/R/Python)", "Scopus Journal Publication", "Student Evaluation & Rubrics"],
            "advanced": ["Competitive Research Grant Acquisition", "Ph.D. Dissertation Mentorship", "International Conference Chairing"]
        },
        "soft_skills": ["Intellectual Generosity", "Patience", "Scholarly Integrity", "Mentorship Passion"],
        "tools": ["LaTeX", "Zotero / Mendeley Reference Managers", "Canvas LMS", "Turnitin Plagiarism Checker", "R / Python for Research"],
        "education": "Bachelor's degree -> Master's degree in discipline with 55%+ marks -> Qualify UGC NET / CSIR NET -> Ph.D. in relevant subject area (mandatory for university professorship).",
        "certifications": ["UGC NET / JRF Qualification Certificate", "Ph.D. Degree from recognized university"],
        "projects": {"beginner": [{"title": "Bibliometric Review of Research Trends", "description": "Conduct a systematic mapping of 500 peer-reviewed articles on renewable energy adoption over the last decade."}]},
        "roadmap": [
            {"phase": "Phase 1", "level": "Beginner", "title": "Master's Degree & UGC NET", "description": "Complete Master's degree with high distinction and clear UGC NET / JRF.", "duration": "2 Years"},
            {"phase": "Phase 2", "level": "Intermediate", "title": "Ph.D. Research & Teaching Assistantship", "description": "Complete 3-5 years of doctoral research, publish in Scopus journals, and teach undergraduate courses.", "duration": "4-5 Years"},
            {"phase": "Phase 3", "level": "Advanced", "title": "Assistant Professor", "description": "Join a university as Assistant Professor, launch independent lab/research projects, and advise students.", "duration": "4-6 Years"},
            {"phase": "Phase 4", "level": "Advanced", "title": "Associate Professor -> Full Professor", "description": "Attain tenure and full professorship based on accumulated research citations, funded grants, and academic leadership.", "duration": "Ongoing"}
        ],
        "job_titles": ["Lecturer / Teaching Fellow", "Assistant Professor", "Associate Professor", "Full Professor", "Department Head / Dean"],
        "career_progression": ["Ph.D. Scholar", "Assistant Professor (0-6 yrs)", "Associate Professor (6-12 yrs)", "Full Professor / Dean (12+ yrs)"],
        "salary": {"range_inr": "₹8 LPA – ₹28 LPA", "range_usd": "$80,000 – $175,000", "experience_breakdown": {"entry": "₹8–12 LPA ($75k–$95k)", "mid": "₹14–20 LPA ($100k–$135k)", "senior": "₹22–32+ LPA ($140k–$190k+)"}, "disclaimer": "Central university salaries in India adhere to 7th Central Pay Commission with substantial retirement pension, medical, and housing allowances."},
        "market_outlook": "Steady demand across top universities and technical institutes globally, especially in STEM, economics, data science, and business management.",
        "related_careers": ["Space Scientist", "Data Scientist", "Biotechnologist"],
        "faqs": [{"question": "Is Ph.D. compulsory to become an Assistant Professor?", "answer": "In India, the UGC requires a Ph.D. for direct appointment as Assistant Professor in universities, while colleges require a Master's degree with UGC NET clearance (with Ph.D. strongly preferred for career advancement)."}]
    }
]

def main():
    if not DATA_FILE.exists():
        print(f"Error: {DATA_FILE} not found.")
        return

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        existing = json.load(f)

    existing_ids = {c["id"] for c in existing}
    added = 0
    for new_c in ADDITIONAL_CAREERS:
        if new_c["id"] not in existing_ids:
            existing.append(new_c)
            existing_ids.add(new_c["id"])
            added += 1
            print(f"Added: {new_c['name']} ({new_c['category']})")
        else:
            print(f"Skipping already existing ID: {new_c['id']}")

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(existing, f, indent=2, ensure_ascii=False)

    print(f"\nSuccessfully added {added} new universal careers! Total now: {len(existing)}")

if __name__ == "__main__":
    main()

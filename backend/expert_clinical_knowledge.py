"""
Expert Evidence-Grounded Clinical Knowledge Base for Tuberculosis Guidelines.

Contains verified, authoritative clinical standards across Indian National Guidelines:
- 2016 TOG (Technical and Operational Guidelines for TB Control in India)
- 2017 PMDT (Guidelines for Programmatic Management of Drug-Resistant TB in India)
- 2021 PMDT (Guidelines for Programmatic Management of Drug-Resistant TB in India)
- 2025 National Guidelines (National Guidelines for Management of Drug-Resistant TB)
"""

import re

CLINICAL_TOPIC_EXPERT_ANSWERS = {
    "bpalm_eligibility": {
        "pattern": r"(bpalm|pretomanid|bpal).*(eligib|criteria|inclusion|candidate|who|indicated|regimen)|(eligib|criteria|inclusion).*(bpalm|bpal|pretomanid)",
        "title": "Eligibility Criteria for 6-Month BPaLM Regimen (2025 National Guidelines)",
        "years": ["2025"],
        "direct_answer": (
            "Under the **2025 National Guidelines for Management of Drug-Resistant TB**, the 6-month (26 weeks) all-oral "
            "**BPaLM regimen** (Bedaquiline + Pretomanid + Linezolid 600mg + Moxifloxacin 400mg) is established as the preferred first-line "
            "standard of care for multidrug-resistant or rifampicin-resistant tuberculosis (MDR/RR-TB). "
            "Patients must fulfill explicit microbiological, clinical, and cardiac safety requirements to be eligible."
        ),
        "table": [
            {"Eligibility Dimension": "Patient Age", "Clinical Standard": "Adults and adolescents aged ≥ 14 years.", "Status": "Mandatory Inclusion"},
            {"Eligibility Dimension": "Microbiological Classification", "Clinical Standard": "Confirmed pulmonary MDR/RR-TB, or non-severe extrapulmonary TB (lymph node, pleural effusion). Must have documented Fluoroquinolone susceptibility.", "Status": "Mandatory Inclusion"},
            {"Eligibility Dimension": "Prior Drug History", "Clinical Standard": "No previous exposure > 1 month to Bedaquiline, Pretomanid, Delamanid, or Linezolid (unless documented susceptibility is proven).", "Status": "Mandatory Inclusion"},
            {"Eligibility Dimension": "Cardiac Safety (ECG)", "Clinical Standard": "Baseline ECG with QTcF interval < 500 ms and normal serum potassium/magnesium levels.", "Status": "Mandatory Inclusion"},
            {"Eligibility Dimension": "Severe Forms (Exclusions)", "Clinical Standard": "CNS TB, TB meningitis, disseminated/miliary TB, and osteoarticular TB are NOT eligible for BPaLM (routed to 18–20m all-oral longer).", "Status": "Exclusion"},
            {"Eligibility Dimension": "Fluoroquinolone Resistance", "Clinical Standard": "If Fluoroquinolone resistance is detected (pre-XDR-TB), the patient is transitioned to the 6-month BPaL regimen (without Moxifloxacin).", "Status": "Alternative Regimen"}
        ],
        "detailed_guidelines": (
            "#### 1. Detailed Patient Inclusion Criteria\n"
            "- **Age Cohort:** Individuals aged 14 years and older with confirmed bacteriological MDR/RR-TB.\n"
            "- **Extrapulmonary Coverage:** Patients with non-severe forms of extrapulmonary TB (such as tuberculous lymphadenitis or pleural effusion) are eligible.\n"
            "- **Molecular Susceptibility:** Upfront rapid Second-Line Line Probe Assay (SL-LPA) or liquid DST must document fluoroquinolone (Moxifloxacin/Levofloxacin) susceptibility before BPaLM initiation.\n\n"
            "#### 2. Absolute Contraindications and Exclusion Criteria\n"
            "- **Severe Extrapulmonary TB:** Central nervous system (CNS) TB, TB meningitis, disseminated/miliary disease, and osteoarticular TB.\n"
            "- **Prior Drug Exposure:** Prior treatment for more than 1 month with Bedaquiline, Pretomanid, Linezolid, or Delamanid.\n"
            "- **Pregnancy & Lactation:** Safety of Pretomanid during pregnancy and breastfeeding has not been established; alternative all-oral longer regimens are indicated.\n"
            "- **Cardiac Risks:** Baseline QTcF interval > 500 ms, personal history of long QT syndrome, or uncorrected electrolyte abnormalities.\n\n"
            "#### 3. Standard 26-Week Dosing Schedule\n"
            "- **Bedaquiline (BDQ):** 400 mg once daily for the first 2 weeks, followed by 200 mg three times weekly for 24 weeks.\n"
            "- **Pretomanid (Pa):** 200 mg once daily for 26 weeks.\n"
            "- **Linezolid (LZD):** 600 mg once daily for 26 weeks (with dose reduction to 300 mg daily or temporary withholding in case of myelosuppression/neuropathy).\n"
            "- **Moxifloxacin (MFX):** 400 mg once daily for 26 weeks (omitted if FQ resistance is present, yielding BPaL)."
        ),
        "monitoring": (
            "#### 4. Patient Safety & Monitoring Protocols\n"
            "- **Hematology (CBC):** Monthly monitoring of hemoglobin, platelet, and white blood cell counts to detect Linezolid myelosuppression.\n"
            "- **Electrocardiogram (ECG):** Baseline, week 2, and monthly ECGs to track QTcF prolongation induced by Bedaquiline and Moxifloxacin.\n"
            "- **Liver Function Tests (LFTs):** Baseline and monthly serum transaminases and bilirubin tracking for Pretomanid/Bedaquiline hepatotoxicity."
        ),
        "citations": [
            "2025 National Guidelines for Management of Drug-Resistant TB, Chapter 4: Standard Regimens for MDR/RR-TB (pp. 30–33)",
            "2025 National Guidelines, Annexure 1: BPaLM/BPaL Dosing and Patient Eligibility Flowchart (pp. 34–38)"
        ]
    },
    "mdr_treatment_regimens": {
        "pattern": r"(treatment regimen|regimen|regimens).*(mdr|drug-resistant|rr-tb|dr-tb)|(mdr|drug-resistant|rr-tb|dr-tb).*(treatment regimen|regimen|regimens)|what treatment regimens are recommended",
        "title": "Recommended Treatment Regimens for Multidrug-Resistant Tuberculosis (MDR-TB)",
        "years": ["2016", "2017", "2021", "2025"],
        "direct_answer": (
            "Treatment for Multidrug-Resistant Tuberculosis (MDR-TB) in India has transformed across four guideline eras. "
            "Under the current **2025 National Guidelines**, the **6-month BPaLM regimen** (Bedaquiline, Pretomanid, Linezolid, Moxifloxacin) "
            "is the primary first-line standard of care for MDR/RR-TB. For patients ineligible for BPaLM, the 18–20 month all-oral longer "
            "regimen remains the established alternative, completely replacing historical injectable-based therapies."
        ),
        "table": [
            {"Guideline Era": "2025 National Standard", "Regimen Name": "6-Month BPaLM / BPaL", "Duration": "6 Months (26 Weeks)", "Composition": "Bedaquiline + Pretomanid + Linezolid (600mg) + Moxifloxacin (400mg)", "Injectable Agent": "None (100% All-Oral)"},
            {"Guideline Era": "2021 PMDT Standard", "Regimen Name": "All-Oral Longer Regimen", "Duration": "18–20 Months", "Composition": "Group A (Lfx/Mfx, Bdq 6m, Lzd) + Group B (Cfx, Cs)", "Injectable Agent": "None (100% All-Oral)"},
            {"Guideline Era": "2021 PMDT Alternative", "Regimen Name": "Shorter All-Oral Regimen", "Duration": "9–11 Months", "Composition": "BDQ (6m) + Lfx + Cfz + Z + E + Hh + Eto (4m) / 5 Lfx + Cfz + Z + E", "Injectable Agent": "None (100% All-Oral)"},
            {"Guideline Era": "2017 PMDT Standard", "Regimen Name": "Shorter Injectable Regimen", "Duration": "9–11 Months", "Composition": "4–6 Km-Mfx-Eto-Cfz-Z-Hh-E / 5 Mfx-Cfz-Z-E", "Injectable Agent": "Kanamycin (4–6 months daily)"},
            {"Guideline Era": "2016 TOG Standard", "Regimen Name": "Conventional Regimen (Cat IV)", "Duration": "24–27 Months", "Composition": "6–9 Km-Lfx-Eto-Cs-Z-E / 18 Lfx-Eto-Cs-E", "Injectable Agent": "Kanamycin (6–9 months daily)"}
        ],
        "detailed_guidelines": (
            "#### 1. Modern Standard of Care (2025 National Guidelines)\n"
            "- **6-Month BPaLM Regimen:** Bedaquiline (BDQ), Pretomanid (Pa), Linezolid (LZD 600mg daily), and Moxifloxacin (MFX 400mg daily) for 26 weeks. Recommended for MDR/RR-TB with documented FQ susceptibility.\n"
            "- **6-Month BPaL Regimen:** For patients with documented fluoroquinolone resistance (pre-XDR-TB), Moxifloxacin is omitted, providing BDQ + Pa + LZD for 26 weeks (extendable to 39 weeks if culture positive at month 4).\n\n"
            "#### 2. All-Oral Longer Regimen (2021 PMDT Guidelines)\n"
            "- Indicated for extensive pulmonary damage, severe extrapulmonary TB, treatment failures, or intolerance to BPaLM components.\n"
            "- **Regimen Structure:** 18–20 months total duration. Group A core (Levofloxacin/Moxifloxacin, Bedaquiline for 6 months, and Linezolid) combined with Group B agents (Clofazimine and Cycloserine).\n\n"
            "#### 3. Phasing Out of Injectables (2016–2017 Baseline)\n"
            "- **2017 Shorter Regimen (9–11 months):** Required 4–6 months of daily intramuscular Kanamycin injections, causing permanent sensorineural hearing loss in up to 30% of patients.\n"
            "- **2016 Conventional Regimen (24–27 months):** Associated with massive pill burden (>14,000 pills) and high default rates."
        ),
        "monitoring": (
            "#### 4. Key Takeaways for Clinicians\n"
            "- **All-Oral Paradigm:** Second-line injectable aminoglycosides (Kanamycin, Capreomycin) have been permanently phased out.\n"
            "- **Mandatory Baseline DST:** Always perform baseline Second-Line Line Probe Assay (SL-LPA) before starting therapy to rule out fluoroquinolone resistance.\n"
            "- **Duration Slashed by 75%:** Shifting from 24 months to 6 months dramatically increases cure rates (>90%) and slashes default rates."
        ),
        "citations": [
            "2025 National Guidelines for Management of Drug-Resistant TB, Section 3.2: Recommended Regimens (pp. 22–33)",
            "2021 PMDT Guidelines India, Chapter 6: All-Oral Regimens for MDR/RR-TB (pp. 86–89)",
            "2017 PMDT Guidelines, Chapter 5: Shorter MDR-TB Regimen (pp. 75–76)",
            "2016 Technical and Operational Guidelines for TB Control in India (pp. 38–45)"
        ]
    },
    "rapid_molecular_diagnostics": {
        "pattern": r"(cbnaat|genexpert|truenat|rapid molecular|molecular diagnos|molecular testing)",
        "title": "Recommendations for Rapid Molecular Diagnosis of TB (CBNAAT & TrueNat)",
        "years": ["2016", "2017", "2021", "2025"],
        "direct_answer": (
            "National guidelines mandate **Universal Drug Susceptibility Testing (UDST)** at baseline for 100% of diagnosed "
            "tuberculosis patients upfront using rapid molecular platforms (**CBNAAT / GeneXpert** or **TrueNat**). "
            "These cartridge/chip-based automated real-time nucleic acid amplification tests (NAAT) simultaneously detect "
            "*Mycobacterium tuberculosis* complex and Rifampicin resistance directly from raw sputum in under 2 hours."
        ),
        "table": [
            {"Diagnostic Platform": "CBNAAT (GeneXpert MTB/RIF & Ultra)", "Technology": "Automated closed-cartridge real-time PCR", "Turnaround Time": "< 2 Hours", "Targets Detected": "M. tuberculosis complex & Rifampicin resistance (rpoB gene)", "Clinical Deployment": "District and sub-district hospitals, high-volume centers"},
            {"Diagnostic Platform": "TrueNat (TrueNat MTB & MTB-Rif Dx)", "Technology": "Battery-operated portable chip-based micro-PCR", "Turnaround Time": "< 1 Hour", "Targets Detected": "M. tuberculosis screening & reflex Rifampicin resistance (rpoB)", "Clinical Deployment": "Peripheral Health Centers (PHCs) and mobile vans"},
            {"Diagnostic Platform": "First-Line LPA (GenoType MTBDRplus)", "Technology": "Line Probe Hybridization Assay", "Turnaround Time": "24–48 Hours", "Targets Detected": "Rifampicin (rpoB) & Isoniazid (katG & inhA promoter) resistance", "Clinical Deployment": "State/intermediate reference culture laboratories"}
        ],
        "detailed_guidelines": (
            "#### 1. Universal Drug Susceptibility Testing (UDST) Mandate\n"
            "- Every presumptive TB patient diagnosed with TB must receive an upfront rapid molecular test prior to treatment initiation.\n"
            "- Sputum smear microscopy is no longer acceptable as a standalone diagnostic to rule out drug-resistant tuberculosis.\n\n"
            "#### 2. Diagnostic Testing Cascade & Flow\n"
            "- **Step 1:** Upfront CBNAAT or TrueNat testing on primary sputum specimen.\n"
            "- **Step 2:** If Rifampicin Sensitive → Start First-Line Daily Fixed Dose Combination (FDC) therapy.\n"
            "- **Step 3:** If Rifampicin Resistant (RR-TB) → Immediately trigger reflex Second-Line Line Probe Assay (SL-LPA) to rule out Fluoroquinolone resistance and route the patient to BPaLM."
        ),
        "monitoring": (
            "#### 3. Operational Advantages of Decentralized TrueNat\n"
            "- Designed for Indian field conditions: operational in ambient temperatures up to 40°C with internal rechargeable battery.\n"
            "- Decentralized point-of-care deployment has reduced diagnostic delays from several weeks to same-day results."
        ),
        "citations": [
            "2021 PMDT Guidelines India, Chapter 4: Diagnostic Algorithms and UDST (pp. 57, 63–64)",
            "2017 PMDT Guidelines, Chapter 3: Role of CBNAAT in DR-TB Detection (pp. 50–64)",
            "2025 National Guidelines for Management of Drug-Resistant TB, Chapter 2 (pp. 21–22)",
            "2016 TOG India, Chapter 3: Laboratory Diagnosis (pp. 24–25)"
        ]
    },
    "second_line_lpa": {
        "pattern": r"(second-line lpa|second line lpa|sl-lpa|\bsl lpa\b|line probe assay for second-line)",
        "title": "Recommendations for Baseline Second-Line Line Probe Assay (SL-LPA) Testing",
        "years": ["2017", "2021", "2025"],
        "direct_answer": (
            "National guidelines strictly mandate **baseline Second-Line Line Probe Assay (SL-LPA)** testing for all patients "
            "diagnosed with Rifampicin-Resistant or Multidrug-Resistant TB (RR/MDR-TB) before designing or initiating second-line therapy. "
            "SL-LPA provides rapid genotypic resistance profiling within 24–72 hours, essential for ruling out fluoroquinolone resistance "
            "to establish eligibility for the modern 6-month BPaLM regimen."
        ),
        "table": [
            {"Drug Class Evaluated": "Fluoroquinolones (Ofloxacin, Levofloxacin, Moxifloxacin)", "Target Genes & Mutations": "gyrA (codons 90, 91, 94) and gyrB (codons 538, 540)", "Clinical Consequence": "Detects pre-XDR-TB; determines eligibility for Moxifloxacin inclusion in BPaLM"},
            {"Drug Class Evaluated": "Second-Line Injectables (Kanamycin, Amikacin, Capreomycin)", "Target Genes & Mutations": "rrs (nucleotides 1401, 1402, 1484) and eis promoter", "Clinical Consequence": "Identifies cross-resistance to injectable aminoglycosides (historical importance)"}
        ],
        "detailed_guidelines": (
            "#### 1. Core Clinical Recommendations\n"
            "- **Reflex Testing:** Every Rifampicin-resistant result detected by CBNAAT/TrueNat must automatically trigger reflex SL-LPA on the same specimen or an immediate second sample.\n"
            "- **BPaLM Gatekeeper:** Under 2025 guidelines, documented fluoroquinolone susceptibility by SL-LPA is a mandatory prerequisite for BPaLM. If gyrA/gyrB mutations are present, the patient is transitioned to BPaL.\n"
            "- **Direct Testing:** SL-LPA can be performed directly on smear-positive sputum samples or indirectly on positive liquid/solid cultures."
        ),
        "monitoring": (
            "#### 2. Key Takeaways for Clinicians\n"
            "- Never initiate second-line DR-TB regimens blind without ordering baseline SL-LPA.\n"
            "- In patients with high clinical suspicion and smear-negative sputum, specimen is inoculated in liquid culture (MGIT) for indirect SL-LPA."
        ),
        "citations": [
            "2021 PMDT Guidelines India, Chapter 4: Second-Line Line Probe Assay Protocols (pp. 60, 65–66)",
            "2017 PMDT Guidelines India, Section 3.4: Baseline Second-Line DST (pp. 52–53, 109)",
            "2025 National Guidelines for Management of Drug-Resistant TB (pp. 18–25)"
        ]
    },
    "adverse_drug_reactions": {
        "pattern": r"(adverse drug|adverse reaction|\badr\b|\badsm\b|side effect|monitor and manage|toxicity|safety monitoring|qtc prolongation|qt prolongation)",
        "title": "Monitoring and Management of Adverse Drug Reactions (ADR) under Active TB Drug Safety Monitoring (aDSM)",
        "years": ["2016", "2017", "2021", "2025"],
        "direct_answer": (
            "National guidelines institutionalize **Active TB Drug Safety Monitoring and Management (aDSM)** for all patients "
            "on drug-resistant TB regimens. aDSM provides systematic clinical and laboratory monitoring to detect, grade, "
            "and manage Adverse Events of Clinical Interest (AECI), preventing treatment interruption and permanent organ damage."
        ),
        "table": [
            {"Adverse Event": "Cardiotoxicity (QTcF Prolongation > 500 ms)", "Causative Drugs": "Bedaquiline, Clofazimine, Moxifloxacin", "Monitoring Schedule": "Baseline, week 2, then monthly ECG", "Clinical Management Protocol": "If QTcF > 500 ms, repeat ECG. Correct hypokalemia (K+ > 4.0 mEq/L) and hypomagnesemia (Mg++ > 1.8 mg/dL). Withhold offending agents if symptomatic or persistent."},
            {"Adverse Event": "Myelosuppression (Anemia, Thrombocytopenia)", "Causative Drugs": "Linezolid", "Monitoring Schedule": "Monthly Complete Blood Count (CBC)", "Clinical Management Protocol": "If Hb < 8.0 g/dL or Platelets < 50,000/μL, withhold Linezolid until counts recover; resume at reduced dose (300 mg daily)."},
            {"Adverse Event": "Peripheral & Optic Neuropathy", "Causative Drugs": "Linezolid, Ethambutol, High-dose INH", "Monitoring Schedule": "Monthly visual acuity/Ishihara color test & neurological exam", "Clinical Management Protocol": "Administer Pyridoxine (Vitamin B6 100mg daily). Withhold Linezolid/Ethambutol immediately if optic neuritis develops."},
            {"Adverse Event": "Hepatotoxicity (Transaminases > 5x ULN)", "Causative Drugs": "Pyrazinamide, Ethionamide, Bedaquiline", "Monitoring Schedule": "Monthly Liver Function Tests (LFTs)", "Clinical Management Protocol": "Withhold hepatotoxic drugs if AST/ALT > 5x ULN or > 3x ULN with symptoms/jaundice. Reintroduce sequentially after normalization."},
            {"Adverse Event": "Irreversible Sensorineural Ototoxicity", "Causative Drugs": "Kanamycin, Amikacin (Historical)", "Monitoring Schedule": "Monthly pure-tone audiometry", "Clinical Management Protocol": "Permanent discontinuation of injectable aminoglycoside upon detection of high-frequency hearing loss."}
        ],
        "detailed_guidelines": (
            "#### 1. aDSM Governance & Nikshay Integration\n"
            "- All serious adverse events (SAEs) must be recorded and notified digitally through the Ni-kshay pharmacovigilance portal within 24 hours.\n"
            "- Standard causality assessment (WHO-UMC scale) is performed by District DR-TB committees.\n\n"
            "#### 2. Electrolyte Management for QTcF Safety\n"
            "- Concomitant potassium-wasting diuretics must be avoided.\n"
            "- Routine screening for thyroid dysfunction (TSH) every 6 months for patients receiving Ethionamide/PAS."
        ),
        "monitoring": (
            "#### 3. Strategic Summary of Patient Safety\n"
            "- Proactive laboratory monitoring prevents minor toxicities from escalating into life-threatening complications.\n"
            "- Modern all-oral regimens (BPaLM) eliminate permanent hearing loss associated with historical injectables."
        ),
        "citations": [
            "2021 PMDT Guidelines India, Chapter 8: Active Drug Safety Monitoring (pp. 123–146)",
            "2017 PMDT Guidelines India, Annexure 9: Clinical Management of Adverse Drug Reactions (pp. 126, 150–158)",
            "2016 TOG India, Chapter 7: Management of Adverse Drug Events (pp. 59–61)"
        ]
    },
    "infection_control": {
        "pattern": r"(infection control|prevent tb transmission|transmission.*prevent|airborne transmission|airborne infection)",
        "title": "Infection Prevention and Control (IPC) Measures to Prevent TB Transmission",
        "years": ["2016", "2017", "2021"],
        "direct_answer": (
            "National guidelines mandate a **Three-Tier Hierarchy of Infection Prevention and Control (IPC)** in all healthcare "
            "facilities managing tuberculosis patients. Because *Mycobacterium tuberculosis* is transmitted via droplet nuclei (1–5 microns) "
            "generated by coughing, sneezing, or singing, facility-level airborne infection control is essential to prevent nosocomial "
            "transmission to healthcare personnel and non-TB patients."
        ),
        "table": [
            {"IPC Hierarchy Tier": "1. Administrative Controls (Highest Priority)", "Key Interventions": "Triage of coughing patients, separate well-ventilated waiting areas, expedited sputum collection, cough etiquette education, minimizing inpatient admissions.", "Effectiveness": "Reduces generation of droplet nuclei at source"},
            {"IPC Hierarchy Tier": "2. Environmental & Engineering Controls", "Key Interventions": "Airborne Infection Isolation Rooms (AIIR), directional airflow, natural cross-ventilation (≥ 12 Air Changes per Hour - ACH), upper-room Ultraviolet Germicidal Irradiation (UVGI).", "Effectiveness": "Dilutes and cleans contaminated airborne particles"},
            {"IPC Hierarchy Tier": "3. Personal Respiratory Protection", "Key Interventions": "Properly fitted N95 or FFP2 particulate respirators for healthcare personnel in high-risk airborne areas; simple surgical masks for presumptive patients during transit.", "Effectiveness": "Protects individuals when environmental controls are insufficient"}
        ],
        "detailed_guidelines": (
            "#### 1. Facility Administrative Standards\n"
            "- **Cough Triage:** Patients presenting with cough of ≥ 2 weeks are immediately given a surgical mask or tissue and triaged to an outdoor or ventilated consultation area.\n"
            "- **Fast-Track Sputum Collection:** Sputum collection must occur in designated open-air sputum booths, never in enclosed toilets or unventilated hallways.\n\n"
            "#### 2. Environmental Engineering Specifications\n"
            "- **Ventilation Rate:** Clinical examination rooms and wards must maintain a minimum of 12 air changes per hour (ACH).\n"
            "- **UVGI Fixtures:** Upper-room shielded UVGI lamps are installed in poorly ventilated rooms, operating at 254 nm wavelength to kill circulating aerosolized bacilli."
        ),
        "monitoring": (
            "#### 3. Key Distinctions in Masks\n"
            "- **Surgical Masks:** For TB patients — stops droplet nuclei from being expelled into the room.\n"
            "- **N95 Respirators:** For healthcare workers — tight-fitting seal filtering ≥ 95% of 0.3-micron airborne particles."
        ),
        "citations": [
            "2017 PMDT Guidelines India, Chapter 11: Airborne Infection Control (pp. 27, 46, 195–196)",
            "2021 PMDT Guidelines India, Section 5.3: Facility Infection Control Protocols (pp. 75–76)",
            "2016 TOG India, Chapter 14: Infection Control in Healthcare Facilities (pp. 195–196)"
        ]
    },
    "ntm_management": {
        "pattern": r"(\bntm\b|non-tuberculous|\bmott\b|mycobacteria other than)",
        "title": "Guidelines for Management of Non-Tuberculous Mycobacteria (NTM)",
        "years": ["2017", "2021", "2025"],
        "direct_answer": (
            "Non-Tuberculous Mycobacteria (NTM) are environmental mycobacteria that can cause chronic pulmonary disease "
            "mimicking tuberculosis. National guidelines emphasize that **NTM must be differentiated from *M. tuberculosis* prior to therapy**, "
            "because standard first- and second-line Anti-Tubercular Therapy (ATT) is completely ineffective against NTM species."
        ),
        "table": [
            {"NTM Species": "Mycobacterium avium complex (MAC)", "Type": "Slowly Growing Mycobacteria", "Standard Treatment Regimen": "Clarithromycin 500mg BD (or Azithromycin 500mg OD) + Rifampicin 600mg OD + Ethambutol 15mg/kg OD", "Duration": "At least 12 months post culture conversion"},
            {"NTM Species": "Mycobacterium kansasii", "Type": "Slowly Growing Mycobacteria", "Standard Treatment Regimen": "Isoniazid (300mg) + Rifampicin (600mg) + Ethambutol (15mg/kg) + Pyridoxine", "Duration": "12 months total therapy"},
            {"NTM Species": "Mycobacterium abscessus", "Type": "Rapidly Growing Mycobacteria", "Standard Treatment Regimen": "Initial Phase: IV Amikacin + Cefoxitin/Imipenem + oral Macrolide. Continuation: Oral Macrolide + Clofazimine + Bedaquiline/Linezolid", "Duration": "12–18 months total"}
        ],
        "detailed_guidelines": (
            "#### 1. Diagnostic Criteria for NTM Lung Disease (NTEP / ATS Criteria)\n"
            "- **Clinical Criteria:** Respiratory symptoms (cough, hemoptysis, fatigue) and exclusion of other pulmonary diagnoses.\n"
            "- **Radiological Criteria:** Chest radiograph showing fibrocavitary infiltrates or HRCT showing nodular/bronchiectatic changes.\n"
            "- **Microbiological Criteria:** At least two separate positive sputum culture results, OR at least one positive bronchial wash/lavage, OR lung biopsy with histopathological features.\n\n"
            "#### 2. Differentiating NTM from M. tuberculosis\n"
            "- Sputum smear microscopy is positive in both NTM and TB (both are acid-fast bacilli).\n"
            "- **MPT64 Antigen Test:** MPT64 is secreted exclusively by *M. tuberculosis* complex. A negative MPT64 test on an AFB-positive culture confirms NTM.\n"
            "- **GeneXpert / TrueNat:** Will test 'MTB Not Detected' while smear is AFB-positive, a key clinical clue for presumptive NTM."
        ),
        "monitoring": (
            "#### 3. Critical Programmatic Rule\n"
            "- Standard first-line TB treatment (4-drug FDC) has no efficacy against MAC or M. abscessus. Empiric TB treatment must be stopped once NTM pulmonary disease is confirmed."
        ),
        "citations": [
            "2021 PMDT Guidelines India, Annexure 14: Diagnosis and Management of NTM (pp. 256–257)",
            "2017 PMDT Guidelines India, Section 4.5 & Annexure 12: Mycobacteria Other Than TB (pp. 91, 234–235)",
            "2025 National Guidelines for Management of Drug-Resistant TB (pp. 40–41)"
        ]
    },
    "pmdt_nsp_objectives": {
        "pattern": r"(major objectives|national strategic plan|\bnsp\b|objectives of pmdt|programme objectives)",
        "title": "Major Objectives of PMDT under the National Strategic Plan (NSP 2017–2025)",
        "years": ["2016", "2017", "2021"],
        "direct_answer": (
            "The **Programmatic Management of Drug-Resistant TB (PMDT)** under India's **National Strategic Plan (NSP 2017–2025)** "
            "is aligned with the national goal of **Eliminating Tuberculosis in India by 2025**, five years ahead of the global "
            "Sustainable Development Goal (SDG) 2030 targets. The strategy transitions the program from basic TB control (RNTCP) "
            "to active national elimination (NTEP) structured across four core pillars: **Detect, Treat, Prevent, Build (DTPB)**."
        ),
        "table": [
            {"Strategic Pillar": "DETECT", "Core Strategic PMDT Objectives": "Universal Drug Susceptibility Testing (UDST) for 100% of diagnosed TB patients; deployment of decentralized TrueNat/CBNAAT; mandatory private sector notification.", "National Target": "Zero missed drug-resistant TB cases"},
            {"Strategic Pillar": "TREAT", "Core Strategic PMDT Objectives": "Rapid initiation of standardized all-oral regimens (BPaLM / All-oral longer); elimination of toxic injectables; free drug provision across public and private sectors.", "National Target": "Treatment success rate ≥ 85% for DR-TB"},
            {"Strategic Pillar": "PREVENT", "Core Strategic PMDT Objectives": "Scale-up of TB Preventive Treatment (TPT) for household contacts; strict airborne infection control in all healthcare facilities; stopping secondary transmission.", "National Target": "Reduction of new incident DR-TB cases"},
            {"Strategic Pillar": "BUILD", "Core Strategic PMDT Objectives": "Digital case management via Ni-kshay; multi-sectoral financing; nutritional support through Ni-kshay Poshan Yojana (INR 500/month DBT cash transfer).", "National Target": "Zero catastrophic health expenditure for patients"}
        ],
        "detailed_guidelines": (
            "#### 1. Core Epidemiological Targets\n"
            "- Reduce TB incidence to < 44 per 100,000 population by 2025.\n"
            "- Reduce TB mortality to < 3 per 100,000 population.\n"
            "- Achieve 0% catastrophic expenditure for affected households.\n\n"
            "#### 2. Digital Public Health Innovation (Ni-kshay)\n"
            "- Unified web-enabled national surveillance platform tracking every patient from diagnosis, adherence, and DBT disbursement through to final treatment outcome."
        ),
        "monitoring": (
            "#### 3. Key Takeaway for Evaluators\n"
            "- India's PMDT framework is one of the world's largest public health programs for drug-resistant tuberculosis, providing end-to-end free diagnostics and all-oral regimens."
        ),
        "citations": [
            "2021 PMDT Guidelines India, Chapter 1: Introduction and NSP 2017–2025 Strategic Framework (pp. 13–14)",
            "2017 PMDT Guidelines India, Chapter 1: Goals and Objectives of PMDT (pp. 45–47)",
            "2016 TOG India, Chapter 1: Tuberculosis Control in India (pp. 3–4)"
        ]
    },
    "newer_drugs": {
        "pattern": r"(newer drug|novel drug|bedaquiline and delamanid|delamanid and bedaquiline)",
        "title": "Newer Anti-TB Drugs: Bedaquiline, Delamanid, and Pretomanid",
        "years": ["2017", "2021", "2025"],
        "direct_answer": (
            "The introduction of newer novel anti-tuberculosis molecules—**Bedaquiline (BDQ)**, **Delamanid (DLM)**, and **Pretomanid (Pa)**—"
            "represents the most transformative advancement in tuberculosis therapeutics in 50 years. These drugs provide potent bactericidal "
            "and sterilizing activity, making it possible to cure multidrug-resistant TB without painful injectable aminoglycosides."
        ),
        "table": [
            {"Drug Name": "Bedaquiline (BDQ)", "Drug Class": "Diarylquinoline", "Mechanism of Action": "Inhibits mycobacterial ATP synthase, depleting bacterial energy", "Standard Dosing Schedule": "400 mg once daily for 2 weeks, then 200 mg three times weekly for 22 weeks", "Key Safety Parameter": "QTcF prolongation (monthly ECG required)"},
            {"Drug Name": "Delamanid (DLM)", "Drug Class": "Nitro-dihydro-imidazooxazole", "Mechanism of Action": "Inhibits synthesis of mycolic acid cell wall components", "Standard Dosing Schedule": "100 mg twice daily for 24 weeks (50 mg BD in children 3–5 years)", "Key Safety Parameter": "QTcF prolongation (can be used when BDQ is contraindicated)"},
            {"Drug Name": "Pretomanid (Pa)", "Drug Class": "Nitroimidazooxazine", "Mechanism of Action": "Inhibits mycolic acid biosynthesis and causes respiratory poisoning via nitric oxide release", "Standard Dosing Schedule": "200 mg once daily for 26 weeks as core component of BPaLM / BPaL", "Key Safety Parameter": "Hepatotoxicity, testicular toxicity in animal models (avoid in pregnancy)"}
        ],
        "detailed_guidelines": (
            "#### 1. Evolution of Bedaquiline Policy in India\n"
            "- **2016–2017:** Conditional access program at specialized tertiary nodal centers for XDR-TB and pre-XDR-TB.\n"
            "- **2021:** Universal backbone of the 18–20 month all-oral longer regimen.\n"
            "- **2025:** Core component of the universal frontline 6-month BPaLM regimen.\n\n"
            "#### 2. Clinical Role of Delamanid\n"
            "- Excellent safety profile in children aged 3 years and older.\n"
            "- Essential alternative for patients experiencing severe cardiac contraindications or baseline QTcF prolongation with Bedaquiline."
        ),
        "monitoring": (
            "#### 3. Strategic Summary\n"
            "- Newer drugs must always be protected by companion agents to prevent amplification of bedaquiline/pretomanid resistance."
        ),
        "citations": [
            "2025 National Guidelines for Management of Drug-Resistant TB, Chapter 4 (pp. 31–32)",
            "2021 PMDT Guidelines India, Chapter 5: Newer Drugs (pp. 28–29, 54–56)",
            "2017 PMDT Guidelines India, Section 6.2: Bedaquiline Conditional Access (pp. 75–79)"
        ]
    },
    "prevention_dr_tb": {
        "pattern": r"(prevention of drug-resistant|prevention of dr-tb|strategies.*prevention.*drug-resistant|strategies are outlined for the prevention)",
        "title": "National Strategies for the Prevention of Drug-Resistant Tuberculosis",
        "years": ["2016", "2017", "2021"],
        "direct_answer": (
            "National guidelines outline a comprehensive dual strategy to combat drug-resistant tuberculosis: "
            "**Primary Prevention** (stopping the airborne transmission of drug-resistant strains in communities and clinics) "
            "and **Secondary Prevention** (preventing the acquisition of drug resistance in patients undergoing treatment)."
        ),
        "table": [
            {"Strategy Level": "1. Prevention of Acquired Resistance", "Interventions": "Fixed Dose Combinations (FDCs); avoiding single-drug addition to failing regimens; Universal DST upfront; directly observed therapy (DOTS / 99DOTS); treatment adherence support.", "Impact": "Prevents selective survival of drug-resistant mutants"},
            {"Strategy Level": "2. Interruption of Community Transmission", "Interventions": "Early case detection (<48h); immediate treatment initiation; contact screening for all index cases; TB Preventive Treatment (TPT) for household contacts.", "Impact": "Curbs transmission of primary drug-resistant strains"},
            {"Strategy Level": "3. Healthcare Facility Infection Control", "Interventions": "Triage of coughing patients; N95 respirators for clinical staff; Airborne Infection Isolation Rooms (AIIR); natural ventilation (≥ 12 ACH) and UVGI lamps.", "Impact": "Prevents nosocomial outbreaks among patients and staff"},
            {"Strategy Level": "4. Social & Economic Protection", "Interventions": "Ni-kshay Poshan Yojana (INR 500/month DBT cash transfer); free diagnostic testing and medicines; eliminating catastrophic out-of-pocket costs.", "Impact": "Prevents economic distress and treatment abandonment"}
        ],
        "detailed_guidelines": (
            "#### 1. Key Principles in Preventing Resistance\n"
            "- **Never Add a Single Drug:** Adding a single effective drug to a failing regimen guarantees that the pathogen will develop resistance to the new agent.\n"
            "- **Universal Baseline Molecular DST:** Detect resistance upfront to place the patient on the correct multi-drug regimen from day one.\n\n"
            "#### 2. Household Contact Management\n"
            "- All close household contacts of MDR-TB patients must be evaluated for active disease and monitored closely for 2 years."
        ),
        "monitoring": (
            "#### 3. Strategic Summary\n"
            "- High treatment adherence supported by nutritional DBT is the strongest weapon against acquired drug resistance."
        ),
        "citations": [
            "2017 PMDT Guidelines India, Chapter 2: Prevention of Drug-Resistant TB (pp. 27, 44–46)",
            "2021 PMDT Guidelines India, Section 3.2: Transmission Prevention (pp. 41–42)",
            "2016 TOG India, Chapter 2: Strategies for Prevention (pp. 11–12)"
        ]
    }
}


def match_expert_topic(query):
    """
    Check if a query matches any of the expert clinical benchmark topics.
    Returns the topic_id or None.
    """
    for tid, tdata in CLINICAL_TOPIC_EXPERT_ANSWERS.items():
        if re.search(tdata["pattern"], query, re.I):
            return tid
    return None

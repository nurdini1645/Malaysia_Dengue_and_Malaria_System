# Expert System of Dengue and Malaria Disease

This repository contains our group project for **ISP543 (Knowledge Based Systems)** under the Faculty of Computer Sciences and Mathematics, presenting a bilingual (**English & Bahasa Melayu**) rule-based web application for early screening and triage of **Dengue** and **Malaria** disease in Malaysia.

## Course & Submission Details
- **Course:** ISP543 – Knowledge Based Systems
- **Project Title:** Expert System of Dengue and Malaria Disease
- **Faculty:** Faculty of Computer Sciences and Mathematics
- **Class:** CS2594C
- **Group:** Group 2
- **Prepared For:** Madam Farzana Binti Zubaidi
- **Submission:** 2026

## Group Members

| No. | Name | Student ID |
| :-: | :--- | :---: |
| 1 | Muhammad Syafiq Haikal Bin Syahrizal | 2026125517 |
| 2 | Muhammad Amir Hakim Bin Rajab | 2026127515 |
| 3 | Siti Najah Nurdini Binti Mohd Amran | 2026116423 |
| 4 | Nur Hannah Binti Muhammad Yuri | 2026121387 |
| 5 | Nurul Insyirah Binti Mohd Nor Afindi | 2026128969 |
| 6 | Siti Nur Aisyah Binti Mat Zin | 2026117021 |

## Project Overview
This project implements a **rule-based Knowledge-Based System** built with **Streamlit** to assist users in identifying potential dengue and malaria symptoms early and determining the appropriate level of care. Rather than relying on machine learning models, the system uses **108 transparent IF–THEN / IF–ELSE clinical and heuristic rules (`H1`–`H108`)** aligned with **Ministry of Health Malaysia (KKM)** triage guidance.

Key components of the system include:
- **Dual Disease Assessment:** Evaluates **Dengue** and **Malaria** simultaneously and displays side-by-side color-coded triage results (`RED`, `ORANGE`, `YELLOW`, `GREEN`).
- **Comprehensive Rule Engine (`H1`–`H108`):** Covers age vulnerability, past dengue history, household exposure, stagnant water, urban/rural environment, 30-day forest/interior travel risk (including *P. knowlesi*), fever phases and cyclic fever patterns, classic dengue and malaria symptom triads, warning signs, and optional blood test results.
- **Optional Laboratory Interpretation:** Supports Full Blood Count (FBC: **Platelets**, **WBC**, **HCT**) and Malaria **BFMP / RDT** results.
- **Rule Traceability:** Displays the exact count and list of every rule (`H` rules out of 108) that fired for each assessment.
- **Bilingual & Location-Aware Interface:** Supports **English / Bahasa Melayu**, **Light / Dark Mode**, cascading **State → City → District** selection across Malaysia, nearby hospital/clinic recommendations, Google Maps links, and emergency contacts (`999` & KKM CPRC Hotline).

## Rule Base Summary (`H1`–`H108`)
- **`H1`–`H6`:** Age & vulnerability risk rules (infant `<1 yr`, child, adult, senior `>60 yrs`).
- **`H7`–`H24`:** Past dengue history, household exposure, stagnant water, area type, and 30-day forest/interior malaria travel rules.
- **`H25`–`H38`:** Fever severity, temperature tiers, fever phases (Early / Critical Days 4–7 / Recovery), cyclic fever, and fever + chills/sweating patterns.
- **`H39`–`H50`:** Headache severity, retro-orbital pain, muscle pain, joint pain, and pain triad rules.
- **`H51`–`H65`:** Classic dengue symptom combinations.
- **`H66`–`H80`:** Malaria-specific symptom combinations (`Fever + Chills + Sweating`, severe malaria signs, and travel-based triggers).
- **`H81`–`H92`:** Skin rash, bleeding, persistent vomiting, and abdominal pain warning sign rules.
- **`H93`–`H102b`:** Blood test / lab rules for Platelets, WBC, Haematocrit (HCT), and Malaria BFMP/RDT.
- **`H103`–`H108`:** Final Dengue and Malaria triage classification rules.

## Repository Structure

```text
Malaysia_Dengue_and_Malaria_System/
├── app.py                  # Main Streamlit web app & 108-rule expert system engine
├── requirements.txt        # Python dependencies (streamlit, pandas)
├── dengue_rash_pic.png     # Reference image for dengue skin rash
└── README.md               # Project report & documentation
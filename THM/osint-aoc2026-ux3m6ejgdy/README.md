# TryHackMe — Open House (`osint-aoc2026-ux3m6ejgdy`) OSINT Write-Up

## Overview
- **Room**: Open House ([`osint-aoc2026-ux3m6ejgdy`](https://tryhackme.com/r/room/osint-aoc2026-ux3m6ejgdy))
- **Event**: TryHackMe Advent of Cyber 2026
- **Difficulty**: Easy
- **Category**: OSINT / Reconnaissance / Metadata Analysis
- **Scenario**: Residents across Wareville received highly personalized phishing emails naming their workplaces, boats, and roles without any breach having occurred. Investigating *The Wareville Gazette* public website reveals how exposed staff directories, unlinked `robots.txt` paths, embedded PDF metadata, and reused usernames gave attackers everything needed for targeted social engineering.

---

## Summary of Answers

| Task | Question | Answer |
|---|---|---|
| **Task 2 (Q1)** | What is the name of the file that tells search engines which pages to skip? | `robots.txt` |
| **Task 2 (Q2)** | Which username is stored in the report's metadata? | `jfrostwood` |
| **Task 2 (Q3)** | Which member of Gazette staff does that username belong to? | `Jamie Frostwood` |
| **Task 3** | Conclusion / Follow-up | *No answer needed* |

---

## Step-by-Step OSINT Walkthrough

### Phase 1: Public Website & Staff Directory Enumeration
Visiting `http://<MACHINE_IP>/` opens **The Wareville Gazette** ("Serving Wareville and the harbour villages since 1904"), with navigation links to `/staff.html`, `/harbour.html`, `/council.html`, and `/notices.html`.

Inspecting `http://<MACHINE_IP>/staff.html` (**Our Team**) reveals every newsroom employee's full name, role, and email address:

| Name | Role | Email |
|---|---|---|
| Marguerite Holloway | Editor | `marguerite.holloway@gazette.thm` |
| Jamie Frostwood | Features Editor | `jamie.frostwood@gazette.thm` |
| Priya Danniston | Harbour Correspondent | `priya.danniston@gazette.thm` |
| Ade Marchetti | Business Desk | `ade.marchetti@gazette.thm` |
| Tomas Bell | Photography | `tomas.bell@gazette.thm` |
| Nell Okonkwo | Subscriptions | `nell.okonkwo@gazette.thm` |

This immediately exposes the corporate email convention (`firstname.lastname@gazette.thm`), allowing an attacker to address anyone at the paper reliably.

---

### Phase 2: Unlinked Directory Discovery (`robots.txt`)
Querying `http://<MACHINE_IP>/robots.txt`:
```bash
curl -sS http://<MACHINE_IP>/robots.txt
```
**Output**:
```text
User-agent: *
Allow: /
Disallow: /archive/
```
While `robots.txt` asks search engine crawlers not to index `/archive/`, it is publicly readable and enforces zero access control. Browsing to `http://<MACHINE_IP>/archive/` loads an unlinked internal reference page (**Contributor Archive**, containing `<meta name="robots" content="noindex">`) that lists contributor handles alongside a filed document link:
- `/archive/WarevilleGazetteAnnualReport2025.pdf`

---

### Phase 3: PDF Metadata Extraction (`exiftool`)
Download the annual report and inspect its embedded metadata using `exiftool`:
```bash
curl -sSO http://<MACHINE_IP>/archive/WarevilleGazetteAnnualReport2025.pdf
exiftool WarevilleGazetteAnnualReport2025.pdf
```
**Output**:
```text
File Name                       : WarevilleGazetteAnnualReport2025.pdf
File Size                       : 2.4 kB
File Type                       : PDF
PDF Version                     : 1.3
Author                          : jfrostwood
Create Date                     : 2025:11:14 09:42:17+00:00
Creator                         : Microsoft Word
Modify Date                     : 2025:11:14 09:42:17+00:00
Producer                        : Microsoft Word
Subject                         : Circulation and readership review
Title                           : The Wareville Gazette - Annual Report 2025
```
The `Author` metadata field leaks an internal workstation/byline username: **`jfrostwood`**.

---

### Phase 4: Username Pivot & Attribution
Cross-referencing the handle **`jfrostwood`** back against `/archive/` and `/staff.html` links the username directly to a real staff profile:
- **Full Name**: **Jamie Frostwood**
- **Role**: Features Editor (joined the Gazette in 2019, took over the features desk in 2023)
- **Email**: `jamie.frostwood@gazette.thm`
- **Personal Bio Details** (from `/archive/`): Covers the town council, the harbour redevelopment, and the winter markets; described as a *"keen sea swimmer, reluctant cyclist."*

Combining the leaked username, corporate email address, job responsibilities, and personal hobbies gives an attacker high-trust pretexting material for spear-phishing.

---

## Defensive Takeaways
1. **`robots.txt` and `noindex` Are Not Security Controls**: Never rely on obscurity or crawler directives to protect internal reference pages or archives; enforce proper authentication or remove internal pages from public servers.
2. **Sanitize Document Metadata Before Publishing**: Strip author usernames, internal paths, and software build details from PDFs, Office files, and images before hosting them publicly (e.g., `exiftool -all= WarevilleGazetteAnnualReport2025.pdf`).
3. **Minimize Public Footprint**: Limit unnecessary personal bios and avoid publishing raw email formats or internal account handles on public pages.

# CTF Write-Ups & Challenge Artifacts

Repository of Capture The Flag (CTF) challenge artifacts, solver scripts, and technical write-ups solved using the **Hermes Agent + Kali Linux** autonomous CTF harness.

> 🌐 **Live Interactive Rooms Explorer (GitHub Pages)**: Visit **[https://mynameiskoi.github.io/CTF/](https://mynameiskoi.github.io/CTF/)** or open [`index.html`](./index.html) locally for real-time search, difficulty filters, and TryHackMe room icons!

## Featured Challenges & Campaigns

| Platform | Challenge | Category | Write-Up |
| :--- | :--- | :--- | :--- |
| **TryHackMe (THM)** | [Mr. Phisher](./THM/mrphisher/) | Malware Analysis / VBA Macro (`[MS-OVBA]`) | [`THM/mrphisher/README.md`](./THM/mrphisher/README.md) |
| **TryHackMe (THM)** | [Handbook for the Recently Compromised](./THM/handbookfortherecentlycompromised/) | DFIR / Windows Event Logs (`.evtx`) & MITRE ATT&CK | [`THM/handbookfortherecentlycompromised/README.md`](./THM/handbookfortherecentlycompromised/README.md) |
| **TryHackMe (THM)** | [The Waiting Room](./THM/thewaitingroom/) | DFIR / Phishing / OneNote (`.one`), Sysmon & PCAP RC4 | [`THM/thewaitingroom/README.md`](./THM/thewaitingroom/README.md) |
| **TryHackMe (THM)** | [Classic Passwd](./THM/classicpasswd/) | Reverse Engineering / ELF `x86_64` & Stack Buffer Overflow | [`THM/classicpasswd/README.md`](./THM/classicpasswd/README.md) |
| **TryHackMe (THM)** | [Mayhem Room](./THM/mayhemroom/) | DFIR / Network Forensics (`.pcapng`) & Havoc C2 AES-256-CTR | [`THM/mayhemroom/README.md`](./THM/mayhemroom/README.md) |
| **TryHackMe (THM)** | [0x41haz](./THM/0x41haz/) | Reverse Engineering / ELF Header Repair & `x86_64` Crackme | [`THM/0x41haz/README.md`](./THM/0x41haz/README.md) |
| **TryHackMe (THM)** | [Compiled](./THM/compiled/) | Reverse Engineering / ELF `x86_64` & `scanf` Format String Parsing | [`THM/compiled/README.md`](./THM/compiled/README.md) |
| **TryHackMe (THM)** | [Warzone 1](./THM/warzoneone/) | SOC / Network Traffic Analysis & MirrorBlast TA505 C2 | [`THM/warzoneone/README.md`](./THM/warzoneone/README.md) |
| **TryHackMe (THM)** | [Directory](./THM/directorydfirroom/) | DFIR / Incident Response & Windows Kerberoasting / Hash Cracking | [`THM/directorydfirroom/README.md`](./THM/directorydfirroom/README.md) |
| **TryHackMe (THM)** | [Scripting](./THM/scripting/) | Scripting / Python Socket Automations & AES-GCM UDP | [`THM/scripting/README.md`](./THM/scripting/README.md) |
| **TryHackMe (THM)** | [Chrome](./THM/chrome/) | Forensics / SMB2 Carving & Chrome DPAPI / SQLite Decryption | [`THM/chrome/README.md`](./THM/chrome/README.md) |
| **TryHackMe (THM)** | [Extracted](./THM/extractedroom/) | Forensics / KeePass Memory Dump CVE-2023-32784 & KDBX Cracking | [`THM/extractedroom/README.md`](./THM/extractedroom/README.md) |
| **TryHackMe (THM)** | [Block](./THM/blockroom/) | DFIR / LSASS Minidump & Encrypted SMB3 Session Key Derivation | [`THM/blockroom/README.md`](./THM/blockroom/README.md) |
| **TryHackMe (THM)** | [After Hours](./THM/hh-afterhours-b090d1f0/) | DFIR / WMI CIM Repository Persistence, Raw DEFLATE & .NET Reversing | [`THM/hh-afterhours-b090d1f0/README.md`](./THM/hh-afterhours-b090d1f0/README.md) |
| **Google Cloud Security** | [Operation Cymbal: Cold Room (Overview)](./Operation%20Cymbal/) | Threat Intelligence & Google SecOps (Chronicle SIEM) | [`Operation Cymbal/README.md`](./Operation%20Cymbal/README.md) |
| **Google Cloud Security** | [Operation Cymbal — Deceptive Click](./Operation%20Cymbal/Deceptive%20Click/) | SocGholish / FAKEUPDATES, Kerberoasting & Exfiltration | [`Operation Cymbal/Deceptive Click/README.md`](./Operation%20Cymbal/Deceptive%20Click/README.md) |
| **Google Cloud Security** | [Operation Cymbal — OAuth Heist](./Operation%20Cymbal/OAuth%20Heist/) | ShinyHunters / UNC6240, Okta MFA Bypass & DB Dump | [`Operation Cymbal/OAuth Heist/README.md`](./Operation%20Cymbal/OAuth%20Heist/README.md) |
| **Google Cloud Security** | [Operation Cymbal — Rogue Synthesis](./Operation%20Cymbal/Rogue%20Synthesis/) | PROMPTFLUX AI Threat, Gemini API, Token Theft & Persistence | [`Operation Cymbal/Rogue Synthesis/README.md`](./Operation%20Cymbal/Rogue%20Synthesis/README.md) |
| **LakeCTF** | [LakeCTF Write-Ups (Overview)](./LakeCTF/) | Reverse Engineering | [`LakeCTF/README.md`](./LakeCTF/README.md) |
| **LakeCTF** | [polygl0tVM](./LakeCTF/polygl0tVM/) | Reverse Engineering / Polyglot Java + JNI + CPython 3.13 Bytecode VM | [`LakeCTF/polygl0tVM/README.md`](./LakeCTF/polygl0tVM/README.md) |
| **LakeCTF** | [ebukodus](./LakeCTF/ebukodus/) | Reverse Engineering / MT19937-Encrypted Microcoded VM & 9x9x9 Sudoku Cube | [`LakeCTF/ebukodus/README.md`](./LakeCTF/ebukodus/README.md) |
| **LakeCTF** | [The lost banana](./LakeCTF/the-lost-banana/) | Reverse Engineering / Self-Modifying Befunge-93 (`25x80`) | [`LakeCTF/the-lost-banana/README.md`](./LakeCTF/the-lost-banana/README.md) |

## TryHackMe Rooms Directory (Interactive Difficulty Filter)

- **Filter Criteria**: Strictly `kind: rooms` (1,413 total rooms)
- **Completed (`khoiduong2913`)**: 467 / 1413 (33.1%)
- **Local Write-Ups**: 54 rooms
- **Live Web App**: [https://mynameiskoi.github.io/CTF/](https://mynameiskoi.github.io/CTF/)

Click below to expand rooms by difficulty:

<details>
<summary><b>🟢 Easy Rooms (639 rooms)</b> — Click to expand / collapse</summary>

| Code | Type | Title | Difficulty | Did I Complete the Room? | Do I Have the Writeup? |
| :--- | :--- | :--- | :--- | :---: | :---: |
| [`loganalysis-aoc2026-84rlodr7fx`](https://tryhackme.com/r/room/loganalysis-aoc2026-84rlodr7fx) | walkthrough | Footprints in the Snow — SSH Log Analysis | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/loganalysis-aoc2026-84rlodr7fx/README.md) |
| [`malwareawareness-aoc2026-593d0b1e31`](https://tryhackme.com/r/room/malwareawareness-aoc2026-593d0b1e31) | challenge | Malware Awareness - Advent of Cyber 2026 - Day 14 | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/malwareawareness-aoc2026-593d0b1e31/README.md) |
| [`sqli-aoc2026-doaxahxvpp`](https://tryhackme.com/r/room/sqli-aoc2026-doaxahxvpp) | walkthrough | Let Myself In — SQL Injection | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/sqli-aoc2026-doaxahxvpp/README.md) |
| [`idor-aoc2026-n8fbmwsa5v`](https://tryhackme.com/r/room/idor-aoc2026-n8fbmwsa5v) | walkthrough | Next Door Neighbour — IDOR | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/idor-aoc2026-n8fbmwsa5v/README.md) |
| [`directorybruteforcing-aoc2026-x8fj2k4rqp`](https://tryhackme.com/r/room/directorybruteforcing-aoc2026-x8fj2k4rqp) | walkthrough | Behind Every Door — Directory Brute-forcing with Gobuster | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/directorybruteforcing-aoc2026-x8fj2k4rqp/README.md) |
| [`promptinjection-aoc2026-t66h53dwa0`](https://tryhackme.com/r/room/promptinjection-aoc2026-t66h53dwa0) | walkthrough | Say the Magic Words | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/promptinjection-aoc2026-t66h53dwa0/README.md) |
| [`sq1-the-unwinnable-game-se4d`](https://tryhackme.com/r/room/sq1-the-unwinnable-game-se4d) | challenge | SQ1: The Unwinnable Game | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/sq1-the-unwinnable-game-se4d/README.md) |
| [`osint-aoc2026-ux3m6ejgdy`](https://tryhackme.com/r/room/osint-aoc2026-ux3m6ejgdy) | walkthrough | Open House | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/osint-aoc2026-ux3m6ejgdy/README.md) |
| [`caidobasics`](https://tryhackme.com/r/room/caidobasics) | walkthrough | Caido: The Basics | easy | No | No |
| [`laraveltokenguardcve2026114509`](https://tryhackme.com/r/room/laraveltokenguardcve2026114509) | walkthrough | Laravel TokenGuard: CVE-2026-114509 | easy | No | No |
| [`privilegeescalationviaagentchain`](https://tryhackme.com/r/room/privilegeescalationviaagentchain) | challenge | Privilege Escalation via Agent Chain | easy | No | No |
| [`agentory`](https://tryhackme.com/r/room/agentory) | challenge | Agentory | easy | No | No |
| [`agenticfundamentals`](https://tryhackme.com/r/room/agenticfundamentals) | walkthrough | Agentic Fundamentals | easy | No | No |
| [`agenticthreatmodelling`](https://tryhackme.com/r/room/agenticthreatmodelling) | walkthrough | Agentic Threat Modelling | easy | No | No |
| [`handbookfortherecentlycompromised`](https://tryhackme.com/r/room/handbookfortherecentlycompromised) | challenge | Handbook for the Recently Compromised | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/handbookfortherecentlycompromised/README.md) |
| [`cvephp2shell`](https://tryhackme.com/r/room/cvephp2shell) | walkthrough | PHP2Shell | easy | No | No |
| [`threathuntingsimulatorhealthhazard`](https://tryhackme.com/r/room/threathuntingsimulatorhealthhazard) | walkthrough | Threat Hunting Simulator: Health Hazard | easy | No | No |
| [`socsimulatorintroductiontophishing`](https://tryhackme.com/r/room/socsimulatorintroductiontophishing) | walkthrough | SOC Simulator: Introduction to Phishing | easy | No | No |
| [`redqueenprotocol`](https://tryhackme.com/r/room/redqueenprotocol) | walkthrough | Red Queen Protocol | easy | No | No |
| [`wififundamentalsandrecon`](https://tryhackme.com/r/room/wififundamentalsandrecon) | walkthrough | Wi-Fi Fundamentals and Reconnaissance | easy | No | No |
| [`thecrownjewel`](https://tryhackme.com/r/room/thecrownjewel) | challenge | The Crown Jewel | easy | No | No |
| [`portaldrop`](https://tryhackme.com/r/room/portaldrop) | challenge | Portal Drop | easy | No | No |
| [`justavpnlogin`](https://tryhackme.com/r/room/justavpnlogin) | challenge | Just a VPN Login | easy | No | No |
| [`phishingbooks`](https://tryhackme.com/r/room/phishingbooks) | challenge | Phishing Books | easy | No | No |
| [`chameleonescape`](https://tryhackme.com/r/room/chameleonescape) | walkthrough | Chameleon Escape | easy | No | No |
| [`agenthardening`](https://tryhackme.com/r/room/agenthardening) | walkthrough | Agent Hardening | easy | No | No |
| [`introtowindowsir`](https://tryhackme.com/r/room/introtowindowsir) | walkthrough | Introduction to Windows IR | easy | No | No |
| [`agentevaluation`](https://tryhackme.com/r/room/agentevaluation) | walkthrough | Agent Evaluation | easy | No | No |
| [`agentfoundations`](https://tryhackme.com/r/room/agentfoundations) | walkthrough | Agent Foundations | easy | No | No |
| [`agentdesign`](https://tryhackme.com/r/room/agentdesign) | walkthrough | Agent Design | easy | No | No |
| [`agentdiscovery`](https://tryhackme.com/r/room/agentdiscovery) | walkthrough | Agent Discovery | easy | No | No |
| [`hh-overheardatbreakfast-6f01793c`](https://tryhackme.com/r/room/hh-overheardatbreakfast-6f01793c) | challenge | Overheard at Breakfast | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-overheardatbreakfast-6f01793c/README.md) |
| [`operationsilenttransfer`](https://tryhackme.com/r/room/operationsilenttransfer) | challenge | The Silent Transfer | easy | No | No |
| [`hh-beachbar-d849f7f7`](https://tryhackme.com/r/room/hh-beachbar-d849f7f7) | challenge | Beach Bar | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-beachbar-d849f7f7/README.md) |
| [`hh-packedlight-02e5330c`](https://tryhackme.com/r/room/hh-packedlight-02e5330c) | challenge | Packed Light | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-packedlight-02e5330c/README.md) |
| [`hh-complimentary-05e0b604`](https://tryhackme.com/r/room/hh-complimentary-05e0b604) | challenge | Complimentary | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-complimentary-05e0b604/README.md) |
| [`hh-room404-804573bf`](https://tryhackme.com/r/room/hh-room404-804573bf) | challenge | Room 404 | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-room404-804573bf/README.md) |
| [`hh-theconciergeknows-2d7eb4d9`](https://tryhackme.com/r/room/hh-theconciergeknows-2d7eb4d9) | challenge | The Concierge Knows Too Much | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-theconciergeknows-2d7eb4d9/README.md) |
| [`hh-thebrochure-081f3e36`](https://tryhackme.com/r/room/hh-thebrochure-081f3e36) | challenge | The Brochure | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-thebrochure-081f3e36/README.md) |
| [`wordpresscve202663030`](https://tryhackme.com/r/room/wordpresscve202663030) | walkthrough | WP2Shell: CVE-2026-63030 | easy | No | No |
| [`brr`](https://tryhackme.com/r/room/brr) | challenge | Brr | easy | No | No |
| [`socl2alerttriage`](https://tryhackme.com/r/room/socl2alerttriage) | walkthrough | SOC L2 Alert Triage | easy | Yes | No |
| [`sourcecodereviewsphp`](https://tryhackme.com/r/room/sourcecodereviewsphp) | walkthrough | Source Code Review: PHP | easy | No | No |
| [`aisecuritythreats`](https://tryhackme.com/r/room/aisecuritythreats) | walkthrough | AI Security Threats | easy | Yes | No |
| [`cve202646331`](https://tryhackme.com/r/room/cve202646331) | walkthrough | CVE-2026-46331: pedit COW | easy | No | No |
| [`foolsmate`](https://tryhackme.com/r/room/foolsmate) | challenge | Fools Mate | easy | No | No |
| [`ctiforalerttriage`](https://tryhackme.com/r/room/ctiforalerttriage) | walkthrough | CTI for Alert Triage | easy | No | No |
| [`threathuntingintroduction`](https://tryhackme.com/r/room/threathuntingintroduction) | walkthrough | Threat Hunting: Introduction | easy | Yes | No |
| [`seniorsecanalystintro`](https://tryhackme.com/r/room/seniorsecanalystintro) | walkthrough | Senior Security Analyst Intro | easy | Yes | No |
| [`introductiontoawssecuritytools`](https://tryhackme.com/r/room/introductiontoawssecuritytools) | walkthrough | Introduction to AWS Security Tools | easy | No | No |
| [`introductiontocloudstorage`](https://tryhackme.com/r/room/introductiontocloudstorage) | walkthrough | Introduction to Cloud Storage | easy | No | No |
| [`introductiontocloudcomputing`](https://tryhackme.com/r/room/introductiontocloudcomputing) | walkthrough | Introduction to Cloud Computing | easy | No | No |
| [`introductiontocloudnetworking`](https://tryhackme.com/r/room/introductiontocloudnetworking) | walkthrough | Introduction to Cloud Networking | easy | No | No |
| [`introductiontoiam`](https://tryhackme.com/r/room/introductiontoiam) | walkthrough | Introduction to IAM | easy | No | No |
| [`sharedresponsibilitymodel`](https://tryhackme.com/r/room/sharedresponsibilitymodel) | walkthrough | Shared Responsibility Model | easy | No | No |
| [`awsfirststeps`](https://tryhackme.com/r/room/awsfirststeps) | walkthrough | First Steps Into AWS | easy | No | No |
| [`defensivesecuritytrends`](https://tryhackme.com/r/room/defensivesecuritytrends) | walkthrough | Defensive Security Trends | easy | Yes | No |
| [`irpreparation`](https://tryhackme.com/r/room/irpreparation) | walkthrough | Preparation | easy | No | No |
| [`defensivesecurityintroexp`](https://tryhackme.com/r/room/defensivesecurityintroexp) | walkthrough | Defensive Security Intro | easy | Yes | No |
| [`linuxfundamentalspt15vm`](https://tryhackme.com/r/room/linuxfundamentalspt15vm) | walkthrough | Linux Fundamentals (Pt1) | easy | No | No |
| [`sqlinjectionintroduction`](https://tryhackme.com/r/room/sqlinjectionintroduction) | walkthrough | SQL Injection Introduction | easy | No | No |
| [`introtodetectioneng`](https://tryhackme.com/r/room/introtodetectioneng) | walkthrough | Intro to Detection Engineering | easy | No | No |
| [`cve202642945`](https://tryhackme.com/r/room/cve202642945) | walkthrough | CVE-2026-42945: Nginx Rift | easy | No | No |
| [`cve202646300`](https://tryhackme.com/r/room/cve202646300) | walkthrough | CVE-2026-46300: Fragnesia | easy | No | No |
| [`proxychallenge`](https://tryhackme.com/r/room/proxychallenge) | challenge | Proxy | easy | No | No |
| [`operationcoldstart`](https://tryhackme.com/r/room/operationcoldstart) | challenge | Operation Coldstart | easy | No | No |
| [`operationpromotion`](https://tryhackme.com/r/room/operationpromotion) | challenge | Operation Promotion | easy | No | No |
| [`contentdiscoveryx`](https://tryhackme.com/r/room/contentdiscoveryx) | walkthrough | Content Discovery | easy | Yes | No |
| [`modernwebstacks`](https://tryhackme.com/r/room/modernwebstacks) | walkthrough | Modern Web Stacks | easy | Yes | No |
| [`exploitationandweaponisation`](https://tryhackme.com/r/room/exploitationandweaponisation) | walkthrough | Exploitation and Weaponisation | easy | No | No |
| [`cloudsecurityfundamentals`](https://tryhackme.com/r/room/cloudsecurityfundamentals) | walkthrough | Cloud Security Fundamentals | easy | No | No |
| [`brokenauthentication`](https://tryhackme.com/r/room/brokenauthentication) | walkthrough | Broken Authentication | easy | No | No |
| [`guidedpentestweb`](https://tryhackme.com/r/room/guidedpentestweb) | walkthrough | Guided Pentest: Web | easy | No | No |
| [`passwordcracking`](https://tryhackme.com/r/room/passwordcracking) | walkthrough | Password Cracking | easy | Yes | No |
| [`hostserverconfigurationreviews`](https://tryhackme.com/r/room/hostserverconfigurationreviews) | walkthrough | Host-Server Configuration Reviews | easy | No | No |
| [`pythoncoreconcepts`](https://tryhackme.com/r/room/pythoncoreconcepts) | walkthrough | Python: Core Concepts | easy | No | No |
| [`pythonbuildingscripts`](https://tryhackme.com/r/room/pythonbuildingscripts) | walkthrough | Python: Building Scripts | easy | No | No |
| [`guidedpentestinfrastructure`](https://tryhackme.com/r/room/guidedpentestinfrastructure) | walkthrough | Guided Pentest: Infrastructure | easy | No | No |
| [`penetrationtestingframeworks`](https://tryhackme.com/r/room/penetrationtestingframeworks) | walkthrough | Penetration Testing Frameworks | easy | Yes | No |
| [`wirelesssecurity`](https://tryhackme.com/r/room/wirelesssecurity) | walkthrough | Wireless Security | easy | No | No |
| [`walkinganapp`](https://tryhackme.com/r/room/walkinganapp) | walkthrough | Walking An Application | easy | No | No |
| [`apitesting`](https://tryhackme.com/r/room/apitesting) | walkthrough | API Pentesting | easy | Yes | No |
| [`diveintopentesting`](https://tryhackme.com/r/room/diveintopentesting) | walkthrough | Dive Into Pentesting | easy | Yes | No |
| [`jump`](https://tryhackme.com/r/room/jump) | challenge | Jump | easy | No | No |
| [`planningandscoping`](https://tryhackme.com/r/room/planningandscoping) | walkthrough | Planning and Scoping | easy | No | No |
| [`linprivenum`](https://tryhackme.com/r/room/linprivenum) | walkthrough | Linux Privilege Escalation: Enumeration | easy | No | No |
| [`checkmate`](https://tryhackme.com/r/room/checkmate) | challenge | Checkmate | easy | No | No |
| [`vectara`](https://tryhackme.com/r/room/vectara) | challenge | Vectara | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/vectara/README.md) |
| [`cve202643284`](https://tryhackme.com/r/room/cve202643284) | walkthrough | CVE-2026-43284: Dirty Frag | easy | No | No |
| [`cve202631341`](https://tryhackme.com/r/room/cve202631341) | walkthrough | CVE-2026-31431: Copy-Fail | easy | No | No |
| [`introductiontowordlists`](https://tryhackme.com/r/room/introductiontowordlists) | walkthrough | Introduction to Wordlists | easy | No | No |
| [`basicvulnerabilityidentificationtechniques`](https://tryhackme.com/r/room/basicvulnerabilityidentificationtechniques) | walkthrough | Basic Vulnerability Identification Techniques | easy | Yes | No |
| [`understandingvulnerabilitydatabases`](https://tryhackme.com/r/room/understandingvulnerabilitydatabases) | walkthrough | Understanding Vulnerability Databases | easy | Yes | No |
| [`introductiontotheworldofotics`](https://tryhackme.com/r/room/introductiontotheworldofotics) | walkthrough | Introduction to the World of OT/ICS | easy | No | No |
| [`letter`](https://tryhackme.com/r/room/letter) | challenge | Letter | easy | No | No |
| [`aithreatmodellingassessment`](https://tryhackme.com/r/room/aithreatmodellingassessment) | challenge | AI Threat Modelling Assessment | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/aithreatmodellingassessment/README.md) |
| [`llmborghini`](https://tryhackme.com/r/room/llmborghini) | challenge | LLMborghini | easy | Yes | No |
| [`promptengineeringaisec`](https://tryhackme.com/r/room/promptengineeringaisec) | walkthrough | Prompt Engineering | easy | Yes | No |
| [`understanding-ai-supplychains`](https://tryhackme.com/r/room/understanding-ai-supplychains) | walkthrough | Understanding AI Supply Chains | easy | Yes | No |
| [`ragsecurityfundamentals`](https://tryhackme.com/r/room/ragsecurityfundamentals) | walkthrough | RAG Security Fundamentals | easy | Yes | No |
| [`checkpoint`](https://tryhackme.com/r/room/checkpoint) | challenge | Checkpoint | easy | Yes | No |
| [`payload`](https://tryhackme.com/r/room/payload) | challenge | Payload | easy | Yes | No |
| [`phishingbasics`](https://tryhackme.com/r/room/phishingbasics) | walkthrough | Phishing Basics | easy | Yes | No |
| [`csrfintroduction`](https://tryhackme.com/r/room/csrfintroduction) | walkthrough | CSRF Introduction | easy | Yes | No |
| [`waterbottle`](https://tryhackme.com/r/room/waterbottle) | challenge | Water Bottle | easy | No | No |
| [`reportwritingsocl2`](https://tryhackme.com/r/room/reportwritingsocl2) | walkthrough | Report Writing for SOC L2 | easy | Yes | No |
| [`devdiaries`](https://tryhackme.com/r/room/devdiaries) | challenge | Dev Diaries | easy | No | No |
| [`missingperson`](https://tryhackme.com/r/room/missingperson) | challenge | Missing Person | easy | No | No |
| [`becomeadefender`](https://tryhackme.com/r/room/becomeadefender) | walkthrough | Become a Defender | easy | No | No |
| [`becomeahacker`](https://tryhackme.com/r/room/becomeahacker) | walkthrough | Become a Hacker | easy | No | No |
| [`cryptographyconcepts`](https://tryhackme.com/r/room/cryptographyconcepts) | walkthrough | Cryptography Concepts | easy | No | No |
| [`theciatriad`](https://tryhackme.com/r/room/theciatriad) | walkthrough | The CIA Triad | easy | Yes | No |
| [`databasesqlbasics`](https://tryhackme.com/r/room/databasesqlbasics) | walkthrough | Database SQL Basics | easy | No | No |
| [`pythonsimpledemo`](https://tryhackme.com/r/room/pythonsimpledemo) | walkthrough | Python: Simple Demo | easy | Yes | No |
| [`lafb2026e6`](https://tryhackme.com/r/room/lafb2026e6) | challenge | CupidBot | easy | No | No |
| [`lafb2026e9`](https://tryhackme.com/r/room/lafb2026e9) | challenge | Hidden Deep Into my Heart | easy | No | No |
| [`lafb2026e5`](https://tryhackme.com/r/room/lafb2026e5) | challenge | TryHeartMe | easy | No | No |
| [`lafb2026e4`](https://tryhackme.com/r/room/lafb2026e4) | challenge | Speed Chatting | easy | No | No |
| [`lafb2026e3`](https://tryhackme.com/r/room/lafb2026e3) | challenge | Cupid's Matchmaker | easy | No | No |
| [`lafb2026e2`](https://tryhackme.com/r/room/lafb2026e2) | challenge | Love Letter Locker | easy | No | No |
| [`dataencoding`](https://tryhackme.com/r/room/dataencoding) | walkthrough | Data Encoding | easy | Yes | No |
| [`datarepresentation`](https://tryhackme.com/r/room/datarepresentation) | walkthrough | Data Representation | easy | Yes | No |
| [`computertypes`](https://tryhackme.com/r/room/computertypes) | walkthrough | Computer Types | easy | Yes | No |
| [`insideacomputer`](https://tryhackme.com/r/room/insideacomputer) | walkthrough | Inside a Computer System | easy | Yes | No |
| [`windowsclibasics`](https://tryhackme.com/r/room/windowsclibasics) | walkthrough | Windows CLI Basics | easy | Yes | No |
| [`linuxclibasics`](https://tryhackme.com/r/room/linuxclibasics) | walkthrough | Linux CLI Basics | easy | Yes | No |
| [`windowsbasics`](https://tryhackme.com/r/room/windowsbasics) | walkthrough | Windows Basics | easy | Yes | No |
| [`operatingsystemsintroduction`](https://tryhackme.com/r/room/operatingsystemsintroduction) | walkthrough | Operating Systems: Introduction | easy | Yes | No |
| [`osintchallengeiv`](https://tryhackme.com/r/room/osintchallengeiv) | challenge | Digital Footprint | easy | No | No |
| [`clientserverbasics`](https://tryhackme.com/r/room/clientserverbasics) | walkthrough | Client-Server Basics | easy | Yes | No |
| [`virtualisationbasics`](https://tryhackme.com/r/room/virtualisationbasics) | walkthrough | Virtualisation Basics | easy | Yes | No |
| [`cloudcomputingfundamentals`](https://tryhackme.com/r/room/cloudcomputingfundamentals) | walkthrough | Cloud Computing Fundamentals | easy | Yes | No |
| [`operationslitherIU`](https://tryhackme.com/r/room/operationslitherIU) | challenge | Operation Slither | easy | No | No |
| [`cloudsecuritypitfalls`](https://tryhackme.com/r/room/cloudsecuritypitfalls) | walkthrough | Cloud Security Pitfalls | easy | Yes | No |
| [`dsicyber1013n3`](https://tryhackme.com/r/room/dsicyber1013n3) | walkthrough | Defensive Security Intro | easy | No | No |
| [`careersincybersn`](https://tryhackme.com/r/room/careersincybersn) | walkthrough | Careers in Cyber | easy | No | No |
| [`n8ncve202568613`](https://tryhackme.com/r/room/n8ncve202568613) | walkthrough | n8n: CVE-2025-68613 | easy | No | No |
| [`webhackingusingcurl-aoc2025-w8q1a4s7d0`](https://tryhackme.com/r/room/webhackingusingcurl-aoc2025-w8q1a4s7d0) | walkthrough | Exploitation with cURL - Hoperation Eggsploit | easy | Yes | No |
| [`cloudenum-aoc2025-y4u7i0o3p6`](https://tryhackme.com/r/room/cloudenum-aoc2025-y4u7i0o3p6) | walkthrough | AWS Security - S3cret Santa | easy | Yes | No |
| [`htapowershell-aoc2025-p2l5k8j1h4`](https://tryhackme.com/r/room/htapowershell-aoc2025-p2l5k8j1h4) | walkthrough | Malware Analysis - Malhare.exe | easy | Yes | No |
| [`race-conditions-aoc2025-d7f0g3h6j9`](https://tryhackme.com/r/room/race-conditions-aoc2025-d7f0g3h6j9) | walkthrough | Race Conditions - Toy to The World | easy | Yes | No |
| [`xss-aoc2025-c5j8b1m4t6`](https://tryhackme.com/r/room/xss-aoc2025-c5j8b1m4t6) | walkthrough | XSS - Merry XSSMas | easy | Yes | No |
| [`attacks-on-ecrypted-files-aoc2025-asdfghj123`](https://tryhackme.com/r/room/attacks-on-ecrypted-files-aoc2025-asdfghj123) | walkthrough | Passwords - A Cracking Christmas | easy | Yes | No |
| [`promptinjection-aoc2025-sxUMnCkvLO`](https://tryhackme.com/r/room/promptinjection-aoc2025-sxUMnCkvLO) | walkthrough | Prompt Injection - Sched-yule conflict | easy | Yes | No |
| [`networkservices-aoc2025-jnsoqbxgky`](https://tryhackme.com/r/room/networkservices-aoc2025-jnsoqbxgky) | walkthrough | Network Discovery - Scan-ta Clause | easy | Yes | No |
| [`react2shellcve202555182`](https://tryhackme.com/r/room/react2shellcve202555182) | walkthrough | React2Shell: CVE-2025-55182 | easy | No | No |
| [`AIforcyber-aoc2025-y9wWQ1zRgB`](https://tryhackme.com/r/room/AIforcyber-aoc2025-y9wWQ1zRgB) | walkthrough | AI in Security - old sAInt nick | easy | Yes | No |
| [`phishing-aoc2025-h2tkye9fzU`](https://tryhackme.com/r/room/phishing-aoc2025-h2tkye9fzU) | walkthrough | Phishing - Merry Clickmas | easy | Yes | No |
| [`linuxcli-aoc2025-o1fpqkvxti`](https://tryhackme.com/r/room/linuxcli-aoc2025-o1fpqkvxti) | walkthrough | Linux CLI - Shells Bells | easy | Yes | No |
| [`healthgpt`](https://tryhackme.com/r/room/healthgpt) | challenge | HealthGPT | easy | No | No |
| [`bankgpt`](https://tryhackme.com/r/room/bankgpt) | challenge | BankGPT | easy | No | No |
| [`thecasesevenminutesontheseine`](https://tryhackme.com/r/room/thecasesevenminutesontheseine) | challenge | The Case: Seven Minutes on the Seine | easy | No | No |
| [`adventofcyberpreptrack`](https://tryhackme.com/r/room/adventofcyberpreptrack) | walkthrough | Advent of Cyber Prep Track | easy | Yes | No |
| [`outputhandlingandprivacyrisks`](https://tryhackme.com/r/room/outputhandlingandprivacyrisks) | walkthrough | LLM Output Handling and Privacy Risks | easy | No | No |
| [`djangocve202564459`](https://tryhackme.com/r/room/djangocve202564459) | walkthrough | Django: CVE-2025-64459 | easy | No | No |
| [`wafintroduction`](https://tryhackme.com/r/room/wafintroduction) | walkthrough | WAF: Introduction | easy | No | No |
| [`owasptopten2025three`](https://tryhackme.com/r/room/owasptopten2025three) | walkthrough | OWASP Top 10 2025: Insecure Data Handling | easy | No | No |
| [`owasptopten2025two`](https://tryhackme.com/r/room/owasptopten2025two) | walkthrough | OWASP Top 10 2025: Application Design Flaws | easy | No | No |
| [`owasptopten2025one`](https://tryhackme.com/r/room/owasptopten2025one) | walkthrough | OWASP Top 10 2025: IAAA Failures | easy | No | No |
| [`inputmanipulationpromptinjection`](https://tryhackme.com/r/room/inputmanipulationpromptinjection) | walkthrough | Input Manipulation & Prompt Injection | easy | No | No |
| [`livingoffthelandattacks`](https://tryhackme.com/r/room/livingoffthelandattacks) | walkthrough | Living Off the Land Attacks | easy | Yes | No |
| [`phishingpond`](https://tryhackme.com/r/room/phishingpond) | challenge | The Phishing Pond | easy | No | No |
| [`networktrafficbasics`](https://tryhackme.com/r/room/networktrafficbasics) | walkthrough | Network Traffic Basics | easy | Yes | No |
| [`shadowtrace`](https://tryhackme.com/r/room/shadowtrace) | challenge | Shadow Trace | easy | No | No |
| [`mitmdetection`](https://tryhackme.com/r/room/mitmdetection) | walkthrough | Man-in-the-Middle Detection | easy | Yes | No |
| [`networksecurityessentials`](https://tryhackme.com/r/room/networksecurityessentials) | walkthrough | Network Security Essentials | easy | Yes | No |
| [`detectingwebddos`](https://tryhackme.com/r/room/detectingwebddos) | walkthrough | Detecting Web DDoS | easy | Yes | No |
| [`linuxloggingforsoc`](https://tryhackme.com/r/room/linuxloggingforsoc) | walkthrough | Linux Logging for SOC | easy | Yes | No |
| [`chainingvulnerabilitiesZp`](https://tryhackme.com/r/room/chainingvulnerabilitiesZp) | walkthrough | Chaining Vulnerabilities | easy | No | No |
| [`invite-only`](https://tryhackme.com/r/room/invite-only) | challenge | Invite Only | easy | No | No |
| [`detectingwebattacks`](https://tryhackme.com/r/room/detectingwebattacks) | walkthrough | Detecting Web Attacks | easy | Yes | No |
| [`socroleinblueteam`](https://tryhackme.com/r/room/socroleinblueteam) | walkthrough | SOC Role in Blue Team | easy | Yes | No |
| [`malwareclassification`](https://tryhackme.com/r/room/malwareclassification) | walkthrough | Malware Classification | easy | Yes | No |
| [`introductiontoedrs`](https://tryhackme.com/r/room/introductiontoedrs) | walkthrough | Introduction to EDR | easy | Yes | No |
| [`websecurityessentials`](https://tryhackme.com/r/room/websecurityessentials) | walkthrough | Web Security Essentials | easy | Yes | No |
| [`fileandhashthreatintel`](https://tryhackme.com/r/room/fileandhashthreatintel) | walkthrough | File and Hash Threat Intel | easy | No | No |
| [`systemsattackvectors`](https://tryhackme.com/r/room/systemsattackvectors) | walkthrough | Systems as Attack Vectors | easy | Yes | No |
| [`detectingwebshells`](https://tryhackme.com/r/room/detectingwebshells) | walkthrough | Detecting Web Shells | easy | Yes | No |
| [`soupedecode01`](https://tryhackme.com/r/room/soupedecode01) | challenge | Soupedecode 01 | easy | No | No |
| [`humansattackvectors`](https://tryhackme.com/r/room/humansattackvectors) | walkthrough | Humans as Attack Vectors | easy | Yes | No |
| [`hfb1stolenmount`](https://tryhackme.com/r/room/hfb1stolenmount) | challenge | Stolen Mount | easy | No | No |
| [`hfb1sneakypatch`](https://tryhackme.com/r/room/hfb1sneakypatch) | challenge | Sneaky Patch | easy | No | No |
| [`hfb1infinityshell`](https://tryhackme.com/r/room/hfb1infinityshell) | challenge | Infinity Shell | easy | No | No |
| [`hfb1hideandseek`](https://tryhackme.com/r/room/hfb1hideandseek) | challenge | Hide and Seek | easy | No | No |
| [`aimlsecuritythreats`](https://tryhackme.com/r/room/aimlsecuritythreats) | walkthrough | The Building Blocks of AI | easy | Yes | No |
| [`hfb1evilgptv2`](https://tryhackme.com/r/room/hfb1evilgptv2) | challenge | Evil-GPT v2 | easy | No | No |
| [`hfb1evilgpt`](https://tryhackme.com/r/room/hfb1evilgpt) | challenge | Evil-GPT | easy | No | No |
| [`hfb1order`](https://tryhackme.com/r/room/hfb1order) | challenge | Order | easy | No | No |
| [`hfb1darkmatter`](https://tryhackme.com/r/room/hfb1darkmatter) | challenge | DarkMatter | easy | No | No |
| [`hfb1cryptosystem`](https://tryhackme.com/r/room/hfb1cryptosystem) | challenge | Cryptosystem | easy | No | No |
| [`hfb1cipherssecretmessage`](https://tryhackme.com/r/room/hfb1cipherssecretmessage) | challenge | Cipher's Secret Message | easy | No | No |
| [`oracle9`](https://tryhackme.com/r/room/oracle9) | challenge | Oracle 9 | easy | No | No |
| [`windowsloggingforsoc`](https://tryhackme.com/r/room/windowsloggingforsoc) | walkthrough | Windows Logging for SOC | easy | Yes | No |
| [`customtoolingviabrowserautomation`](https://tryhackme.com/r/room/customtoolingviabrowserautomation) | walkthrough | Tooling via Browser Automation | easy | No | No |
| [`roundcubecve202549113`](https://tryhackme.com/r/room/roundcubecve202549113) | walkthrough | Roundcube: CVE-2025-49113 | easy | No | No |
| [`hfb1thegamev2`](https://tryhackme.com/r/room/hfb1thegamev2) | challenge | The Game v2 | easy | No | No |
| [`hfb1thegame`](https://tryhackme.com/r/room/hfb1thegame) | challenge | The Game | easy | No | No |
| [`hfb1flagvault2`](https://tryhackme.com/r/room/hfb1flagvault2) | challenge | Flag Vault 2 | easy | No | No |
| [`hfb1flagvault`](https://tryhackme.com/r/room/hfb1flagvault) | challenge | Flag Vault | easy | No | No |
| [`mobileacquisition`](https://tryhackme.com/r/room/mobileacquisition) | walkthrough | Mobile Acquisition | easy | No | No |
| [`hfb1abucketofphish`](https://tryhackme.com/r/room/hfb1abucketofphish) | challenge | A Bucket of Phish | easy | No | No |
| [`hfb1passcode`](https://tryhackme.com/r/room/hfb1passcode) | challenge | PassCode | easy | No | No |
| [`androidanalysis`](https://tryhackme.com/r/room/androidanalysis) | walkthrough | Android Analysis | easy | No | No |
| [`writingpentestreports`](https://tryhackme.com/r/room/writingpentestreports) | walkthrough | Writing Pentest Reports | easy | No | No |
| [`socmetricsobjectives`](https://tryhackme.com/r/room/socmetricsobjectives) | walkthrough | SOC Metrics and Objectives | easy | Yes | No |
| [`memoryacquisition`](https://tryhackme.com/r/room/memoryacquisition) | walkthrough | Memory Acquisition | easy | No | No |
| [`introtographqlhacking`](https://tryhackme.com/r/room/introtographqlhacking) | walkthrough | Intro to GraphQL Hacking | easy | No | No |
| [`socworkbookslookups`](https://tryhackme.com/r/room/socworkbookslookups) | walkthrough | SOC Workbooks and Lookups | easy | Yes | No |
| [`erlangotpsshcve202532433`](https://tryhackme.com/r/room/erlangotpsshcve202532433) | walkthrough | Erlang/OTP SSH: CVE-2025-32433 | easy | No | No |
| [`memoryanalysisintroduction`](https://tryhackme.com/r/room/memoryanalysisintroduction) | walkthrough | Memory Analysis Introduction | easy | No | No |
| [`customtoolingpython`](https://tryhackme.com/r/room/customtoolingpython) | walkthrough | Custom Tooling Using Python | easy | No | No |
| [`socl1alertreporting`](https://tryhackme.com/r/room/socl1alertreporting) | walkthrough | SOC L1 Alert Reporting | easy | Yes | No |
| [`justlooking`](https://tryhackme.com/r/room/justlooking) | challenge | MS Sentinel: Just Looking | easy | No | No |
| [`socl1alerttriage`](https://tryhackme.com/r/room/socl1alerttriage) | walkthrough | SOC L1 Alert Triage | easy | Yes | No |
| [`compromisedwindowsanalysis`](https://tryhackme.com/r/room/compromisedwindowsanalysis) | walkthrough | Compromised Windows Analysis | easy | Yes | No |
| [`breakingcryptothesimpleway`](https://tryhackme.com/r/room/breakingcryptothesimpleway) | walkthrough | Breaking Crypto the Simple Way | easy | Yes | No |
| [`macosforensicsbasics`](https://tryhackme.com/r/room/macosforensicsbasics) | walkthrough | macOS Forensics: The Basics | easy | No | No |
| [`simplehelpcve202457727`](https://tryhackme.com/r/room/simplehelpcve202457727) | walkthrough | SimpleHelp: CVE-2024-57727 | easy | No | No |
| [`nextjscve202529927`](https://tryhackme.com/r/room/nextjscve202529927) | walkthrough | Next.js: CVE-2025-29927 | easy | No | No |
| [`tomcatcve202450379`](https://tryhackme.com/r/room/tomcatcve202450379) | walkthrough | Tomcat: CVE-2024-50379 | easy | No | No |
| [`billing`](https://tryhackme.com/r/room/billing) | challenge | Billing | easy | No | No |
| [`kqlkustobasicqueries`](https://tryhackme.com/r/room/kqlkustobasicqueries) | walkthrough | KQL (Kusto): Basic Queries | easy | No | No |
| [`kqlkustointroduction`](https://tryhackme.com/r/room/kqlkustointroduction) | walkthrough | KQL (Kusto): Introduction | easy | No | No |
| [`sentineldetect`](https://tryhackme.com/r/room/sentineldetect) | walkthrough | MS Sentinel: Detect | easy | No | No |
| [`sentinelingestdata`](https://tryhackme.com/r/room/sentinelingestdata) | walkthrough | MS Sentinel: Ingest Data | easy | No | No |
| [`sentineldeploy`](https://tryhackme.com/r/room/sentineldeploy) | walkthrough | MS Sentinel: Deploy | easy | No | No |
| [`sentinelintroduction`](https://tryhackme.com/r/room/sentinelintroduction) | walkthrough | MS Sentinel: Introduction | easy | Yes | No |
| [`bypassreallysimplesecurity`](https://tryhackme.com/r/room/bypassreallysimplesecurity) | walkthrough | Bypass Really Simple Security | easy | No | No |
| [`lightroom`](https://tryhackme.com/r/room/lightroom) | challenge | Light | easy | No | No |
| [`lofi`](https://tryhackme.com/r/room/lofi) | challenge | Lo-Fi | easy | No | No |
| [`insecurerandomness`](https://tryhackme.com/r/room/insecurerandomness) | walkthrough | Insecure Randomness | easy | No | No |
| [`silverplatter`](https://tryhackme.com/r/room/silverplatter) | challenge | Silver Platter | easy | No | No |
| [`adventofcyber2024`](https://tryhackme.com/r/room/adventofcyber2024) | walkthrough | Advent of Cyber 2024 | easy | Yes | No |
| [`thestickershop`](https://tryhackme.com/r/room/thestickershop) | challenge | The Sticker Shop | easy | No | No |
| [`lookup`](https://tryhackme.com/r/room/lookup) | challenge | Lookup | easy | No | No |
| [`supplychainattacks`](https://tryhackme.com/r/room/supplychainattacks) | walkthrough | Supply Chain Attack: Lottie | easy | No | No |
| [`mousetrap`](https://tryhackme.com/r/room/mousetrap) | walkthrough | Mouse Trap | easy | No | No |
| [`whiterose`](https://tryhackme.com/r/room/whiterose) | challenge | Whiterose | easy | No | No |
| [`shellsoverview`](https://tryhackme.com/r/room/shellsoverview) | walkthrough | Shells Overview | easy | Yes | No |
| [`sqlfundamentals`](https://tryhackme.com/r/room/sqlfundamentals) | walkthrough | SQL Fundamentals | easy | Yes | No |
| [`webapplicationbasics`](https://tryhackme.com/r/room/webapplicationbasics) | walkthrough | Web Application Basics | easy | Yes | No |
| [`javascriptessentials`](https://tryhackme.com/r/room/javascriptessentials) | walkthrough | JavaScript Essentials | easy | Yes | No |
| [`sqlmapthebasics`](https://tryhackme.com/r/room/sqlmapthebasics) | walkthrough | SQLMap: The Basics | easy | Yes | No |
| [`gobusterthebasics`](https://tryhackme.com/r/room/gobusterthebasics) | walkthrough | Gobuster: The Basics | easy | Yes | No |
| [`linuxshells`](https://tryhackme.com/r/room/linuxshells) | walkthrough | Linux Shells | easy | Yes | No |
| [`remnuxgettingstarted`](https://tryhackme.com/r/room/remnuxgettingstarted) | walkthrough | REMnux: Getting Started | easy | Yes | No |
| [`flarevmarsenaloftools`](https://tryhackme.com/r/room/flarevmarsenaloftools) | walkthrough | FlareVM: Arsenal of Tools | easy | Yes | No |
| [`windowspowershell`](https://tryhackme.com/r/room/windowspowershell) | walkthrough | Windows PowerShell | easy | Yes | No |
| [`capabasics`](https://tryhackme.com/r/room/capabasics) | walkthrough | CAPA: The Basics | easy | Yes | No |
| [`hashingbasics`](https://tryhackme.com/r/room/hashingbasics) | walkthrough | Hashing Basics | easy | Yes | No |
| [`cryptographybasics`](https://tryhackme.com/r/room/cryptographybasics) | walkthrough | Cryptography Basics | easy | Yes | No |
| [`publickeycrypto`](https://tryhackme.com/r/room/publickeycrypto) | walkthrough | Public Key Cryptography Basics | easy | Yes | No |
| [`cyberchefbasics`](https://tryhackme.com/r/room/cyberchefbasics) | walkthrough | CyberChef: The Basics | easy | Yes | No |
| [`vulnerabilityscanneroverview`](https://tryhackme.com/r/room/vulnerabilityscanneroverview) | walkthrough | Vulnerability Scanner Overview | easy | Yes | No |
| [`idsfundamentals`](https://tryhackme.com/r/room/idsfundamentals) | walkthrough | IDS Fundamentals | easy | Yes | No |
| [`firewallfundamentals`](https://tryhackme.com/r/room/firewallfundamentals) | walkthrough | Firewall Fundamentals | easy | Yes | No |
| [`digitalforensicsfundamentals`](https://tryhackme.com/r/room/digitalforensicsfundamentals) | walkthrough | Digital Forensics Fundamentals | easy | Yes | No |
| [`socfundamentals`](https://tryhackme.com/r/room/socfundamentals) | walkthrough | SOC Fundamentals | easy | Yes | No |
| [`logsfundamentals`](https://tryhackme.com/r/room/logsfundamentals) | walkthrough | Logs Fundamentals | easy | Yes | No |
| [`incidentresponsefundamentals`](https://tryhackme.com/r/room/incidentresponsefundamentals) | walkthrough | Incident Response Fundamentals | easy | Yes | No |
| [`networkingsecureprotocols`](https://tryhackme.com/r/room/networkingsecureprotocols) | walkthrough | Networking Secure Protocols | easy | Yes | No |
| [`networkingcoreprotocols`](https://tryhackme.com/r/room/networkingcoreprotocols) | walkthrough | Networking Core Protocols | easy | Yes | No |
| [`networkingessentials`](https://tryhackme.com/r/room/networkingessentials) | walkthrough | Networking Essentials | easy | Yes | No |
| [`tcpdump`](https://tryhackme.com/r/room/tcpdump) | walkthrough | Tcpdump: The Basics | easy | Yes | No |
| [`networkingconcepts`](https://tryhackme.com/r/room/networkingconcepts) | walkthrough | Networking Concepts | easy | Yes | No |
| [`nmap`](https://tryhackme.com/r/room/nmap) | walkthrough | Nmap: The Basics | easy | Yes | No |
| [`searchskillscS`](https://tryhackme.com/r/room/searchskillscS) | walkthrough | Search Skills | easy | No | No |
| [`windowscommandline`](https://tryhackme.com/r/room/windowscommandline) | walkthrough | Windows Command Line | easy | Yes | No |
| [`brains`](https://tryhackme.com/r/room/brains) | challenge | Brains | easy | No | No |
| [`pyrat`](https://tryhackme.com/r/room/pyrat) | challenge | Pyrat | easy | No | No |
| [`cheesectfv10`](https://tryhackme.com/r/room/cheesectfv10) | challenge | Cheese CTF | easy | No | No |
| [`linuxincidentsurface`](https://tryhackme.com/r/room/linuxincidentsurface) | walkthrough | Linux Incident Surface | easy | No | No |
| [`jwtsecurity`](https://tryhackme.com/r/room/jwtsecurity) | walkthrough | JWT Security | easy | Yes | No |
| [`irplaybooks`](https://tryhackme.com/r/room/irplaybooks) | walkthrough | IR Playbooks | easy | No | No |
| [`hostedhypervisors`](https://tryhackme.com/r/room/hostedhypervisors) | walkthrough | Hosted Hypervisors  | easy | No | No |
| [`multifactorauthentications`](https://tryhackme.com/r/room/multifactorauthentications) | walkthrough | Multi-Factor Authentication | easy | Yes | No |
| [`hypervisorinternals`](https://tryhackme.com/r/room/hypervisorinternals) | walkthrough | Hypervisor Internals | easy | No | No |
| [`yueiua`](https://tryhackme.com/r/room/yueiua) | challenge | U.A. High School | easy | No | No |
| [`securegitops`](https://tryhackme.com/r/room/securegitops) | walkthrough | Secure GitOps | easy | No | No |
| [`introtocoldsystemforensics`](https://tryhackme.com/r/room/introtocoldsystemforensics) | walkthrough | Intro to Cold System Forensics | easy | No | No |
| [`microservicearchitectures`](https://tryhackme.com/r/room/microservicearchitectures) | walkthrough | Microservices Architectures | easy | No | No |
| [`sessionmanagement`](https://tryhackme.com/r/room/sessionmanagement) | walkthrough | Session Management | easy | Yes | No |
| [`forensicimaging`](https://tryhackme.com/r/room/forensicimaging) | walkthrough | Forensic Imaging | easy | No | No |
| [`enumerationbruteforce`](https://tryhackme.com/r/room/enumerationbruteforce) | walkthrough | Enumeration & Brute Force | easy | Yes | No |
| [`tsharkchallengestwo`](https://tryhackme.com/r/room/tsharkchallengestwo) | challenge | TShark Challenge II: Directory | easy | Yes | No |
| [`tsharkchallengesone`](https://tryhackme.com/r/room/tsharkchallengesone) | challenge | TShark Challenge I: Teamwork | easy | Yes | No |
| [`retracted`](https://tryhackme.com/r/room/retracted) | walkthrough | Retracted | easy | Yes | No |
| [`introductiontocryptops`](https://tryhackme.com/r/room/introductiontocryptops) | walkthrough | Introduction to CryptOps | easy | No | No |
| [`critical`](https://tryhackme.com/r/room/critical) | walkthrough | Critical | easy | Yes | No |
| [`nosqlinjectiontutorial`](https://tryhackme.com/r/room/nosqlinjectiontutorial) | walkthrough | NoSQL Injection | easy | Yes | No |
| [`publisher`](https://tryhackme.com/r/room/publisher) | challenge | Publisher | easy | No | No |
| [`w1seguy`](https://tryhackme.com/r/room/w1seguy) | challenge | W1seGuy | easy | No | No |
| [`snykcode`](https://tryhackme.com/r/room/snykcode) | walkthrough | Snyk Code | easy | No | No |
| [`snykopensource`](https://tryhackme.com/r/room/snykopensource) | walkthrough | Snyk Open Source | easy | No | No |
| [`iosanalysis`](https://tryhackme.com/r/room/iosanalysis) | walkthrough | iOS Analysis | easy | Yes | No |
| [`mkingdom`](https://tryhackme.com/r/room/mkingdom) | challenge | mKingdom | easy | No | No |
| [`tsharkthebasics`](https://tryhackme.com/r/room/tsharkthebasics) | walkthrough | TShark: The Basics | easy | Yes | No |
| [`linuxprocessanalysis`](https://tryhackme.com/r/room/linuxprocessanalysis) | walkthrough | Linux Process Analysis | easy | No | No |
| [`ldapinjection`](https://tryhackme.com/r/room/ldapinjection) | walkthrough | LDAP Injection | easy | Yes | No |
| [`cyberlensp6`](https://tryhackme.com/r/room/cyberlensp6) | challenge | CyberLens | easy | No | No |
| [`irphilosophyethics`](https://tryhackme.com/r/room/irphilosophyethics) | walkthrough | IR Philosophy and Ethics | easy | No | No |
| [`dombasedattacks`](https://tryhackme.com/r/room/dombasedattacks) | walkthrough | DOM-Based Attacks | easy | Yes | No |
| [`windowsnetworkanalysis`](https://tryhackme.com/r/room/windowsnetworkanalysis) | walkthrough | Windows Network Analysis | easy | No | No |
| [`irdifficultiesandchallenges`](https://tryhackme.com/r/room/irdifficultiesandchallenges) | walkthrough | IR Difficulties and Challenges | easy | Yes | No |
| [`corsandsop`](https://tryhackme.com/r/room/corsandsop) | walkthrough | CORS & SOP | easy | Yes | No |
| [`axss`](https://tryhackme.com/r/room/axss) | walkthrough | XSS | easy | Yes | No |
| [`tryhack3mbricksheist`](https://tryhackme.com/r/room/tryhack3mbricksheist) | challenge | TryHack3M: Bricks Heist | easy | No | No |
| [`creative`](https://tryhackme.com/r/room/creative) | challenge | Creative | easy | No | No |
| [`linuxfilesystemanalysis`](https://tryhackme.com/r/room/linuxfilesystemanalysis) | walkthrough | Linux File System Analysis | easy | No | No |
| [`summit`](https://tryhackme.com/r/room/summit) | challenge | Summit | easy | Yes | No |
| [`monikerlink`](https://tryhackme.com/r/room/monikerlink) | walkthrough | Moniker Link (CVE-2024-21413) | easy | Yes | No |
| [`introtok8s`](https://tryhackme.com/r/room/introtok8s) | walkthrough | Intro to Kubernetes | easy | No | No |
| [`introtoiac`](https://tryhackme.com/r/room/introtoiac) | walkthrough | Intro to IaC | easy | No | No |
| [`eviction`](https://tryhackme.com/r/room/eviction) | walkthrough | Eviction | easy | Yes | No |
| [`containerhardening`](https://tryhackme.com/r/room/containerhardening) | walkthrough | Container Hardening | easy | No | No |
| [`httprequestsmuggling`](https://tryhackme.com/r/room/httprequestsmuggling) | walkthrough | HTTP Request Smuggling | easy | Yes | No |
| [`containervulnerabilitiesDG`](https://tryhackme.com/r/room/containervulnerabilitiesDG) | walkthrough | Container Vulnerabilities | easy | No | No |
| [`adventofcyber2023`](https://tryhackme.com/r/room/adventofcyber2023) | walkthrough | Advent of Cyber 2023 | easy | No | No |
| [`dreaming`](https://tryhackme.com/r/room/dreaming) | challenge | Dreaming | easy | No | No |
| [`probe`](https://tryhackme.com/r/room/probe) | walkthrough | Probe | easy | No | No |
| [`loguniverse`](https://tryhackme.com/r/room/loguniverse) | walkthrough | Log Universe | easy | No | No |
| [`cauldron`](https://tryhackme.com/r/room/cauldron) | walkthrough | The Witch's Cauldron | easy | No | No |
| [`bppenguin`](https://tryhackme.com/r/room/bppenguin) | walkthrough | Bulletproof Penguin | easy | No | No |
| [`servidae`](https://tryhackme.com/r/room/servidae) | walkthrough | Servidae | easy | No | No |
| [`hijack`](https://tryhackme.com/r/room/hijack) | challenge | Hijack | easy | No | No |
| [`confluence202322515`](https://tryhackme.com/r/room/confluence202322515) | walkthrough | Confluence CVE-2023-22515 | easy | No | No |
| [`registrypersistencedetection`](https://tryhackme.com/r/room/registrypersistencedetection) | walkthrough | Registry Persistence Detection | easy | No | No |
| [`compiled`](https://tryhackme.com/r/room/compiled) | challenge | Compiled | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/compiled/README.md) |
| [`logoperations`](https://tryhackme.com/r/room/logoperations) | walkthrough | Log Operations | easy | Yes | No |
| [`lessonslearned`](https://tryhackme.com/r/room/lessonslearned) | walkthrough | Lessons Learned | easy | No | No |
| [`eradicationandremediation`](https://tryhackme.com/r/room/eradicationandremediation) | walkthrough | Eradication & Remediation | easy | No | No |
| [`introtologanalysis`](https://tryhackme.com/r/room/introtologanalysis) | walkthrough | Intro to Log Analysis | easy | No | No |
| [`slingshot`](https://tryhackme.com/r/room/slingshot) | walkthrough | Slingshot | easy | No | No |
| [`introductiontothreathunting`](https://tryhackme.com/r/room/introductiontothreathunting) | walkthrough | Threat Hunting: Introduction | easy | No | No |
| [`customalertrulesinwazuh`](https://tryhackme.com/r/room/customalertrulesinwazuh) | walkthrough | Custom Alert Rules in Wazuh | easy | No | No |
| [`cybercrisismanagement`](https://tryhackme.com/r/room/cybercrisismanagement) | walkthrough | Cyber Crisis Management | easy | Yes | No |
| [`introtoirandim`](https://tryhackme.com/r/room/introtoirandim) | walkthrough | Intro to IR and IM | easy | Yes | No |
| [`loggingforaccountability`](https://tryhackme.com/r/room/loggingforaccountability) | walkthrough | Logging for Accountability | easy | Yes | No |
| [`burpsuiteextensions`](https://tryhackme.com/r/room/burpsuiteextensions) | walkthrough | Burp Suite: Extensions | easy | Yes | No |
| [`burpsuiteom`](https://tryhackme.com/r/room/burpsuiteom) | walkthrough | Burp Suite: Other Modules | easy | Yes | No |
| [`codeanalysis`](https://tryhackme.com/r/room/codeanalysis) | challenge | Mother's Secret | easy | Yes | No |
| [`expose`](https://tryhackme.com/r/room/expose) | challenge | Expose | easy | No | No |
| [`seriskmanagement`](https://tryhackme.com/r/room/seriskmanagement) | walkthrough | Risk Management | easy | Yes | No |
| [`introtologs`](https://tryhackme.com/r/room/introtologs) | walkthrough | Intro to Logs | easy | Yes | No |
| [`greprtp`](https://tryhackme.com/r/room/greprtp) | challenge | Grep | easy | No | No |
| [`splunkdashboardsandreports`](https://tryhackme.com/r/room/splunkdashboardsandreports) | walkthrough | Splunk: Dashboards and Reports | easy | Yes | No |
| [`securityengineerintro`](https://tryhackme.com/r/room/securityengineerintro) | walkthrough | Security Engineer Intro | easy | Yes | No |
| [`intelcreationandcontainment`](https://tryhackme.com/r/room/intelcreationandcontainment) | walkthrough | Threat Intel & Containment | easy | No | No |
| [`traverse`](https://tryhackme.com/r/room/traverse) | walkthrough | Traverse | easy | Yes | No |
| [`auditingandmonitoringse`](https://tryhackme.com/r/room/auditingandmonitoringse) | walkthrough | Auditing and Monitoring | easy | Yes | No |
| [`trooper`](https://tryhackme.com/r/room/trooper) | walkthrough | Trooper | easy | Yes | No |
| [`parrotpost`](https://tryhackme.com/r/room/parrotpost) | walkthrough | ParrotPost: Phishing Analysis | easy | No | No |
| [`x8664arch`](https://tryhackme.com/r/room/x8664arch) | walkthrough | x86 Architecture Overview | easy | No | No |
| [`redisl33t`](https://tryhackme.com/r/room/redisl33t) | challenge | Red | easy | No | No |
| [`iaaaidm`](https://tryhackme.com/r/room/iaaaidm) | walkthrough | Identity and Access Management | easy | Yes | No |
| [`snappedphishingline`](https://tryhackme.com/r/room/snappedphishingline) | challenge | Snapped Phish-ing Line | easy | Yes | No |
| [`virtualizationandcontainers`](https://tryhackme.com/r/room/virtualizationandcontainers) | walkthrough | Virtualization and Containers | easy | Yes | No |
| [`catpictures2`](https://tryhackme.com/r/room/catpictures2) | challenge | Cat Pictures 2 | easy | No | No |
| [`owaspbrokenaccesscontrol`](https://tryhackme.com/r/room/owaspbrokenaccesscontrol) | walkthrough | Broken Access Control | easy | No | No |
| [`cybergovernanceregulation`](https://tryhackme.com/r/room/cybergovernanceregulation) | walkthrough | Governance & Regulation | easy | Yes | No |
| [`flip`](https://tryhackme.com/r/room/flip) | challenge | Flip | easy | No | No |
| [`becomeahackeroa`](https://tryhackme.com/r/room/becomeahackeroa) | walkthrough | Become a Hacker | easy | Yes | No |
| [`introtodetectionengineering`](https://tryhackme.com/r/room/introtodetectionengineering) | walkthrough | Intro to Detection Engineering | easy | No | No |
| [`caseb4dm755`](https://tryhackme.com/r/room/caseb4dm755) | walkthrough | Digital Forensics Case B4DM755 | easy | No | No |
| [`valleype`](https://tryhackme.com/r/room/valleype) | challenge | Valley | easy | No | No |
| [`capture`](https://tryhackme.com/r/room/capture) | challenge | Capture! | easy | No | No |
| [`introtodockerk8pdqk`](https://tryhackme.com/r/room/introtodockerk8pdqk) | walkthrough | Intro to Docker | easy | No | No |
| [`opacity`](https://tryhackme.com/r/room/opacity) | challenge | Opacity | easy | No | No |
| [`sdlc`](https://tryhackme.com/r/room/sdlc) | walkthrough | SDLC | easy | No | No |
| [`disgruntled`](https://tryhackme.com/r/room/disgruntled) | challenge | Disgruntled | easy | Yes | No |
| [`outlookntlmleak`](https://tryhackme.com/r/room/outlookntlmleak) | walkthrough | Outlook NTLM Leak | easy | No | No |
| [`lookback`](https://tryhackme.com/r/room/lookback) | challenge | Lookback | easy | No | No |
| [`bugged`](https://tryhackme.com/r/room/bugged) | challenge | Bugged | easy | No | No |
| [`introductiontocloudsecurityc6`](https://tryhackme.com/r/room/introductiontocloudsecurityc6) | walkthrough | Intro to Cloud Security | easy | Yes | No |
| [`dependencymanagement`](https://tryhackme.com/r/room/dependencymanagement) | walkthrough | Dependency Management | easy | No | No |
| [`md2pdf`](https://tryhackme.com/r/room/md2pdf) | challenge | MD2PDF | easy | No | No |
| [`introtopipelineautomation`](https://tryhackme.com/r/room/introtopipelineautomation) | walkthrough | Intro to Pipeline Automation | easy | No | No |
| [`takeover`](https://tryhackme.com/r/room/takeover) | challenge | TakeOver | easy | No | No |
| [`adventofcyber4`](https://tryhackme.com/r/room/adventofcyber4) | walkthrough | Advent of Cyber 2022 | easy | No | No |
| [`introtocontainerisation`](https://tryhackme.com/r/room/introtocontainerisation) | walkthrough | Intro to Containerisation | easy | No | No |
| [`securityprinciples`](https://tryhackme.com/r/room/securityprinciples) | walkthrough | Security Principles | easy | Yes | No |
| [`neighbour`](https://tryhackme.com/r/room/neighbour) | challenge | Neighbour | easy | No | No |
| [`osqueryf8`](https://tryhackme.com/r/room/osqueryf8) | walkthrough | Osquery: The Basics | easy | Yes | No |
| [`trafficanalysisessentials`](https://tryhackme.com/r/room/trafficanalysisessentials) | walkthrough | Traffic Analysis Essentials | easy | Yes | No |
| [`splunk101`](https://tryhackme.com/r/room/splunk101) | walkthrough | Splunk: The Basics | easy | Yes | No |
| [`introtosiem`](https://tryhackme.com/r/room/introtosiem) | walkthrough | Introduction to SIEM | easy | Yes | No |
| [`epoch`](https://tryhackme.com/r/room/epoch) | challenge | Epoch | easy | No | No |
| [`printnightmarec2bn7l`](https://tryhackme.com/r/room/printnightmarec2bn7l) | challenge | PrintNightmare, again! | easy | No | No |
| [`introtoendpointsecurity`](https://tryhackme.com/r/room/introtoendpointsecurity) | walkthrough | Intro to Endpoint Security | easy | Yes | No |
| [`introductoryroomdfirmodule`](https://tryhackme.com/r/room/introductoryroomdfirmodule) | walkthrough | DFIR: An Introduction | easy | Yes | No |
| [`surfer`](https://tryhackme.com/r/room/surfer) | challenge | Surfer | easy | No | No |
| [`cyberthreatintel`](https://tryhackme.com/r/room/cyberthreatintel) | walkthrough | Intro to Cyber Threat Intel | easy | Yes | No |
| [`diamondmodelrmuwwg42`](https://tryhackme.com/r/room/diamondmodelrmuwwg42) | walkthrough | Diamond Model | easy | Yes | No |
| [`corridor`](https://tryhackme.com/r/room/corridor) | challenge | Corridor | easy | No | No |
| [`unifiedkillchain`](https://tryhackme.com/r/room/unifiedkillchain) | walkthrough | Unified Kill Chain | easy | Yes | No |
| [`microsoftwindowshardening`](https://tryhackme.com/r/room/microsoftwindowshardening) | walkthrough | Microsoft Windows Hardening | easy | Yes | No |
| [`intermediatenmap`](https://tryhackme.com/r/room/intermediatenmap) | challenge | Intermediate Nmap | easy | No | No |
| [`cyberkillchainzmt`](https://tryhackme.com/r/room/cyberkillchainzmt) | walkthrough | Cyber Kill Chain  | easy | Yes | No |
| [`windowsapi`](https://tryhackme.com/r/room/windowsapi) | walkthrough | Introduction to Windows API | easy | No | No |
| [`b3dr0ck`](https://tryhackme.com/r/room/b3dr0ck) | challenge | b3dr0ck | easy | No | No |
| [`winadbasics`](https://tryhackme.com/r/room/winadbasics) | walkthrough | Active Directory Basics | easy | Yes | No |
| [`confidential`](https://tryhackme.com/r/room/confidential) | challenge | Confidential | easy | No | No |
| [`enumerationpe`](https://tryhackme.com/r/room/enumerationpe) | walkthrough | Enumeration | easy | Yes | No |
| [`hackervshacker`](https://tryhackme.com/r/room/hackervshacker) | challenge | Hacker vs. Hacker | easy | No | No |
| [`agentt`](https://tryhackme.com/r/room/agentt) | challenge | Agent T | easy | No | No |
| [`threatinteltools`](https://tryhackme.com/r/room/threatinteltools) | walkthrough | Threat Intelligence Tools | easy | Yes | No |
| [`introtoav`](https://tryhackme.com/r/room/introtoav) | walkthrough | Introduction to Antivirus | easy | No | No |
| [`wiresharkpacketoperations`](https://tryhackme.com/r/room/wiresharkpacketoperations) | walkthrough | Wireshark: Packet Operations | easy | Yes | No |
| [`committed`](https://tryhackme.com/r/room/committed) | challenge | Committed | easy | No | No |
| [`wiresharkthebasics`](https://tryhackme.com/r/room/wiresharkthebasics) | walkthrough | Wireshark: The Basics | easy | Yes | No |
| [`cve202226134`](https://tryhackme.com/r/room/cve202226134) | walkthrough | Atlassian CVE-2022-26134 | easy | No | No |
| [`mrphisher`](https://tryhackme.com/r/room/mrphisher) | challenge | Mr. Phisher | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/mrphisher/README.md) |
| [`cyberheroes`](https://tryhackme.com/r/room/cyberheroes) | challenge | CyberHeroes | easy | No | No |
| [`networkminer`](https://tryhackme.com/r/room/networkminer) | walkthrough | NetworkMiner | easy | Yes | No |
| [`digdug`](https://tryhackme.com/r/room/digdug) | challenge | Dig Dug | easy | No | No |
| [`cve202226923`](https://tryhackme.com/r/room/cve202226923) | walkthrough | CVE-2022-26923 | easy | No | No |
| [`securityoperations`](https://tryhackme.com/r/room/securityoperations) | walkthrough | Security Operations | easy | Yes | No |
| [`layer2`](https://tryhackme.com/r/room/layer2) | walkthrough | L2 MAC Flooding & ARP Spoofing | easy | No | No |
| [`intronetworksecurity`](https://tryhackme.com/r/room/intronetworksecurity) | walkthrough | Network Security | easy | Yes | No |
| [`introwebapplicationsecurity`](https://tryhackme.com/r/room/introwebapplicationsecurity) | walkthrough | Web Application Security | easy | Yes | No |
| [`techsupp0rt1`](https://tryhackme.com/r/room/techsupp0rt1) | challenge | Tech_Supp0rt: 1 | easy | No | No |
| [`0x41haz`](https://tryhackme.com/r/room/0x41haz) | challenge | 0x41haz | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/0x41haz/README.md) |
| [`operatingsystemsecurity`](https://tryhackme.com/r/room/operatingsystemsecurity) | walkthrough | Operating System Security | easy | Yes | No |
| [`introdigitalforensics`](https://tryhackme.com/r/room/introdigitalforensics) | walkthrough | Intro to Digital Forensics | easy | Yes | No |
| [`flatline`](https://tryhackme.com/r/room/flatline) | challenge | Flatline | easy | No | No |
| [`insekube`](https://tryhackme.com/r/room/insekube) | walkthrough | Insekube | easy | No | No |
| [`jrsecanalystintrouxo`](https://tryhackme.com/r/room/jrsecanalystintrouxo) | walkthrough | Junior Security Analyst Intro | easy | Yes | No |
| [`plottedtms`](https://tryhackme.com/r/room/plottedtms) | challenge | Plotted-TMS | easy | No | No |
| [`redteamengagements`](https://tryhackme.com/r/room/redteamengagements) | walkthrough | Red Team Engagements | easy | Yes | No |
| [`gallery666`](https://tryhackme.com/r/room/gallery666) | challenge | Gallery | easy | No | No |
| [`bruteforceheroes`](https://tryhackme.com/r/room/bruteforceheroes) | walkthrough | Brute Force Heroes | easy | No | No |
| [`redteamfundamentals`](https://tryhackme.com/r/room/redteamfundamentals) | walkthrough | Red Team Fundamentals | easy | Yes | No |
| [`dearqa`](https://tryhackme.com/r/room/dearqa) | challenge | Dear QA | easy | No | No |
| [`pyramidofpainax`](https://tryhackme.com/r/room/pyramidofpainax) | walkthrough | Pyramid Of Pain  | easy | Yes | No |
| [`thelayoftheland`](https://tryhackme.com/r/room/thelayoftheland) | walkthrough | The Lay of the Land | easy | Yes | No |
| [`commonattacks`](https://tryhackme.com/r/room/commonattacks) | walkthrough | Common Attacks | easy | Yes | No |
| [`sqlmap`](https://tryhackme.com/r/room/sqlmap) | walkthrough | SQLMAP | easy | No | No |
| [`androidmalwareanalysis`](https://tryhackme.com/r/room/androidmalwareanalysis) | walkthrough | Android Malware Analysis  | easy | No | No |
| [`phishingemails1tryoe`](https://tryhackme.com/r/room/phishingemails1tryoe) | walkthrough | Phishing Analysis Fundamentals | easy | Yes | No |
| [`phishingemails2rytmuv`](https://tryhackme.com/r/room/phishingemails2rytmuv) | walkthrough | Phishing Emails in Action  | easy | Yes | No |
| [`phishingemails3tryoe`](https://tryhackme.com/r/room/phishingemails3tryoe) | walkthrough | Phishing Analysis Tools | easy | Yes | No |
| [`phishingemails4gkxh`](https://tryhackme.com/r/room/phishingemails4gkxh) | walkthrough | Phishing Prevention | easy | Yes | No |
| [`phishingemails5fgjlzxc`](https://tryhackme.com/r/room/phishingemails5fgjlzxc) | challenge | The Greenholt Phish | easy | Yes | No |
| [`adventofcyber3`](https://tryhackme.com/r/room/adventofcyber3) | walkthrough | Advent of Cyber 3 (2021) | easy | No | No |
| [`redteamrecon`](https://tryhackme.com/r/room/redteamrecon) | walkthrough | Red Team Recon | easy | Yes | No |
| [`dejavu`](https://tryhackme.com/r/room/dejavu) | walkthrough | Deja Vu | easy | No | No |
| [`ide`](https://tryhackme.com/r/room/ide) | challenge | IDE | easy | No | No |
| [`netsecchallenge`](https://tryhackme.com/r/room/netsecchallenge) | challenge | Net Sec Challenge | easy | Yes | No |
| [`protocolsandservers`](https://tryhackme.com/r/room/protocolsandservers) | walkthrough | Protocols and Servers | easy | Yes | No |
| [`nmap02`](https://tryhackme.com/r/room/nmap02) | walkthrough | Nmap Basic Port Scans | easy | Yes | No |
| [`activerecon`](https://tryhackme.com/r/room/activerecon) | walkthrough | Active Reconnaissance | easy | Yes | No |
| [`passiverecon`](https://tryhackme.com/r/room/passiverecon) | walkthrough | Passive Reconnaissance | easy | Yes | No |
| [`jason`](https://tryhackme.com/r/room/jason) | challenge | Jax sucks alot............. | easy | No | No |
| [`xss`](https://tryhackme.com/r/room/xss) | walkthrough | Intro to Cross-site Scripting | easy | Yes | No |
| [`idor`](https://tryhackme.com/r/room/idor) | walkthrough | IDOR | easy | Yes | No |
| [`oscommandinjection`](https://tryhackme.com/r/room/oscommandinjection) | walkthrough | Command Injection | easy | Yes | No |
| [`contentdiscovery`](https://tryhackme.com/r/room/contentdiscovery) | walkthrough | Content Discovery | easy | Yes | No |
| [`atlas`](https://tryhackme.com/r/room/atlas) | walkthrough | Atlas | easy | No | No |
| [`meterpreter`](https://tryhackme.com/r/room/meterpreter) | walkthrough | Metasploit: Meterpreter | easy | Yes | No |
| [`metasploitintro`](https://tryhackme.com/r/room/metasploitintro) | walkthrough | Metasploit: Introduction  | easy | Yes | No |
| [`metasploitexploitation`](https://tryhackme.com/r/room/metasploitexploitation) | walkthrough | Metasploit: Exploitation | easy | Yes | No |
| [`vulnerabilitycapstone`](https://tryhackme.com/r/room/vulnerabilitycapstone) | challenge | Vulnerability Capstone | easy | Yes | No |
| [`exploitingavulnerabilityv2`](https://tryhackme.com/r/room/exploitingavulnerabilityv2) | walkthrough | Exploit Vulnerabilities | easy | Yes | No |
| [`vulnerabilities101`](https://tryhackme.com/r/room/vulnerabilities101) | walkthrough | Vulnerabilities 101 | easy | Yes | No |
| [`pentestingfundamentals`](https://tryhackme.com/r/room/pentestingfundamentals) | walkthrough | Pentesting Fundamentals | easy | Yes | No |
| [`subdomainenumeration`](https://tryhackme.com/r/room/subdomainenumeration) | walkthrough | Subdomain Enumeration | easy | Yes | No |
| [`wordpresscve202129447`](https://tryhackme.com/r/room/wordpresscve202129447) | challenge | Wordpress: CVE-2021-29447 | easy | No | No |
| [`ssrfqi`](https://tryhackme.com/r/room/ssrfqi) | walkthrough | Intro to SSRF | easy | Yes | No |
| [`introtopwntools`](https://tryhackme.com/r/room/introtopwntools) | walkthrough | Intro To Pwntools | easy | No | No |
| [`authenticationbypass`](https://tryhackme.com/r/room/authenticationbypass) | walkthrough | Authentication Bypass | easy | Yes | No |
| [`walkinganapplication`](https://tryhackme.com/r/room/walkinganapplication) | walkthrough | Walking An Application | easy | Yes | No |
| [`pythonbasics`](https://tryhackme.com/r/room/pythonbasics) | walkthrough | Python Basics | easy | Yes | No |
| [`pythonforcybersecurity`](https://tryhackme.com/r/room/pythonforcybersecurity) | walkthrough | Python for Pentesters | easy | Yes | No |
| [`mma`](https://tryhackme.com/r/room/mma) | walkthrough | Mobile Malware Analysis | easy | No | No |
| [`ffuf`](https://tryhackme.com/r/room/ffuf) | walkthrough | ffuf | easy | No | No |
| [`couch`](https://tryhackme.com/r/room/couch) | challenge | Couch | easy | No | No |
| [`juicydetails`](https://tryhackme.com/r/room/juicydetails) | challenge | Juicy Details | easy | No | No |
| [`mustacchio`](https://tryhackme.com/r/room/mustacchio) | challenge | Mustacchio | easy | No | No |
| [`catpictures`](https://tryhackme.com/r/room/catpictures) | challenge | Cat Pictures | easy | No | No |
| [`beginnerpathintro`](https://tryhackme.com/r/room/beginnerpathintro) | walkthrough | Learning Cyber Security | easy | Yes | No |
| [`btautopsye0`](https://tryhackme.com/r/room/btautopsye0) | walkthrough | Autopsy | easy | Yes | No |
| [`vulnnetroasted`](https://tryhackme.com/r/room/vulnnetroasted) | challenge | VulnNet: Roasted | easy | No | No |
| [`httpindetail`](https://tryhackme.com/r/room/httpindetail) | walkthrough | HTTP in Detail | easy | Yes | No |
| [`puttingitalltogether`](https://tryhackme.com/r/room/puttingitalltogether) | walkthrough | Putting it all together | easy | Yes | No |
| [`dnsindetail`](https://tryhackme.com/r/room/dnsindetail) | walkthrough | DNS in Detail | easy | Yes | No |
| [`vulnnetinternal`](https://tryhackme.com/r/room/vulnnetinternal) | challenge | VulnNet: Internal | easy | No | No |
| [`webenumerationv2`](https://tryhackme.com/r/room/webenumerationv2) | walkthrough | Web Enumeration | easy | No | No |
| [`sakura`](https://tryhackme.com/r/room/sakura) | challenge | Sakura Room | easy | No | No |
| [`memoryforensics`](https://tryhackme.com/r/room/memoryforensics) | challenge | Memory Forensics | easy | No | No |
| [`glitch`](https://tryhackme.com/r/room/glitch) | challenge | GLITCH | easy | No | No |
| [`howwebsiteswork`](https://tryhackme.com/r/room/howwebsiteswork) | walkthrough | How Websites Work | easy | Yes | No |
| [`vulnnetnode`](https://tryhackme.com/r/room/vulnnetnode) | challenge | VulnNet: Node | easy | No | No |
| [`openvas`](https://tryhackme.com/r/room/openvas) | walkthrough | OpenVAS  | easy | Yes | No |
| [`h4cked`](https://tryhackme.com/r/room/h4cked) | challenge | h4cked | easy | No | No |
| [`badbyte`](https://tryhackme.com/r/room/badbyte) | walkthrough | Badbyte | easy | No | No |
| [`dnsmanipulation`](https://tryhackme.com/r/room/dnsmanipulation) | walkthrough | DNS Manipulation | easy | No | No |
| [`teamcw`](https://tryhackme.com/r/room/teamcw) | challenge | Team | easy | No | No |
| [`linuxbackdoors`](https://tryhackme.com/r/room/linuxbackdoors) | walkthrough | Linux Backdoors | easy | No | No |
| [`jpgchat`](https://tryhackme.com/r/room/jpgchat) | challenge | JPGChat | easy | No | No |
| [`cryptographyfordummies`](https://tryhackme.com/r/room/cryptographyfordummies) | walkthrough | Cryptography for Dummies | easy | No | No |
| [`magician`](https://tryhackme.com/r/room/magician) | challenge | magician | easy | No | No |
| [`linuxmodules`](https://tryhackme.com/r/room/linuxmodules) | walkthrough | Linux Modules | easy | No | No |
| [`archangel`](https://tryhackme.com/r/room/archangel) | challenge | Archangel | easy | No | No |
| [`bashscripting`](https://tryhackme.com/r/room/bashscripting) | walkthrough | Bash Scripting  | easy | No | No |
| [`sqlilab`](https://tryhackme.com/r/room/sqlilab) | walkthrough | SQL Injection Lab | easy | No | No |
| [`cyborgt8`](https://tryhackme.com/r/room/cyborgt8) | challenge | Cyborg | easy | No | No |
| [`btsysinternalssg`](https://tryhackme.com/r/room/btsysinternalssg) | walkthrough | Sysinternals | easy | Yes | No |
| [`sysmon`](https://tryhackme.com/r/room/sysmon) | walkthrough | Sysmon | easy | Yes | No |
| [`johntheripperbasics`](https://tryhackme.com/r/room/johntheripperbasics) | walkthrough | John the Ripper: The Basics | easy | Yes | No |
| [`btwindowsinternals`](https://tryhackme.com/r/room/btwindowsinternals) | walkthrough | Core Windows Processes | easy | Yes | No |
| [`chocolatefactory`](https://tryhackme.com/r/room/chocolatefactory) | challenge | Chocolate Factory | easy | No | No |
| [`hackermethodology`](https://tryhackme.com/r/room/hackermethodology) | walkthrough | The Hacker Methodology | easy | No | No |
| [`rustscan`](https://tryhackme.com/r/room/rustscan) | walkthrough | RustScan | easy | No | No |
| [`colddboxeasy`](https://tryhackme.com/r/room/colddboxeasy) | challenge | ColddBox: Easy | easy | No | No |
| [`flask`](https://tryhackme.com/r/room/flask) | walkthrough | Introduction to Flask | easy | No | No |
| [`howtousetryhackme`](https://tryhackme.com/r/room/howtousetryhackme) | walkthrough | How to use TryHackMe | easy | No | No |
| [`owaspmutillidae`](https://tryhackme.com/r/room/owaspmutillidae) | walkthrough | OWASP Mutillidae II | easy | No | No |
| [`adventofcyber2`](https://tryhackme.com/r/room/adventofcyber2) | walkthrough | Advent of Cyber 2 [2020] | easy | No | No |
| [`learncyberin25days`](https://tryhackme.com/r/room/learncyberin25days) | walkthrough | 25 Days of Cyber Security | easy | No | No |
| [`searchlightosint`](https://tryhackme.com/r/room/searchlightosint) | challenge | Searchlight - IMINT | easy | No | No |
| [`linuxstrengthtraining`](https://tryhackme.com/r/room/linuxstrengthtraining) | walkthrough | Linux Strength Training | easy | No | No |
| [`allinonemj`](https://tryhackme.com/r/room/allinonemj) | challenge | All in One | easy | No | No |
| [`furthernmap`](https://tryhackme.com/r/room/furthernmap) | walkthrough | Nmap | easy | Yes | No |
| [`yara`](https://tryhackme.com/r/room/yara) | walkthrough | Yara | easy | Yes | No |
| [`chillhack`](https://tryhackme.com/r/room/chillhack) | challenge | Chill Hack | easy | No | No |
| [`hardeningbasicspart2`](https://tryhackme.com/r/room/hardeningbasicspart2) | walkthrough | Hardening Basics Part 2 | easy | No | No |
| [`hardeningbasicspart1`](https://tryhackme.com/r/room/hardeningbasicspart1) | walkthrough | Hardening Basics Part 1 | easy | No | No |
| [`attackingics1`](https://tryhackme.com/r/room/attackingics1) | walkthrough | Attacking ICS Plant #1 | easy | No | No |
| [`lle`](https://tryhackme.com/r/room/lle) | walkthrough | Linux: Local Enumeration | easy | No | No |
| [`startup`](https://tryhackme.com/r/room/startup) | challenge | Startup | easy | No | No |
| [`bruteit`](https://tryhackme.com/r/room/bruteit) | challenge | Brute It | easy | No | No |
| [`wireshark`](https://tryhackme.com/r/room/wireshark) | walkthrough | Wireshark 101 | easy | Yes | No |
| [`nislinuxone`](https://tryhackme.com/r/room/nislinuxone) | walkthrough | NIS - Linux Part I | easy | No | No |
| [`introtoshells`](https://tryhackme.com/r/room/introtoshells) | walkthrough | What the Shell? | easy | Yes | No |
| [`intropocscripting`](https://tryhackme.com/r/room/intropocscripting) | walkthrough | Intro PoC Scripting | easy | No | No |
| [`physicalsecurityintro`](https://tryhackme.com/r/room/physicalsecurityintro) | walkthrough | Physical Security Intro | easy | No | No |
| [`psychobreak`](https://tryhackme.com/r/room/psychobreak) | walkthrough | Psycho Break | easy | No | No |
| [`res`](https://tryhackme.com/r/room/res) | challenge | Res | easy | No | No |
| [`printerhacking101`](https://tryhackme.com/r/room/printerhacking101) | walkthrough | Printer Hacking 101 | easy | No | No |
| [`gettingstarted`](https://tryhackme.com/r/room/gettingstarted) | walkthrough | Getting Started | easy | No | No |
| [`startingoutincybersec`](https://tryhackme.com/r/room/startingoutincybersec) | walkthrough | Starting Out In Cyber Sec | easy | Yes | No |
| [`iosforensics`](https://tryhackme.com/r/room/iosforensics) | walkthrough | iOS Forensics | easy | No | No |
| [`rust`](https://tryhackme.com/r/room/rust) | walkthrough | Learn Rust | easy | No | No |
| [`networkservices2`](https://tryhackme.com/r/room/networkservices2) | walkthrough | Network Services 2 | easy | Yes | No |
| [`poster`](https://tryhackme.com/r/room/poster) | challenge | Poster | easy | No | No |
| [`rrootme`](https://tryhackme.com/r/room/rrootme) | challenge | RootMe | easy | No | No |
| [`uploadvulns`](https://tryhackme.com/r/room/uploadvulns) | walkthrough | Upload Vulnerabilities | easy | Yes | No |
| [`gamingserver`](https://tryhackme.com/r/room/gamingserver) | challenge | GamingServer | easy | No | No |
| [`kiba`](https://tryhackme.com/r/room/kiba) | challenge | kiba | easy | No | No |
| [`owaspjuiceshop`](https://tryhackme.com/r/room/owaspjuiceshop) | walkthrough | OWASP Juice Shop | easy | Yes | No |
| [`overpass2hacked`](https://tryhackme.com/r/room/overpass2hacked) | walkthrough | Overpass 2 - Hacked | easy | Yes | No |
| [`bolt`](https://tryhackme.com/r/room/bolt) | walkthrough | Bolt | easy | No | No |
| [`iotintro`](https://tryhackme.com/r/room/iotintro) | walkthrough | Intro to IoT Pentesting | easy | No | No |
| [`malresearching`](https://tryhackme.com/r/room/malresearching) | walkthrough | MAL: Researching | easy | No | No |
| [`easypeasyctf`](https://tryhackme.com/r/room/easypeasyctf) | challenge | Easy Peasy | easy | No | No |
| [`cowboyhacker`](https://tryhackme.com/r/room/cowboyhacker) | challenge | Bounty Hacker | easy | No | No |
| [`smaggrotto`](https://tryhackme.com/r/room/smaggrotto) | challenge | Smag Grotto | easy | No | No |
| [`brooklynninenine`](https://tryhackme.com/r/room/brooklynninenine) | challenge | Brooklyn Nine Nine | easy | No | No |
| [`overpass`](https://tryhackme.com/r/room/overpass) | challenge | Overpass | easy | No | No |
| [`attackerkb`](https://tryhackme.com/r/room/attackerkb) | walkthrough | AttackerKB | easy | No | No |
| [`source`](https://tryhackme.com/r/room/source) | challenge | Source | easy | No | No |
| [`rpnessusredux`](https://tryhackme.com/r/room/rpnessusredux) | walkthrough | Nessus | easy | Yes | No |
| [`attackingkerberos`](https://tryhackme.com/r/room/attackingkerberos) | walkthrough | Attacking Kerberos | easy | Yes | No |
| [`breakoutthecage1`](https://tryhackme.com/r/room/breakoutthecage1) | challenge | Break Out The Cage | easy | No | No |
| [`hello`](https://tryhackme.com/r/room/hello) | walkthrough | Welcome | easy | No | No |
| [`tutorial`](https://tryhackme.com/r/room/tutorial) | walkthrough | Tutorial | easy | Yes | No |
| [`corp`](https://tryhackme.com/r/room/corp) | walkthrough | Corp | easy | No | No |
| [`eritsecurusi`](https://tryhackme.com/r/room/eritsecurusi) | walkthrough | Erit Securus I | easy | No | No |
| [`django`](https://tryhackme.com/r/room/django) | walkthrough | Introduction to Django | easy | No | No |
| [`postexploit`](https://tryhackme.com/r/room/postexploit) | walkthrough | Post-Exploitation Basics | easy | No | No |
| [`lianyu`](https://tryhackme.com/r/room/lianyu) | challenge | Lian_Yu | easy | No | No |
| [`anthem`](https://tryhackme.com/r/room/anthem) | challenge | Anthem | easy | No | No |
| [`kothfoodctf`](https://tryhackme.com/r/room/kothfoodctf) | challenge | KoTH Food CTF | easy | No | No |
| [`networkservices`](https://tryhackme.com/r/room/networkservices) | walkthrough | Network Services | easy | Yes | No |
| [`learnowaspzap`](https://tryhackme.com/r/room/learnowaspzap) | walkthrough | Introduction to OWASP ZAP | easy | No | No |
| [`powershell`](https://tryhackme.com/r/room/powershell) | walkthrough | Hacking with PowerShell | easy | No | No |
| [`skynet`](https://tryhackme.com/r/room/skynet) | challenge | Skynet | easy | Yes | No |
| [`kenobi`](https://tryhackme.com/r/room/kenobi) | walkthrough | Kenobi | easy | Yes | No |
| [`blaster`](https://tryhackme.com/r/room/blaster) | walkthrough | Blaster | easy | No | No |
| [`malstrings`](https://tryhackme.com/r/room/malstrings) | walkthrough | MAL: Strings | easy | Yes | No |
| [`picklerick`](https://tryhackme.com/r/room/picklerick) | challenge | Pickle Rick | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/picklerick/README.md) |
| [`tonythetiger`](https://tryhackme.com/r/room/tonythetiger) | challenge | Tony the Tiger | easy | No | No |
| [`yearoftherabbit`](https://tryhackme.com/r/room/yearoftherabbit) | challenge | Year of the Rabbit | easy | No | No |
| [`ctf`](https://tryhackme.com/r/room/ctf) | challenge | Fowsniff CTF | easy | No | No |
| [`malremnuxv2`](https://tryhackme.com/r/room/malremnuxv2) | walkthrough | MAL: REMnux - The Redux | easy | Yes | No |
| [`steelmountain`](https://tryhackme.com/r/room/steelmountain) | walkthrough | Steel Mountain | easy | Yes | No |
| [`googledorking`](https://tryhackme.com/r/room/googledorking) | walkthrough | Google Dorking | easy | Yes | No |
| [`introtoresearch`](https://tryhackme.com/r/room/introtoresearch) | walkthrough | Introductory Researching | easy | Yes | No |
| [`tomghost`](https://tryhackme.com/r/room/tomghost) | challenge | tomghost | easy | No | No |
| [`introtonetworking`](https://tryhackme.com/r/room/introtonetworking) | walkthrough | Introductory Networking | easy | Yes | No |
| [`jackofalltrades`](https://tryhackme.com/r/room/jackofalltrades) | challenge | Jack-of-All-Trades | easy | No | No |
| [`malmalintroductory`](https://tryhackme.com/r/room/malmalintroductory) | walkthrough | MAL: Malware Introductory | easy | Yes | No |
| [`vulnversity`](https://tryhackme.com/r/room/vulnversity) | walkthrough | Vulnversity | easy | Yes | No |
| [`thecodcaper`](https://tryhackme.com/r/room/thecodcaper) | walkthrough | The Cod Caper | easy | No | No |
| [`commonlinuxprivesc`](https://tryhackme.com/r/room/commonlinuxprivesc) | walkthrough | Common Linux Privesc | easy | Yes | No |
| [`hydra`](https://tryhackme.com/r/room/hydra) | walkthrough | Hydra | easy | Yes | No |
| [`phishinghiddeneye`](https://tryhackme.com/r/room/phishinghiddeneye) | walkthrough | Phishing: HiddenEye | easy | No | No |
| [`kali`](https://tryhackme.com/r/room/kali) | walkthrough | Kali Machine | easy | No | No |
| [`rppsempire`](https://tryhackme.com/r/room/rppsempire) | walkthrough | Empire | easy | No | No |
| [`jupyter101`](https://tryhackme.com/r/room/jupyter101) | walkthrough | Jupyter 101 | easy | No | No |
| [`geolocatingimages`](https://tryhackme.com/r/room/geolocatingimages) | walkthrough | Geolocating Images | easy | No | No |
| [`shodan`](https://tryhackme.com/r/room/shodan) | walkthrough | Shodan.io | easy | No | No |
| [`torforbeginners`](https://tryhackme.com/r/room/torforbeginners) | walkthrough | Tor | easy | No | No |
| [`openvpn`](https://tryhackme.com/r/room/openvpn) | walkthrough | OpenVPN | easy | Yes | No |
| [`gamezone`](https://tryhackme.com/r/room/gamezone) | walkthrough | Game Zone | easy | Yes | No |
| [`rptmux`](https://tryhackme.com/r/room/rptmux) | walkthrough | tmux | easy | No | No |
| [`dvwa`](https://tryhackme.com/r/room/dvwa) | walkthrough | DVWA | easy | Yes | No |
| [`webgoat`](https://tryhackme.com/r/room/webgoat) | walkthrough | WebGOAT | easy | No | No |
| [`wifihacking101`](https://tryhackme.com/r/room/wifihacking101) | walkthrough | Wifi Hacking 101 | easy | No | No |
| [`avengers`](https://tryhackme.com/r/room/avengers) | walkthrough | Avengers Blog | easy | No | No |
| [`madness`](https://tryhackme.com/r/room/madness) | challenge | Madness | easy | No | No |
| [`25daysofchristmas`](https://tryhackme.com/r/room/25daysofchristmas) | walkthrough | Advent of Cyber 1 [2019] | easy | No | No |
| [`ice`](https://tryhackme.com/r/room/ice) | walkthrough | Ice | easy | No | No |
| [`blue`](https://tryhackme.com/r/room/blue) | walkthrough | Blue | easy | Yes | No |
| [`ctfcollectionvol1`](https://tryhackme.com/r/room/ctfcollectionvol1) | challenge | CTF collection Vol.1 | easy | No | No |
| [`lazyadmin`](https://tryhackme.com/r/room/lazyadmin) | challenge | LazyAdmin | easy | No | No |
| [`blueprint`](https://tryhackme.com/r/room/blueprint) | challenge | Blueprint | easy | No | No |
| [`reverselfiles`](https://tryhackme.com/r/room/reverselfiles) | challenge | Reversing ELF | easy | No | No |
| [`ninjaskills`](https://tryhackme.com/r/room/ninjaskills) | challenge | Ninja Skills | easy | No | No |
| [`toolboxvim`](https://tryhackme.com/r/room/toolboxvim) | walkthrough | Toolbox: Vim  | easy | No | No |
| [`alfred`](https://tryhackme.com/r/room/alfred) | walkthrough | Alfred | easy | Yes | No |
| [`agentsudoctf`](https://tryhackme.com/r/room/agentsudoctf) | challenge | Agent Sudo | easy | No | No |
| [`wgelctf`](https://tryhackme.com/r/room/wgelctf) | challenge | Wgel CTF | easy | No | No |
| [`bebop`](https://tryhackme.com/r/room/bebop) | walkthrough | Bebop | easy | No | No |
| [`bof1`](https://tryhackme.com/r/room/bof1) | walkthrough | Buffer Overflows | easy | No | No |
| [`bsidesgtdav`](https://tryhackme.com/r/room/bsidesgtdav) | challenge | Dav | easy | No | No |
| [`bsidesgtlibrary`](https://tryhackme.com/r/room/bsidesgtlibrary) | challenge | Library | easy | No | No |
| [`bsidesgtthompson`](https://tryhackme.com/r/room/bsidesgtthompson) | challenge | Thompson | easy | No | No |
| [`easyctf`](https://tryhackme.com/r/room/easyctf) | challenge | Simple CTF | easy | No | No |
| [`bsidesgtanonforce`](https://tryhackme.com/r/room/bsidesgtanonforce) | challenge | Anonforce | easy | No | No |
| [`basicpentestingjt`](https://tryhackme.com/r/room/basicpentestingjt) | challenge | Basic Pentesting | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/basicpentestingjt/README.md) |
| [`ignite`](https://tryhackme.com/r/room/ignite) | challenge | Ignite | easy | No | No |
| [`c4ptur3th3fl4g`](https://tryhackme.com/r/room/c4ptur3th3fl4g) | challenge | c4ptur3-th3-fl4g | easy | No | No |
| [`ohsint`](https://tryhackme.com/r/room/ohsint) | challenge | OhSINT | easy | No | No |
| [`toolsrus`](https://tryhackme.com/r/room/toolsrus) | challenge | ToolsRus | easy | No | No |
| [`investigatingwindows`](https://tryhackme.com/r/room/investigatingwindows) | challenge | Investigating Windows | easy | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/investigatingwindows/README.md) |
| [`heartbleed`](https://tryhackme.com/r/room/heartbleed) | challenge | HeartBleed | easy | No | No |
| [`crackthehash`](https://tryhackme.com/r/room/crackthehash) | challenge | Crack the hash | easy | No | No |
| [`offensivesecurityintrokKx12`](https://tryhackme.com/r/room/offensivesecurityintrokKx12) | walkthrough | Offensive Security Intro | easy | No | No |

</details>

<details>
<summary><b>🟡 Medium Rooms (619 rooms)</b> — Click to expand / collapse</summary>

| Code | Type | Title | Difficulty | Did I Complete the Room? | Do I Have the Writeup? |
| :--- | :--- | :--- | :--- | :---: | :---: |
| [`opensshcve2026123158`](https://tryhackme.com/r/room/opensshcve2026123158) | walkthrough | OpenSSH: CVE-2026-123158 | medium | No | No |
| [`drupalcve2026118539`](https://tryhackme.com/r/room/drupalcve2026118539) | walkthrough | Drupal Commerce: CVE-2026-118539 | medium | No | No |
| [`detectinglsasecretsdumping`](https://tryhackme.com/r/room/detectinglsasecretsdumping) | walkthrough | Detecting LSA Secrets Dumping | medium | No | No |
| [`attackinglegacywifi`](https://tryhackme.com/r/room/attackinglegacywifi) | walkthrough | Attacking Legacy Wi-Fi | medium | No | No |
| [`detectingntdsdatabasedumping`](https://tryhackme.com/r/room/detectingntdsdatabasedumping) | walkthrough | Detecting NTDS Database Dumping | medium | No | No |
| [`detectingsamhivedumping`](https://tryhackme.com/r/room/detectingsamhivedumping) | walkthrough | Detecting SAM Hive Dumping | medium | No | No |
| [`criticalcondition`](https://tryhackme.com/r/room/criticalcondition) | challenge | Critical Condition | medium | No | No |
| [`proxymeeting`](https://tryhackme.com/r/room/proxymeeting) | challenge | Proxy Meeting | medium | No | No |
| [`offthebrief`](https://tryhackme.com/r/room/offthebrief) | challenge | Off the Brief | medium | No | No |
| [`thetrustcascade`](https://tryhackme.com/r/room/thetrustcascade) | challenge | The Trust Cascade | medium | No | No |
| [`defendingagainstagentgoalhijack`](https://tryhackme.com/r/room/defendingagainstagentgoalhijack) | walkthrough | ASI01: Defending Against Agent Goal Hijack | medium | No | No |
| [`roguepipeline`](https://tryhackme.com/r/room/roguepipeline) | challenge | The Rogue Pipeline | medium | No | No |
| [`humanagenttrustexploitation`](https://tryhackme.com/r/room/humanagenttrustexploitation) | walkthrough | ASI09: Human-Agent Trust Exploitation | medium | No | No |
| [`agenticsupplychaincompromise`](https://tryhackme.com/r/room/agenticsupplychaincompromise) | walkthrough | ASI04: Agentic Supply Chain Compromise | medium | No | No |
| [`indirectinjectioninagenticsystems`](https://tryhackme.com/r/room/indirectinjectioninagenticsystems) | walkthrough | ASI01: Indirect Injection in Agentic Systems | medium | No | No |
| [`securingthetoolidentitylayer`](https://tryhackme.com/r/room/securingthetoolidentitylayer) | walkthrough | Securing the Tool and Identity Layer | medium | No | No |
| [`agenticincidentresponse`](https://tryhackme.com/r/room/agenticincidentresponse) | walkthrough | Agentic Incident Response | medium | No | No |
| [`cascadingagentfailures`](https://tryhackme.com/r/room/cascadingagentfailures) | walkthrough | ASI08: Cascading Agent Failures | medium | No | No |
| [`defendingthepersistencelayer`](https://tryhackme.com/r/room/defendingthepersistencelayer) | walkthrough | Defending the Persistence Layer | medium | No | No |
| [`rogueagents`](https://tryhackme.com/r/room/rogueagents) | walkthrough | ASI10: Rogue Agents | medium | No | No |
| [`agentgoalhijack`](https://tryhackme.com/r/room/agentgoalhijack) | walkthrough | ASI01: Agent Goal Hijack | medium | No | No |
| [`agenttoolmisuse`](https://tryhackme.com/r/room/agenttoolmisuse) | walkthrough | ASI02: Tool Misuse & Exploitation | medium | No | No |
| [`agentidentityprivilege`](https://tryhackme.com/r/room/agentidentityprivilege) | walkthrough | ASI03: Agent Identity & Privilege Abuse | medium | No | No |
| [`insecureinteragentcommunication`](https://tryhackme.com/r/room/insecureinteragentcommunication) | walkthrough | ASI07: Insecure Inter-Agent Communication | medium | No | No |
| [`agentcodeexecution`](https://tryhackme.com/r/room/agentcodeexecution) | walkthrough | ASI05: Unexpected Code Execution | medium | No | No |
| [`memorycontextpoisoning`](https://tryhackme.com/r/room/memorycontextpoisoning) | walkthrough | ASI06: Memory & Context Poisoning | medium | No | No |
| [`windowscredentials`](https://tryhackme.com/r/room/windowscredentials) | walkthrough | Windows Credentials | medium | No | No |
| [`externalremoteserviceswinir`](https://tryhackme.com/r/room/externalremoteserviceswinir) | walkthrough | Detecting External Remote Services | medium | No | No |
| [`brotlicve2026111497`](https://tryhackme.com/r/room/brotlicve2026111497) | walkthrough | Node2Shell: CVE-2026-111497 | medium | No | No |
| [`agenticsecuritymonitoring`](https://tryhackme.com/r/room/agenticsecuritymonitoring) | walkthrough | Agentic Security Monitoring | medium | No | No |
| [`accountmanipulationwinir`](https://tryhackme.com/r/room/accountmanipulationwinir) | walkthrough | Detecting Persistent Account Manipulation | medium | No | No |
| [`dayo`](https://tryhackme.com/r/room/dayo) | challenge | Day-O | medium | No | No |
| [`strangeunusualactivity`](https://tryhackme.com/r/room/strangeunusualactivity) | challenge | Strange & Unusual Activity | medium | No | No |
| [`thewaitingroom`](https://tryhackme.com/r/room/thewaitingroom) | challenge | The Waiting Room | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/thewaitingroom/README.md) |
| [`detectingwmipersistence`](https://tryhackme.com/r/room/detectingwmipersistence) | walkthrough | Detecting Persistent WMI Consumers | medium | No | No |
| [`detectingpersistentmaliciousservices`](https://tryhackme.com/r/room/detectingpersistentmaliciousservices) | walkthrough | Detecting Persistent Malicious Services | medium | No | No |
| [`detectingpersistentautostartrunkeys`](https://tryhackme.com/r/room/detectingpersistentautostartrunkeys) | walkthrough | Detecting Persistent AutoStart Run Keys | medium | No | No |
| [`thefinancetrail`](https://tryhackme.com/r/room/thefinancetrail) | challenge | The Finance Trail | medium | No | No |
| [`detectingpersistentscheduledtasks`](https://tryhackme.com/r/room/detectingpersistentscheduledtasks) | walkthrough | Detecting Persistent Scheduled Tasks | medium | No | No |
| [`livedetectionwithlokiandthor`](https://tryhackme.com/r/room/livedetectionwithlokiandthor) | walkthrough | Live Detection With LOKI and THOR | medium | No | No |
| [`attackingopenandwpa2psknetworks`](https://tryhackme.com/r/room/attackingopenandwpa2psknetworks) | walkthrough | Attacking Open and WPA2-PSK Networks | medium | No | No |
| [`scriptexecutionwinir`](https://tryhackme.com/r/room/scriptexecutionwinir) | walkthrough | Investigating Script-Based Executions | medium | No | No |
| [`jackpot`](https://tryhackme.com/r/room/jackpot) | challenge | Jackpot | medium | No | No |
| [`investigatinglolbinandfileless`](https://tryhackme.com/r/room/investigatinglolbinandfileless) | walkthrough | Investigating LOLBin and Fileless | medium | No | No |
| [`investigatingpowershell`](https://tryhackme.com/r/room/investigatingpowershell) | walkthrough | Investigating PowerShell Execution | medium | No | No |
| [`investigatingexecutablesevidence`](https://tryhackme.com/r/room/investigatingexecutablesevidence) | walkthrough | Investigating Executables Evidence | medium | No | No |
| [`theo365intrusion`](https://tryhackme.com/r/room/theo365intrusion) | challenge | The O365 Intrusion | medium | No | No |
| [`agenttookashortcut`](https://tryhackme.com/r/room/agenttookashortcut) | walkthrough | The Agent Took a Shortcut | medium | No | No |
| [`detectingpublicfacingexploitation`](https://tryhackme.com/r/room/detectingpublicfacingexploitation) | walkthrough | Investigating Public-Facing Exploitation | medium | No | No |
| [`investigatingvalidcredentialsabuse`](https://tryhackme.com/r/room/investigatingvalidcredentialsabuse) | walkthrough | Investigating Valid Credentials Abuse | medium | No | No |
| [`constrainedlanguagemodebypass`](https://tryhackme.com/r/room/constrainedlanguagemodebypass) | walkthrough | Constrained Language Mode Bypass | medium | No | No |
| [`kansalivetriage`](https://tryhackme.com/r/room/kansalivetriage) | walkthrough | Kansa Live Triage | medium | No | No |
| [`kapedatatriage`](https://tryhackme.com/r/room/kapedatatriage) | walkthrough | KAPE Data Triage | medium | No | No |
| [`thecleanexit`](https://tryhackme.com/r/room/thecleanexit) | challenge | The Clean Exit | medium | No | No |
| [`keyartifactsfordfir`](https://tryhackme.com/r/room/keyartifactsfordfir) | walkthrough | Key Artifacts for DFIR | medium | No | No |
| [`accessingacompromisednetwork`](https://tryhackme.com/r/room/accessingacompromisednetwork) | walkthrough | Accessing a Compromised Network | medium | No | No |
| [`phantomfob`](https://tryhackme.com/r/room/phantomfob) | challenge | Phantom Fob | medium | No | No |
| [`zerotolerance`](https://tryhackme.com/r/room/zerotolerance) | challenge | Zero Tolerance | medium | No | No |
| [`promotionnight`](https://tryhackme.com/r/room/promotionnight) | challenge | Promotion Night | medium | No | No |
| [`advancedcontainerattacks`](https://tryhackme.com/r/room/advancedcontainerattacks) | walkthrough | Advanced Container Escape Techniques | medium | No | No |
| [`detectinglsassmemorydumping`](https://tryhackme.com/r/room/detectinglsassmemorydumping) | walkthrough | Detecting LSASS Memory Dumping | medium | No | No |
| [`rdplateralmovementanalysis`](https://tryhackme.com/r/room/rdplateralmovementanalysis) | walkthrough | RDP Lateral Movement Analysis | medium | No | No |
| [`trustedbydefault`](https://tryhackme.com/r/room/trustedbydefault) | challenge | Trusted By Default | medium | No | No |
| [`agentbuilding`](https://tryhackme.com/r/room/agentbuilding) | walkthrough | Agent Building | medium | Yes | No |
| [`thevantaraleak`](https://tryhackme.com/r/room/thevantaraleak) | challenge | The Vantara Leak | medium | No | No |
| [`sshattacks`](https://tryhackme.com/r/room/sshattacks) | walkthrough | SSH Attacks | medium | No | No |
| [`grandlarcenyautoii`](https://tryhackme.com/r/room/grandlarcenyautoii) | challenge | Grand Larceny Auto II | medium | No | No |
| [`filelessattacks`](https://tryhackme.com/r/room/filelessattacks) | walkthrough | Fileless Attacks | medium | No | No |
| [`buildingwazuhrules`](https://tryhackme.com/r/room/buildingwazuhrules) | walkthrough | Building Wazuh Rules | medium | No | No |
| [`exploringwazuh`](https://tryhackme.com/r/room/exploringwazuh) | walkthrough | Exploring Wazuh | medium | No | No |
| [`xss2shellcve202664638`](https://tryhackme.com/r/room/xss2shellcve202664638) | walkthrough | XSS2Shell: CVE-2026-64638 | medium | No | No |
| [`bypassingcloudsecurity`](https://tryhackme.com/r/room/bypassingcloudsecurity) | walkthrough | Bypassing Cloud Security | medium | No | No |
| [`hh-theguestbook-0130ffaf`](https://tryhackme.com/r/room/hh-theguestbook-0130ffaf) | challenge | The Guestbook | medium | No | No |
| [`hh-afterhours-b090d1f0`](https://tryhackme.com/r/room/hh-afterhours-b090d1f0) | challenge | After Hours | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-afterhours-b090d1f0/README.md) |
| [`thm-ctf-jackpot-overflow`](https://tryhackme.com/r/room/thm-ctf-jackpot-overflow) | challenge | Overflow The Jackpot CTF | medium | No | No |
| [`hh-infinitypool-5b3548af`](https://tryhackme.com/r/room/hh-infinitypool-5b3548af) | challenge | Infinity Pool | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-infinitypool-5b3548af/README.md) |
| [`hh-thehollowshell-ddb582ac`](https://tryhackme.com/r/room/hh-thehollowshell-ddb582ac) | challenge | The Hollow Shell | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-thehollowshell-ddb582ac/README.md) |
| [`agentwentrogue`](https://tryhackme.com/r/room/agentwentrogue) | walkthrough | The Agent That Went Rogue | medium | No | No |
| [`hh-cryptocabana-f81cac95`](https://tryhackme.com/r/room/hh-cryptocabana-f81cac95) | challenge | CryptoCabana | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-cryptocabana-f81cac95/README.md) |
| [`hh-towelonthesunbed-61271709`](https://tryhackme.com/r/room/hh-towelonthesunbed-61271709) | challenge | Towel on the Sunbed | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-towelonthesunbed-61271709/README.md) |
| [`hh-donotdisturb-84a45644`](https://tryhackme.com/r/room/hh-donotdisturb-84a45644) | challenge | Do Not Disturb | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/hh-donotdisturb-84a45644/README.md) |
| [`grandlarcenyauto`](https://tryhackme.com/r/room/grandlarcenyauto) | challenge | Grand Larceny Auto | medium | No | No |
| [`webframeworksnet`](https://tryhackme.com/r/room/webframeworksnet) | walkthrough | Web Frameworks: .NET | medium | No | No |
| [`ghostlockcve202643499`](https://tryhackme.com/r/room/ghostlockcve202643499) | walkthrough | GhostLock: CVE-2026-43499 | medium | No | No |
| [`webframeworkspython`](https://tryhackme.com/r/room/webframeworkspython) | walkthrough | Web Frameworks: Python | medium | No | No |
| [`webframeworksjava`](https://tryhackme.com/r/room/webframeworksjava) | walkthrough | Web Frameworks: Java | medium | No | No |
| [`aiautomationdetectioneng`](https://tryhackme.com/r/room/aiautomationdetectioneng) | walkthrough | AI & Automation in Detection Engineering | medium | No | No |
| [`webframeworkscodereview`](https://tryhackme.com/r/room/webframeworkscodereview) | walkthrough | Web Frameworks: Code Review | medium | No | No |
| [`foolsm8v2`](https://tryhackme.com/r/room/foolsm8v2) | challenge | Fools Mate, Revenge | medium | No | No |
| [`advancedpacketanalysis`](https://tryhackme.com/r/room/advancedpacketanalysis) | walkthrough | Advanced Packet Analysis | medium | No | No |
| [`noscoperce`](https://tryhackme.com/r/room/noscoperce) | walkthrough | NoScope: Finding RCE | medium | No | No |
| [`theoversharingcontainer`](https://tryhackme.com/r/room/theoversharingcontainer) | walkthrough | The Oversharing Container | medium | No | No |
| [`theleakymetadata`](https://tryhackme.com/r/room/theleakymetadata) | walkthrough | The Leaky Metadata | medium | No | No |
| [`theunpatchedinstance`](https://tryhackme.com/r/room/theunpatchedinstance) | walkthrough | The Unpatched Instance | medium | No | No |
| [`theexposedport`](https://tryhackme.com/r/room/theexposedport) | walkthrough | The Exposed Port | medium | No | No |
| [`theinvisiblenetwork`](https://tryhackme.com/r/room/theinvisiblenetwork) | walkthrough | The Invisible Network | medium | No | No |
| [`theforgottennacl`](https://tryhackme.com/r/room/theforgottennacl) | walkthrough | The Forgotten NACL | medium | No | No |
| [`theexposedsubnet`](https://tryhackme.com/r/room/theexposedsubnet) | walkthrough | The Not So Private Subnet | medium | No | No |
| [`thesharedsnapshot`](https://tryhackme.com/r/room/thesharedsnapshot) | walkthrough | The Shared Snapshot | medium | No | No |
| [`thewideopensecuritygroup`](https://tryhackme.com/r/room/thewideopensecuritygroup) | walkthrough | The Wide-Open Security Group | medium | No | No |
| [`theblindbucket`](https://tryhackme.com/r/room/theblindbucket) | walkthrough | The Blind Bucket | medium | No | No |
| [`thesilenceoftheiams`](https://tryhackme.com/r/room/thesilenceoftheiams) | walkthrough | The Silence of the IAMs | medium | No | No |
| [`theoverpoweredrole`](https://tryhackme.com/r/room/theoverpoweredrole) | walkthrough | The Overpowered Role | medium | No | No |
| [`theplainbucket`](https://tryhackme.com/r/room/theplainbucket) | walkthrough | The Plain Bucket | medium | No | No |
| [`theforgottenaccesskey`](https://tryhackme.com/r/room/theforgottenaccesskey) | walkthrough | The Forgotten Access Key | medium | No | No |
| [`theleakybucket`](https://tryhackme.com/r/room/theleakybucket) | walkthrough | The Leaky Bucket | medium | No | No |
| [`theoverprivilegeduser`](https://tryhackme.com/r/room/theoverprivilegeduser) | walkthrough | The Over-Privileged User | medium | No | No |
| [`kaboom`](https://tryhackme.com/r/room/kaboom) | challenge | Kaboom | medium | No | No |
| [`threathuntingwithzui`](https://tryhackme.com/r/room/threathuntingwithzui) | walkthrough | Threat Hunting with Zui | medium | No | No |
| [`scriptstaticanalysis`](https://tryhackme.com/r/room/scriptstaticanalysis) | walkthrough | Script Static Analysis | medium | No | No |
| [`networkmonitoringwithzeek`](https://tryhackme.com/r/room/networkmonitoringwithzeek) | walkthrough | Network Monitoring with Zeek | medium | Yes | No |
| [`sigmalanguage`](https://tryhackme.com/r/room/sigmalanguage) | walkthrough | Sigma Language | medium | No | No |
| [`detectionengineeringwithsnort`](https://tryhackme.com/r/room/detectionengineeringwithsnort) | walkthrough | Detection Engineering With Snort | medium | No | No |
| [`detectionrulesdevelopment`](https://tryhackme.com/r/room/detectionrulesdevelopment) | walkthrough | Detection Rules Development | medium | No | No |
| [`postincidentactivity`](https://tryhackme.com/r/room/postincidentactivity) | walkthrough | Post-Incident Activity | medium | Yes | No |
| [`responseandrecovery`](https://tryhackme.com/r/room/responseandrecovery) | walkthrough | Response and Recovery | medium | No | No |
| [`detectionandanalysis`](https://tryhackme.com/r/room/detectionandanalysis) | walkthrough | Detection and Analysis | medium | Yes | No |
| [`defendercspm`](https://tryhackme.com/r/room/defendercspm) | walkthrough | Defender for Cloud: CSPM | medium | No | No |
| [`cachemeoutside`](https://tryhackme.com/r/room/cachemeoutside) | challenge | Cache Me Outside | medium | No | No |
| [`trafficanalysispitfalls`](https://tryhackme.com/r/room/trafficanalysispitfalls) | walkthrough | Traffic Analysis Pitfalls | medium | No | No |
| [`devsecopsbasics`](https://tryhackme.com/r/room/devsecopsbasics) | walkthrough | DevSecOps Basics | medium | No | No |
| [`forwardchallenge`](https://tryhackme.com/r/room/forwardchallenge) | challenge | Forward | medium | No | No |
| [`silent-monitor`](https://tryhackme.com/r/room/silent-monitor) | challenge | Silent Monitor | medium | No | No |
| [`windowsjump`](https://tryhackme.com/r/room/windowsjump) | challenge | Windows Jump | medium | No | No |
| [`domino`](https://tryhackme.com/r/room/domino) | challenge | Domino | medium | No | No |
| [`llmpentesting`](https://tryhackme.com/r/room/llmpentesting) | walkthrough | LLM Pentesting | medium | No | No |
| [`threatmodelingforpentesters`](https://tryhackme.com/r/room/threatmodelingforpentesters) | walkthrough | Threat Modeling for Pentesters | medium | No | No |
| [`webserverattacks2`](https://tryhackme.com/r/room/webserverattacks2) | walkthrough | Web Server Attacks  - II | medium | No | No |
| [`retesting`](https://tryhackme.com/r/room/retesting) | walkthrough | Re-Testing | medium | No | No |
| [`theblueteamperspective`](https://tryhackme.com/r/room/theblueteamperspective) | walkthrough | The Blue Team Perspective | medium | No | No |
| [`metasploitpayloadgeneration`](https://tryhackme.com/r/room/metasploitpayloadgeneration) | walkthrough | Metasploit: Payload Generation | medium | No | No |
| [`metasploitpostexploitation`](https://tryhackme.com/r/room/metasploitpostexploitation) | walkthrough | Metasploit: Post-Exploitation | medium | No | No |
| [`metasploitscanningandexploitation`](https://tryhackme.com/r/room/metasploitscanningandexploitation) | walkthrough | Metasploit: Scanning and Exploitation | medium | Yes | No |
| [`metasploitthebasics`](https://tryhackme.com/r/room/metasploitthebasics) | walkthrough | Metasploit: The Basics | medium | No | No |
| [`xssintroduction`](https://tryhackme.com/r/room/xssintroduction) | walkthrough | XSS Introduction | medium | Yes | No |
| [`pythonpentestingscripts`](https://tryhackme.com/r/room/pythonpentestingscripts) | walkthrough | Python: Pentesting Scripts | medium | No | No |
| [`mobilesecurity`](https://tryhackme.com/r/room/mobilesecurity) | walkthrough | Mobile Application Security | medium | No | No |
| [`support`](https://tryhackme.com/r/room/support) | challenge | Support | medium | No | No |
| [`shellgenerationdelivery`](https://tryhackme.com/r/room/shellgenerationdelivery) | walkthrough | Shell Payload Generation & Delivery | medium | No | No |
| [`shellsfundamentals`](https://tryhackme.com/r/room/shellsfundamentals) | walkthrough | Shells & Listeners Fundamentals | medium | No | No |
| [`linprivautomation`](https://tryhackme.com/r/room/linprivautomation) | walkthrough | Linux Privilege Escalation: Automation | medium | No | No |
| [`linprivbasics`](https://tryhackme.com/r/room/linprivbasics) | walkthrough | Linux Privilege Escalation: Basics | medium | No | No |
| [`tokencity`](https://tryhackme.com/r/room/tokencity) | challenge | Token City | medium | No | No |
| [`webserverattacks`](https://tryhackme.com/r/room/webserverattacks) | walkthrough | Web Server Attacks - I | medium | No | No |
| [`matryoshka`](https://tryhackme.com/r/room/matryoshka) | challenge | Matryoshka | medium | No | No |
| [`interceptor`](https://tryhackme.com/r/room/interceptor) | challenge | Interceptor | medium | No | No |
| [`recruitwebchallenge`](https://tryhackme.com/r/room/recruitwebchallenge) | challenge | Recruit | medium | No | No |
| [`masquerade`](https://tryhackme.com/r/room/masquerade) | challenge | Masquerade  | medium | No | No |
| [`elasticlab`](https://tryhackme.com/r/room/elasticlab) | walkthrough | Elastic: Setting up a SOC Lab | medium | Yes | No |
| [`supplychain-attack-vectors`](https://tryhackme.com/r/room/supplychain-attack-vectors) | walkthrough | Supply Chain Attack Vectors | medium | Yes | No |
| [`lockdownai`](https://tryhackme.com/r/room/lockdownai) | challenge | Lockdown | medium | Yes | No |
| [`unindexedchallenge`](https://tryhackme.com/r/room/unindexedchallenge) | challenge | UnIndexed | medium | Yes | No |
| [`promptdefence`](https://tryhackme.com/r/room/promptdefence) | walkthrough | Prompt Defence | medium | Yes | No |
| [`aisystemreconnaissance`](https://tryhackme.com/r/room/aisystemreconnaissance) | walkthrough | AI System Reconnaissance | medium | Yes | No |
| [`securingaisystems`](https://tryhackme.com/r/room/securingaisystems) | walkthrough | Securing AI Systems | medium | Yes | No |
| [`aithreatmodelling`](https://tryhackme.com/r/room/aithreatmodelling) | walkthrough | AI Threat Modelling | medium | Yes | No |
| [`aimodelsdata`](https://tryhackme.com/r/room/aimodelsdata) | walkthrough | AI Models & Data | medium | Yes | No |
| [`sensitiveinformationdisclosure`](https://tryhackme.com/r/room/sensitiveinformationdisclosure) | walkthrough | Sensitive Information Disclosure | medium | Yes | No |
| [`jailbreaking`](https://tryhackme.com/r/room/jailbreaking) | walkthrough | Jailbreaking | medium | Yes | No |
| [`promptinjectionls`](https://tryhackme.com/r/room/promptinjectionls) | walkthrough | Prompt Injection | medium | Yes | No |
| [`securing-the-ai-supplychain`](https://tryhackme.com/r/room/securing-the-ai-supplychain) | walkthrough | Securing the AI Supply Chain | medium | Yes | No |
| [`datapoisoninginragsystems`](https://tryhackme.com/r/room/datapoisoninginragsystems) | walkthrough | Data Poisoning in RAG Systems | medium | Yes | No |
| [`whiterabbit`](https://tryhackme.com/r/room/whiterabbit) | challenge | White Rabbit | medium | Yes | No |
| [`llmsecurity`](https://tryhackme.com/r/room/llmsecurity) | walkthrough | LLM Security | medium | Yes | No |
| [`chainreaction-bt`](https://tryhackme.com/r/room/chainreaction-bt) | walkthrough | Chain Reaction | medium | No | No |
| [`operationtakeover`](https://tryhackme.com/r/room/operationtakeover) | challenge | Operation Takeover | medium | No | No |
| [`elasticdefend`](https://tryhackme.com/r/room/elasticdefend) | walkthrough | Elastic: Using Elastic Defend | medium | No | No |
| [`haveabreak`](https://tryhackme.com/r/room/haveabreak) | challenge | Have a Break | medium | No | No |
| [`springaicve202622738`](https://tryhackme.com/r/room/springaicve202622738) | walkthrough | Spring AI: CVE-2026-22738 | medium | No | No |
| [`wazuhcve202625769`](https://tryhackme.com/r/room/wazuhcve202625769) | walkthrough | Wazuh: CVE-2026-25769 | medium | No | No |
| [`vulnerabilityscanningtools`](https://tryhackme.com/r/room/vulnerabilityscanningtools) | walkthrough | Vulnerability Scanning Tools | medium | No | No |
| [`exchangeonlinemonitoring`](https://tryhackme.com/r/room/exchangeonlinemonitoring) | walkthrough | Exchange Online Monitoring | medium | Yes | No |
| [`detectingadcredentialattacks`](https://tryhackme.com/r/room/detectingadcredentialattacks) | walkthrough | Detecting AD Credential Attacks | medium | No | No |
| [`msintunemonitoring`](https://tryhackme.com/r/room/msintunemonitoring) | walkthrough | Microsoft Intune Monitoring | medium | No | No |
| [`detectingadpostexploitation`](https://tryhackme.com/r/room/detectingadpostexploitation) | walkthrough | Detecting AD Post-Exploitation | medium | Yes | No |
| [`sharepointonlinemonitoring`](https://tryhackme.com/r/room/sharepointonlinemonitoring) | walkthrough | SharePoint Online Monitoring | medium | Yes | No |
| [`detectingadlateralmovement`](https://tryhackme.com/r/room/detectingadlateralmovement) | walkthrough | Detecting AD Lateral Movement | medium | Yes | No |
| [`entraidmonitoring`](https://tryhackme.com/r/room/entraidmonitoring) | walkthrough | Entra ID Monitoring | medium | Yes | No |
| [`detectingadinitialaccess`](https://tryhackme.com/r/room/detectingadinitialaccess) | walkthrough | Detecting AD Initial Access | medium | No | No |
| [`m365monitoringbasics`](https://tryhackme.com/r/room/m365monitoringbasics) | walkthrough | M365 Monitoring Basics | medium | Yes | No |
| [`monitoringawsworkloads`](https://tryhackme.com/r/room/monitoringawsworkloads) | walkthrough | Monitoring AWS Workloads | medium | Yes | No |
| [`monitoringactivedirectory`](https://tryhackme.com/r/room/monitoringactivedirectory) | walkthrough | Monitoring Active Directory | medium | Yes | No |
| [`monitoringawsservices`](https://tryhackme.com/r/room/monitoringawsservices) | walkthrough | Monitoring AWS Services | medium | No | No |
| [`javascriptsimpledemo`](https://tryhackme.com/r/room/javascriptsimpledemo) | walkthrough | JavaScript: Simple Demo | medium | Yes | No |
| [`lafb2026e10`](https://tryhackme.com/r/room/lafb2026e10) | challenge | Valenfind | medium | No | No |
| [`lafb2026e8`](https://tryhackme.com/r/room/lafb2026e8) | challenge | Signed Messages | medium | No | No |
| [`lafb2026e7`](https://tryhackme.com/r/room/lafb2026e7) | challenge | Corp Website | medium | No | No |
| [`lafb2026e1`](https://tryhackme.com/r/room/lafb2026e1) | challenge | When Hearts Collide | medium | No | No |
| [`messagetogarcia`](https://tryhackme.com/r/room/messagetogarcia) | challenge | Message to Garcia | medium | No | No |
| [`monitoringawslogins`](https://tryhackme.com/r/room/monitoringawslogins) | walkthrough | Monitoring AWS Logins | medium | No | No |
| [`awssecuritylogging`](https://tryhackme.com/r/room/awssecuritylogging) | walkthrough | AWS Security Logging | medium | No | No |
| [`geoservercve202558360`](https://tryhackme.com/r/room/geoservercve202558360) | walkthrough | GeoServer: CVE-2025-58360 | medium | No | No |
| [`detecting-c2-with-rita-aoc2025-m9n2b5v8c1`](https://tryhackme.com/r/room/detecting-c2-with-rita-aoc2025-m9n2b5v8c1) | walkthrough | C2 Detection - Command & Carol | medium | Yes | No |
| [`ICS-modbus-aoc2025-g3m6n9b1v4`](https://tryhackme.com/r/room/ICS-modbus-aoc2025-g3m6n9b1v4) | walkthrough | ICS/Modbus - Claus for Concern | medium | Yes | No |
| [`obfuscation-aoc2025-e5r8t2y6u9`](https://tryhackme.com/r/room/obfuscation-aoc2025-e5r8t2y6u9) | walkthrough | Obfuscation - The Egg Shell File | medium | Yes | No |
| [`sq3-aoc2025-bk3vvbcgiT`](https://tryhackme.com/r/room/sq3-aoc2025-bk3vvbcgiT) | challenge | Carrotbane of My Existence | medium | No | No |
| [`encoding-decoding-aoc2025-s1a4z7x0c3`](https://tryhackme.com/r/room/encoding-decoding-aoc2025-s1a4z7x0c3) | walkthrough | CyberChef - Hoperation Save McSkidy | medium | Yes | No |
| [`registry-forensics-aoc2025-h6k9j2l5p8`](https://tryhackme.com/r/room/registry-forensics-aoc2025-h6k9j2l5p8) | walkthrough | Forensics - Registry Furensics | medium | Yes | No |
| [`webattackforensics-aoc2025-b4t7c1d5f8`](https://tryhackme.com/r/room/webattackforensics-aoc2025-b4t7c1d5f8) | walkthrough | Web Attack Forensics - Drone Alone | medium | Yes | No |
| [`container-security-aoc2025-z0x3v6n9m2`](https://tryhackme.com/r/room/container-security-aoc2025-z0x3v6n9m2) | walkthrough | Containers - DoorDasher's Demise | medium | Yes | No |
| [`yara-aoc2025-q9w1e3y5u7`](https://tryhackme.com/r/room/yara-aoc2025-q9w1e3y5u7) | walkthrough | YARA Rules - YARA mean one! | medium | Yes | No |
| [`spottingphishing-aoc2025-r2g4f6s8l0`](https://tryhackme.com/r/room/spottingphishing-aoc2025-r2g4f6s8l0) | walkthrough | Phishing - Phishmas Greetings | medium | Yes | No |
| [`azuresentinel-aoc2025-a7d3h9k0p2`](https://tryhackme.com/r/room/azuresentinel-aoc2025-a7d3h9k0p2) | walkthrough | SOC Alert Triaging - Tinsel Triage | medium | Yes | No |
| [`malware-sandbox-aoc2025-SD1zn4fZQt`](https://tryhackme.com/r/room/malware-sandbox-aoc2025-SD1zn4fZQt) | walkthrough | Malware Analysis - Egg-xecutable | medium | Yes | No |
| [`idor-aoc2025-zl6MywQid9`](https://tryhackme.com/r/room/idor-aoc2025-zl6MywQid9) | walkthrough | IDOR - Santa’s Little IDOR | medium | Yes | No |
| [`splunkforloganalysis-aoc2025-x8fj2k4rqp`](https://tryhackme.com/r/room/splunkforloganalysis-aoc2025-x8fj2k4rqp) | walkthrough | Splunk Basics - Did you SIEM? | medium | Yes | No |
| [`juicy`](https://tryhackme.com/r/room/juicy) | challenge | Juicy | medium | No | No |
| [`padelify`](https://tryhackme.com/r/room/padelify) | challenge | Padelify | medium | No | No |
| [`wafexploitationtechniques`](https://tryhackme.com/r/room/wafexploitationtechniques) | walkthrough | WAF: Exploitation Techniques | medium | No | No |
| [`modelpoisoning`](https://tryhackme.com/r/room/modelpoisoning) | walkthrough | Data Integrity & Model Poisoning | medium | No | No |
| [`farewell`](https://tryhackme.com/r/room/farewell) | challenge | Farewell | medium | No | No |
| [`azhoppityhop`](https://tryhackme.com/r/room/azhoppityhop) | challenge | Azure: Hoppity Hop | medium | No | No |
| [`alerttriagewithelastic`](https://tryhackme.com/r/room/alerttriagewithelastic) | walkthrough | Alert Triage With Elastic | medium | No | No |
| [`alerttriagewithsplunk`](https://tryhackme.com/r/room/alerttriagewithsplunk) | walkthrough | Alert Triage With Splunk | medium | No | No |
| [`linuxthreatdetection3`](https://tryhackme.com/r/room/linuxthreatdetection3) | walkthrough | Linux Threat Detection 3 | medium | Yes | No |
| [`eyeswideshut`](https://tryhackme.com/r/room/eyeswideshut) | challenge | Azure: Eyes Wide Shut | medium | No | No |
| [`linuxthreatdetection2`](https://tryhackme.com/r/room/linuxthreatdetection2) | walkthrough | Linux Threat Detection 2 | medium | Yes | No |
| [`dataexfildetection`](https://tryhackme.com/r/room/dataexfildetection) | walkthrough | Data Exfiltration Detection | medium | Yes | No |
| [`networkdiscoverydetection`](https://tryhackme.com/r/room/networkdiscoverydetection) | walkthrough | Network Discovery Detection | medium | Yes | No |
| [`xdrcredentialaccess`](https://tryhackme.com/r/room/xdrcredentialaccess) | walkthrough | XDR: Credential Access | medium | No | No |
| [`linuxthreatdetection1`](https://tryhackme.com/r/room/linuxthreatdetection1) | walkthrough | Linux Threat Detection 1 | medium | Yes | No |
| [`sequence`](https://tryhackme.com/r/room/sequence) | challenge | Sequence | medium | No | No |
| [`appsecir`](https://tryhackme.com/r/room/appsecir) | walkthrough | AppSec IR | medium | No | No |
| [`pressedroom`](https://tryhackme.com/r/room/pressedroom) | challenge | Pressed | medium | No | No |
| [`ipanddomainthreatintel`](https://tryhackme.com/r/room/ipanddomainthreatintel) | walkthrough | IP and Domain Threat Intel | medium | Yes | No |
| [`sessionforensics`](https://tryhackme.com/r/room/sessionforensics) | walkthrough | Session Forensics | medium | Yes | No |
| [`voyage`](https://tryhackme.com/r/room/voyage) | challenge | Voyage | medium | No | No |
| [`loganalysiswithsiem`](https://tryhackme.com/r/room/loganalysiswithsiem) | walkthrough | Log Analysis with SIEM | medium | No | No |
| [`windowsthreatdetection3`](https://tryhackme.com/r/room/windowsthreatdetection3) | walkthrough | Windows Threat Detection 3 | medium | Yes | No |
| [`windowsthreatdetection2`](https://tryhackme.com/r/room/windowsthreatdetection2) | walkthrough | Windows Threat Detection 2 | medium | Yes | No |
| [`windowsthreatdetection1`](https://tryhackme.com/r/room/windowsthreatdetection1) | walkthrough | Windows Threat Detection 1 | medium | Yes | No |
| [`containment`](https://tryhackme.com/r/room/containment) | challenge | ContAInment | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/containment/README.md) |
| [`aiforensics`](https://tryhackme.com/r/room/aiforensics) | walkthrough | AI Forensics | medium | Yes | No |
| [`defadversarialattacks`](https://tryhackme.com/r/room/defadversarialattacks) | walkthrough | Defending Adversarial Attacks | medium | No | No |
| [`idadversarialattacks`](https://tryhackme.com/r/room/idadversarialattacks) | walkthrough | Detecting Adversarial Attacks | medium | No | No |
| [`cyberkillchain`](https://tryhackme.com/r/room/cyberkillchain) | walkthrough | Cyber Kill Chain | medium | Yes | No |
| [`captchapocalypse`](https://tryhackme.com/r/room/captchapocalypse) | challenge | CAPTCHApocalypse | medium | No | No |
| [`volatilityessentials`](https://tryhackme.com/r/room/volatilityessentials) | walkthrough | Volatility Essentials | medium | No | No |
| [`supplementalmemory`](https://tryhackme.com/r/room/supplementalmemory) | walkthrough | Supplemental Memory | medium | No | No |
| [`linuxmemoryanalysis`](https://tryhackme.com/r/room/linuxmemoryanalysis) | walkthrough | Linux Memory Analysis | medium | No | No |
| [`windowsmemoryandnetwork`](https://tryhackme.com/r/room/windowsmemoryandnetwork) | walkthrough | Windows Memory & Network | medium | No | No |
| [`azuredevsecops`](https://tryhackme.com/r/room/azuredevsecops) | walkthrough | Azure DevSecOps | medium | No | No |
| [`machunt`](https://tryhackme.com/r/room/machunt) | challenge | Mac Hunt | medium | No | No |
| [`windowsmemoryanduseractivity`](https://tryhackme.com/r/room/windowsmemoryanduseractivity) | walkthrough | Windows Memory & User Activity | medium | No | No |
| [`hfb1voidexecution`](https://tryhackme.com/r/room/hfb1voidexecution) | challenge | Void Execution | medium | No | No |
| [`windowsmemoryandprocs`](https://tryhackme.com/r/room/windowsmemoryandprocs) | walkthrough | Windows Memory & Processes | medium | No | No |
| [`hfb1heist`](https://tryhackme.com/r/room/hfb1heist) | challenge | Heist | medium | No | No |
| [`apt28inthesnare`](https://tryhackme.com/r/room/apt28inthesnare) | walkthrough | APT28 in the Snare | medium | No | No |
| [`volttyphoon`](https://tryhackme.com/r/room/volttyphoon) | challenge | Volt Typhoon | medium | No | No |
| [`apt28inceptiontheory`](https://tryhackme.com/r/room/apt28inceptiontheory) | walkthrough | APT28 Inception Theory | medium | No | No |
| [`securityfootage`](https://tryhackme.com/r/room/securityfootage) | challenge | Security Footage | medium | No | No |
| [`loglesshunt`](https://tryhackme.com/r/room/loglesshunt) | walkthrough | Logless Hunt | medium | No | No |
| [`mayhemroom`](https://tryhackme.com/r/room/mayhemroom) | challenge | Mayhem | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/mayhemroom/README.md) |
| [`xdrintroduction`](https://tryhackme.com/r/room/xdrintroduction) | walkthrough | XDR: Introduction | medium | No | No |
| [`exfilnode`](https://tryhackme.com/r/room/exfilnode) | challenge | ExfilNode | medium | No | No |
| [`publickeyinfrastructure`](https://tryhackme.com/r/room/publickeyinfrastructure) | walkthrough | Public Key Infrastructure | medium | No | No |
| [`filecarving`](https://tryhackme.com/r/room/filecarving) | walkthrough | File Carving | medium | No | No |
| [`ntfsanalysis`](https://tryhackme.com/r/room/ntfsanalysis) | walkthrough | NTFS Analysis | medium | No | No |
| [`kqlkustoadvancedqueries`](https://tryhackme.com/r/room/kqlkustoadvancedqueries) | walkthrough | KQL (Kusto): Advanced Queries | medium | No | No |
| [`sentinelinvestigate`](https://tryhackme.com/r/room/sentinelinvestigate) | walkthrough | MS Sentinel: Investigate | medium | No | No |
| [`cryptofailures`](https://tryhackme.com/r/room/cryptofailures) | challenge | Crypto Failures | medium | No | No |
| [`rabbitstore`](https://tryhackme.com/r/room/rabbitstore) | challenge | Rabbit Store | medium | No | No |
| [`extanalysis`](https://tryhackme.com/r/room/extanalysis) | walkthrough | EXT Analysis | medium | No | No |
| [`decryptify`](https://tryhackme.com/r/room/decryptify) | challenge | Decryptify | medium | No | No |
| [`lengthextensionattacks`](https://tryhackme.com/r/room/lengthextensionattacks) | walkthrough | Length Extension Attacks | medium | Yes | No |
| [`yougotmail`](https://tryhackme.com/r/room/yougotmail) | challenge | You Got Mail | medium | No | No |
| [`paddingoracles`](https://tryhackme.com/r/room/paddingoracles) | walkthrough | Padding Oracles | medium | No | No |
| [`smol`](https://tryhackme.com/r/room/smol) | challenge | Smol | medium | No | No |
| [`mbrandgptanalysis`](https://tryhackme.com/r/room/mbrandgptanalysis) | walkthrough | MBR and GPT Analysis | medium | No | No |
| [`baselineanomalies`](https://tryhackme.com/r/room/baselineanomalies) | walkthrough | Baselines and Anomalies | medium | No | No |
| [`incidentresponseprocess`](https://tryhackme.com/r/room/incidentresponseprocess) | walkthrough | Incident Response Process | medium | No | No |
| [`threathuntingwithyara`](https://tryhackme.com/r/room/threathuntingwithyara) | walkthrough | Threat Hunting With YARA | medium | No | No |
| [`seetworoom`](https://tryhackme.com/r/room/seetworoom) | challenge | SeeTwo | medium | No | No |
| [`extractedroom`](https://tryhackme.com/r/room/extractedroom) | challenge | Extracted | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/extractedroom/README.md) |
| [`backtrack`](https://tryhackme.com/r/room/backtrack) | challenge | Backtrack | medium | No | No |
| [`thelondonbridge`](https://tryhackme.com/r/room/thelondonbridge) | challenge | The London Bridge | medium | No | No |
| [`breakmenu`](https://tryhackme.com/r/room/breakmenu) | challenge | Breakme | medium | No | No |
| [`k8sruntimesecurity`](https://tryhackme.com/r/room/k8sruntimesecurity) | walkthrough | K8s Runtime Security | medium | No | No |
| [`trypwnmeone`](https://tryhackme.com/r/room/trypwnmeone) | challenge | TryPwnMe One | medium | No | No |
| [`hammer`](https://tryhackme.com/r/room/hammer) | challenge | Hammer | medium | Yes | No |
| [`oauthvulnerabilities`](https://tryhackme.com/r/room/oauthvulnerabilities) | walkthrough | OAuth Vulnerabilities | medium | Yes | No |
| [`ironshade`](https://tryhackme.com/r/room/ironshade) | challenge | IronShade | medium | No | No |
| [`blockroom`](https://tryhackme.com/r/room/blockroom) | challenge | Block | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/blockroom/README.md) |
| [`joomify`](https://tryhackme.com/r/room/joomify) | walkthrough | Joomify: CVE-2023-23752 | medium | No | No |
| [`apiwizardsbreach`](https://tryhackme.com/r/room/apiwizardsbreach) | walkthrough | APIWizards Breach | medium | No | No |
| [`injectics`](https://tryhackme.com/r/room/injectics) | challenge | Injectics | medium | Yes | No |
| [`mondaymonitor`](https://tryhackme.com/r/room/mondaymonitor) | challenge | Monday Monitor | medium | Yes | No |
| [`fridayovertime`](https://tryhackme.com/r/room/fridayovertime) | challenge | Friday Overtime | medium | Yes | No |
| [`k8sbestsecuritypractices`](https://tryhackme.com/r/room/k8sbestsecuritypractices) | walkthrough | K8s Best Security Practices | medium | No | No |
| [`thenewyorkflankees`](https://tryhackme.com/r/room/thenewyorkflankees) | challenge | New York Flankees | medium | No | No |
| [`linuxliveanalysis`](https://tryhackme.com/r/room/linuxliveanalysis) | walkthrough | Linux Live Analysis | medium | No | No |
| [`nanocherryctf`](https://tryhackme.com/r/room/nanocherryctf) | challenge | NanoCherryCTF | medium | No | No |
| [`linuxlogsinvestigations`](https://tryhackme.com/r/room/linuxlogsinvestigations) | walkthrough | Linux Logs Investigations | medium | No | No |
| [`orminjection`](https://tryhackme.com/r/room/orminjection) | walkthrough | ORM Injection | medium | Yes | No |
| [`winincidentsurface`](https://tryhackme.com/r/room/winincidentsurface) | walkthrough | Windows Incident Surface | medium | No | No |
| [`clusterhardening`](https://tryhackme.com/r/room/clusterhardening) | walkthrough | Cluster Hardening | medium | No | No |
| [`serversidetemplateinjection`](https://tryhackme.com/r/room/serversidetemplateinjection) | walkthrough | Server-side Template Injection | medium | Yes | No |
| [`tsharkcliwiresharkfeatures`](https://tryhackme.com/r/room/tsharkcliwiresharkfeatures) | walkthrough | TShark: CLI Wireshark Features | medium | Yes | No |
| [`advancedsqlinjection`](https://tryhackme.com/r/room/advancedsqlinjection) | walkthrough | Advanced SQL Injection | medium | Yes | No |
| [`airplane`](https://tryhackme.com/r/room/airplane) | challenge | Airplane | medium | No | No |
| [`xxeinjection`](https://tryhackme.com/r/room/xxeinjection) | walkthrough | XXE Injection | medium | Yes | No |
| [`include`](https://tryhackme.com/r/room/include) | challenge | Include | medium | Yes | No |
| [`dfirtimelineanalysis`](https://tryhackme.com/r/room/dfirtimelineanalysis) | walkthrough | IR Timeline Analysis | medium | No | No |
| [`prototypepollution`](https://tryhackme.com/r/room/prototypepollution) | walkthrough | Prototype Pollution | medium | Yes | No |
| [`profilesroom`](https://tryhackme.com/r/room/profilesroom) | challenge | Profiles | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/profilesroom/README.md) |
| [`insecuredeserialisation`](https://tryhackme.com/r/room/insecuredeserialisation) | walkthrough | Insecure Deserialisation | medium | Yes | No |
| [`blizzard`](https://tryhackme.com/r/room/blizzard) | walkthrough | Blizzard | medium | No | No |
| [`analysingvolatilememory`](https://tryhackme.com/r/room/analysingvolatilememory) | walkthrough | Analysing Volatile Memory | medium | No | No |
| [`whatsyourname`](https://tryhackme.com/r/room/whatsyourname) | challenge | Whats Your Name? | medium | Yes | No |
| [`raceconditionsattacks`](https://tryhackme.com/r/room/raceconditionsattacks) | walkthrough | Race Conditions | medium | Yes | No |
| [`csrfV2`](https://tryhackme.com/r/room/csrfV2) | walkthrough | CSRF | medium | Yes | No |
| [`subscribe`](https://tryhackme.com/r/room/subscribe) | challenge | TryHack3M: Subscribe | medium | No | No |
| [`sch3mad3mon`](https://tryhackme.com/r/room/sch3mad3mon) | walkthrough | TryHack3M: Sch3Ma D3Mon | medium | No | No |
| [`windowsuseraccountforensics`](https://tryhackme.com/r/room/windowsuseraccountforensics) | walkthrough | Windows User Account Forensics | medium | No | No |
| [`windowsuseractivity`](https://tryhackme.com/r/room/windowsuseractivity) | walkthrough | Windows User Activity Analysis | medium | No | No |
| [`bypass`](https://tryhackme.com/r/room/bypass) | walkthrough | Bypass | medium | No | No |
| [`expregistryforensics`](https://tryhackme.com/r/room/expregistryforensics) | walkthrough | Expediting Registry Analysis | medium | No | No |
| [`windowsapplications`](https://tryhackme.com/r/room/windowsapplications) | walkthrough | Windows Applications Forensics | medium | No | No |
| [`clocky`](https://tryhackme.com/r/room/clocky) | challenge | Clocky | medium | No | No |
| [`wsrequestsmuggling`](https://tryhackme.com/r/room/wsrequestsmuggling) | walkthrough | Request Smuggling: WebSockets | medium | Yes | No |
| [`hacksmartersecurity`](https://tryhackme.com/r/room/hacksmartersecurity) | challenge | Hack Smarter Security  | medium | No | No |
| [`dfirprocesslegalconsiderations`](https://tryhackme.com/r/room/dfirprocesslegalconsiderations) | walkthrough | Legal Considerations in DFIR | medium | No | No |
| [`cloudbasediac`](https://tryhackme.com/r/room/cloudbasediac) | walkthrough | Cloud-based IaC | medium | No | No |
| [`onpremisesiac`](https://tryhackme.com/r/room/onpremisesiac) | walkthrough | On-Premises IaC | medium | No | No |
| [`breakrsa`](https://tryhackme.com/r/room/breakrsa) | challenge | Breaking RSA | medium | No | No |
| [`kitty`](https://tryhackme.com/r/room/kitty) | challenge | Kitty | medium | No | No |
| [`filepathtraversal`](https://tryhackme.com/r/room/filepathtraversal) | walkthrough | File Inclusion, Path Traversal | medium | Yes | No |
| [`umbrella`](https://tryhackme.com/r/room/umbrella) | challenge | Umbrella | medium | No | No |
| [`gitlabcve20237028`](https://tryhackme.com/r/room/gitlabcve20237028) | walkthrough | GitLab CVE-2023-7028 | medium | No | No |
| [`ssrfhr`](https://tryhackme.com/r/room/ssrfhr) | walkthrough | SSRF | medium | Yes | No |
| [`whyhackme`](https://tryhackme.com/r/room/whyhackme) | challenge | WhyHackMe | medium | No | No |
| [`dodge`](https://tryhackme.com/r/room/dodge) | challenge | Dodge | medium | No | No |
| [`stealth`](https://tryhackme.com/r/room/stealth) | challenge | Stealth | medium | No | No |
| [`avenger`](https://tryhackme.com/r/room/avenger) | challenge | AVenger | medium | No | No |
| [`cactus`](https://tryhackme.com/r/room/cactus) | walkthrough | Cactus | medium | No | No |
| [`recoveringactivedirectory`](https://tryhackme.com/r/room/recoveringactivedirectory) | walkthrough | Recovering Active Directory | medium | No | No |
| [`dockmagic`](https://tryhackme.com/r/room/dockmagic) | challenge | DockMagic | medium | No | No |
| [`boogeyman3`](https://tryhackme.com/r/room/boogeyman3) | challenge | Boogeyman 3 | medium | Yes | No |
| [`boogeyman2`](https://tryhackme.com/r/room/boogeyman2) | challenge | Boogeyman 2 | medium | Yes | No |
| [`sourcecodesecurity`](https://tryhackme.com/r/room/sourcecodesecurity) | walkthrough | Source Code Security | medium | No | No |
| [`looneytunes`](https://tryhackme.com/r/room/looneytunes) | walkthrough | Looney Tunables | medium | No | No |
| [`fixit`](https://tryhackme.com/r/room/fixit) | walkthrough | Fixit | medium | No | No |
| [`atomicbirdtwo`](https://tryhackme.com/r/room/atomicbirdtwo) | walkthrough | Atomic Bird Goes Purple #2 | medium | No | No |
| [`atomicbirdone`](https://tryhackme.com/r/room/atomicbirdone) | walkthrough | Atomic Bird Goes Purple #1 | medium | No | No |
| [`splunkdatamanipulation`](https://tryhackme.com/r/room/splunkdatamanipulation) | walkthrough | Splunk: Data Manipulation | medium | No | No |
| [`logstash`](https://tryhackme.com/r/room/logstash) | walkthrough | Elastic: Using Logstash | medium | No | No |
| [`maldoc`](https://tryhackme.com/r/room/maldoc) | walkthrough | MalDoc Static Analysis | medium | No | No |
| [`splunklab`](https://tryhackme.com/r/room/splunklab) | walkthrough | Splunk: Setting up a SOC Lab | medium | Yes | No |
| [`typosquatters`](https://tryhackme.com/r/room/typosquatters) | walkthrough | Hunt Me II: Typo Squatters | medium | No | No |
| [`paymentcollectors`](https://tryhackme.com/r/room/paymentcollectors) | walkthrough | Hunt Me I: Payment Collectors | medium | No | No |
| [`threathuntingendgame`](https://tryhackme.com/r/room/threathuntingendgame) | walkthrough | Threat Hunting: Endgame | medium | No | No |
| [`threathuntingpivoting`](https://tryhackme.com/r/room/threathuntingpivoting) | walkthrough | Threat Hunting: Pivoting | medium | No | No |
| [`threathuntingfoothold`](https://tryhackme.com/r/room/threathuntingfoothold) | walkthrough | Threat Hunting: Foothold | medium | Yes | No |
| [`supersecrettip`](https://tryhackme.com/r/room/supersecrettip) | challenge | Super Secret TIp | medium | No | No |
| [`4th3n4`](https://tryhackme.com/r/room/4th3n4) | challenge | Athena | medium | No | No |
| [`threatmodelling`](https://tryhackme.com/r/room/threatmodelling) | walkthrough | Threat Modelling | medium | Yes | No |
| [`introtosecurityarchitecture`](https://tryhackme.com/r/room/introtosecurityarchitecture) | walkthrough | Secure Network Architecture | medium | Yes | No |
| [`burpsuiteintruder`](https://tryhackme.com/r/room/burpsuiteintruder) | walkthrough | Burp Suite: Intruder | medium | Yes | No |
| [`preparation`](https://tryhackme.com/r/room/preparation) | walkthrough | Preparation | medium | No | No |
| [`advancedstaticanalysis`](https://tryhackme.com/r/room/advancedstaticanalysis) | walkthrough | Advanced Static Analysis | medium | No | No |
| [`identificationandscoping`](https://tryhackme.com/r/room/identificationandscoping) | walkthrough | Identification & Scoping | medium | No | No |
| [`x86assemblycrashcourse`](https://tryhackme.com/r/room/x86assemblycrashcourse) | walkthrough | x86 Assembly Crash Course | medium | No | No |
| [`threatemulationintro`](https://tryhackme.com/r/room/threatemulationintro) | walkthrough | Intro to Threat Emulation | medium | No | No |
| [`crylo4a`](https://tryhackme.com/r/room/crylo4a) | walkthrough | Crylo | medium | No | No |
| [`cve202338408`](https://tryhackme.com/r/room/cve202338408) | walkthrough | CVE-2023-38408  | medium | No | No |
| [`forgottenimplant`](https://tryhackme.com/r/room/forgottenimplant) | challenge | Forgotten Implant | medium | No | No |
| [`splunkexploringspl`](https://tryhackme.com/r/room/splunkexploringspl) | walkthrough | Splunk: Exploring SPL | medium | Yes | No |
| [`activedirectoryhardening`](https://tryhackme.com/r/room/activedirectoryhardening) | walkthrough | Active Directory Hardening | medium | Yes | No |
| [`advancedelkqueries`](https://tryhackme.com/r/room/advancedelkqueries) | walkthrough | Elastic: Query Languages | medium | No | No |
| [`sast`](https://tryhackme.com/r/room/sast) | walkthrough | SAST | medium | Yes | No |
| [`networkdevicehardening`](https://tryhackme.com/r/room/networkdevicehardening) | walkthrough | Network Device Hardening | medium | Yes | No |
| [`securesolacodersintra`](https://tryhackme.com/r/room/securesolacodersintra) | challenge | Intranet | medium | No | No |
| [`threatintelligenceforsoc`](https://tryhackme.com/r/room/threatintelligenceforsoc) | walkthrough | Threat Intelligence for SOC | medium | No | No |
| [`antireverseengineering`](https://tryhackme.com/r/room/antireverseengineering) | walkthrough | Anti-Reverse Engineering | medium | No | No |
| [`raceconditions`](https://tryhackme.com/r/room/raceconditions) | challenge | Race Conditions Challenge | medium | No | No |
| [`vulnerabilitymanagementkj`](https://tryhackme.com/r/room/vulnerabilitymanagementkj) | walkthrough | Vulnerability Management | medium | Yes | No |
| [`advanceddynamicanalysis`](https://tryhackme.com/r/room/advanceddynamicanalysis) | walkthrough | Dynamic Analysis: Debugging | medium | No | No |
| [`soar`](https://tryhackme.com/r/room/soar) | walkthrough | Introduction to SOAR | medium | Yes | No |
| [`prioritise`](https://tryhackme.com/r/room/prioritise) | challenge | Prioritise | medium | No | No |
| [`linuxsystemhardening`](https://tryhackme.com/r/room/linuxsystemhardening) | walkthrough | Linux System Hardening | medium | Yes | No |
| [`obscured`](https://tryhackme.com/r/room/obscured) | challenge | Obscure | medium | No | No |
| [`basicdynamicanalysis`](https://tryhackme.com/r/room/basicdynamicanalysis) | walkthrough | Basic Dynamic Analysis | medium | No | No |
| [`services`](https://tryhackme.com/r/room/services) | challenge | Services | medium | No | No |
| [`weaponizingvulnerabilities`](https://tryhackme.com/r/room/weaponizingvulnerabilities) | walkthrough | Weaponizing Vulnerabilities | medium | Yes | No |
| [`boogeyman1`](https://tryhackme.com/r/room/boogeyman1) | walkthrough | Boogeyman 1 | medium | Yes | No |
| [`dastzap`](https://tryhackme.com/r/room/dastzap) | walkthrough | DAST | medium | Yes | No |
| [`xdrdefenseevasion`](https://tryhackme.com/r/room/xdrdefenseevasion) | walkthrough | XDR: Defense Evasion | medium | No | No |
| [`xdrexecution`](https://tryhackme.com/r/room/xdrexecution) | walkthrough | XDR: Execution | medium | No | No |
| [`xdrprivesc`](https://tryhackme.com/r/room/xdrprivesc) | walkthrough | XDR: Privilege Escalation | medium | No | No |
| [`xdrlateralmovement`](https://tryhackme.com/r/room/xdrlateralmovement) | walkthrough | XDR: Lateral Movement | medium | No | No |
| [`devie`](https://tryhackme.com/r/room/devie) | challenge | Devie | medium | No | No |
| [`atomicredteam`](https://tryhackme.com/r/room/atomicredteam) | walkthrough | Atomic Red Team | medium | No | No |
| [`networksecurityprotocols`](https://tryhackme.com/r/room/networksecurityprotocols) | walkthrough | Network Security Protocols | medium | Yes | No |
| [`auroraedr`](https://tryhackme.com/r/room/auroraedr) | walkthrough | Aurora EDR | medium | No | No |
| [`unattended`](https://tryhackme.com/r/room/unattended) | walkthrough | Unattended | medium | Yes | No |
| [`localpotato`](https://tryhackme.com/r/room/localpotato) | walkthrough | LocalPotato | medium | No | No |
| [`tardigrade`](https://tryhackme.com/r/room/tardigrade) | walkthrough | Tardigrade | medium | No | No |
| [`staticanalysis1`](https://tryhackme.com/r/room/staticanalysis1) | walkthrough | Basic Static Analysis | medium | No | No |
| [`cryptographyintro`](https://tryhackme.com/r/room/cryptographyintro) | walkthrough | Introduction to Cryptography | medium | Yes | No |
| [`eavesdropper`](https://tryhackme.com/r/room/eavesdropper) | challenge | Eavesdropper | medium | No | No |
| [`malbuster`](https://tryhackme.com/r/room/malbuster) | walkthrough | MalBuster | medium | No | No |
| [`owaspapisecuritytop10d0`](https://tryhackme.com/r/room/owaspapisecuritytop10d0) | walkthrough | OWASP API Security Top 10 - 2 | medium | Yes | No |
| [`owaspapisecuritytop105w`](https://tryhackme.com/r/room/owaspapisecuritytop105w) | walkthrough | OWASP API Security Top 10 - 1 | medium | Yes | No |
| [`sighunt`](https://tryhackme.com/r/room/sighunt) | challenge | SigHunt | medium | No | No |
| [`sigma`](https://tryhackme.com/r/room/sigma) | walkthrough | Sigma | medium | No | No |
| [`newhireoldartifacts`](https://tryhackme.com/r/room/newhireoldartifacts) | challenge | New Hire Old Artifacts | medium | No | No |
| [`tacticaldetection`](https://tryhackme.com/r/room/tacticaldetection) | walkthrough | Tactical Detection | medium | No | No |
| [`registry4n6`](https://tryhackme.com/r/room/registry4n6) | walkthrough | Secret Recipe | medium | Yes | No |
| [`warzonetwo`](https://tryhackme.com/r/room/warzonetwo) | challenge | Warzone 2 | medium | No | No |
| [`dissectingpeheaders`](https://tryhackme.com/r/room/dissectingpeheaders) | walkthrough | Dissecting PE Headers | medium | No | No |
| [`tempestincident`](https://tryhackme.com/r/room/tempestincident) | challenge | Tempest | medium | Yes | No |
| [`volatility`](https://tryhackme.com/r/room/volatility) | walkthrough | Volatility | medium | Yes | No |
| [`printnightmarec3kj`](https://tryhackme.com/r/room/printnightmarec3kj) | challenge | PrintNightmare, thrice! | medium | No | No |
| [`investigatingwithelk101`](https://tryhackme.com/r/room/investigatingwithelk101) | walkthrough | Elastic Stack: The Basics | medium | Yes | No |
| [`posheclipse`](https://tryhackme.com/r/room/posheclipse) | challenge | PS Eclipse | medium | No | No |
| [`templates`](https://tryhackme.com/r/room/templates) | challenge | Templates | medium | No | No |
| [`warzoneone`](https://tryhackme.com/r/room/warzoneone) | challenge | Warzone 1 | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/warzoneone/README.md) |
| [`investigatingwithsplunk`](https://tryhackme.com/r/room/investigatingwithsplunk) | challenge | Investigating with Splunk | medium | Yes | No |
| [`itsybitsy`](https://tryhackme.com/r/room/itsybitsy) | challenge | ItsyBitsy | medium | Yes | No |
| [`benign`](https://tryhackme.com/r/room/benign) | challenge | Benign | medium | Yes | No |
| [`dx1libertyislandplde`](https://tryhackme.com/r/room/dx1libertyislandplde) | challenge | DX1: Liberty Island | medium | No | No |
| [`wiresharktrafficanalysis`](https://tryhackme.com/r/room/wiresharktrafficanalysis) | walkthrough | Wireshark: Traffic Analysis | medium | Yes | No |
| [`opencti`](https://tryhackme.com/r/room/opencti) | walkthrough | OpenCTI | medium | Yes | No |
| [`vulnnetendgame`](https://tryhackme.com/r/room/vulnnetendgame) | challenge | VulnNet: Endgame | medium | No | No |
| [`avevasionshellcode`](https://tryhackme.com/r/room/avevasionshellcode) | walkthrough | AV Evasion: Shellcode | medium | No | No |
| [`credharvesting`](https://tryhackme.com/r/room/credharvesting) | walkthrough | Credentials Harvesting | medium | Yes | No |
| [`obfuscationprinciples`](https://tryhackme.com/r/room/obfuscationprinciples) | walkthrough | Obfuscation Principles | medium | No | No |
| [`signatureevasion`](https://tryhackme.com/r/room/signatureevasion) | walkthrough | Signature Evasion | medium | No | No |
| [`brim`](https://tryhackme.com/r/room/brim) | walkthrough | Brim | medium | Yes | No |
| [`velociraptorhp`](https://tryhackme.com/r/room/velociraptorhp) | walkthrough | Velociraptor | medium | Yes | No |
| [`ettubrute`](https://tryhackme.com/r/room/ettubrute) | challenge | Brute | medium | No | No |
| [`zeekbroexercises`](https://tryhackme.com/r/room/zeekbroexercises) | challenge | Zeek Exercises | medium | Yes | No |
| [`zeekbro`](https://tryhackme.com/r/room/zeekbro) | walkthrough | Zeek | medium | Yes | No |
| [`windowslocalpersistence`](https://tryhackme.com/r/room/windowslocalpersistence) | walkthrough | Windows Local Persistence | medium | Yes | No |
| [`olympusroom`](https://tryhackme.com/r/room/olympusroom) | challenge | Olympus | medium | No | No |
| [`securesdlc`](https://tryhackme.com/r/room/securesdlc) | walkthrough | SSDLC | medium | Yes | No |
| [`follinamsdt`](https://tryhackme.com/r/room/follinamsdt) | walkthrough | Follina MSDT | medium | No | No |
| [`annie`](https://tryhackme.com/r/room/annie) | challenge | Annie | medium | No | No |
| [`windowsprivesc20`](https://tryhackme.com/r/room/windowsprivesc20) | walkthrough | Windows Privilege Escalation | medium | Yes | No |
| [`frankandherbytryagain`](https://tryhackme.com/r/room/frankandherbytryagain) | challenge | Frank and Herby try again..... | medium | No | No |
| [`monitoringevasion`](https://tryhackme.com/r/room/monitoringevasion) | walkthrough | Evading Logging and Monitoring | medium | No | No |
| [`linuxforensics`](https://tryhackme.com/r/room/linuxforensics) | walkthrough | Linux Forensics | medium | Yes | No |
| [`introductiontodevsecops`](https://tryhackme.com/r/room/introductiontodevsecops) | walkthrough | Introduction to DevSecOps | medium | Yes | No |
| [`biblioteca`](https://tryhackme.com/r/room/biblioteca) | challenge | Biblioteca | medium | No | No |
| [`kubernetesforyouly`](https://tryhackme.com/r/room/kubernetesforyouly) | challenge | Kubernetes for Everyone | medium | No | No |
| [`intromalwareanalysis`](https://tryhackme.com/r/room/intromalwareanalysis) | walkthrough | Intro to Malware Analysis | medium | Yes | No |
| [`kape`](https://tryhackme.com/r/room/kape) | walkthrough | KAPE | medium | Yes | No |
| [`printnightmarehpzqlp8`](https://tryhackme.com/r/room/printnightmarehpzqlp8) | walkthrough | PrintNightmare | medium | No | No |
| [`pwn101`](https://tryhackme.com/r/room/pwn101) | challenge | PWN101 | medium | No | No |
| [`wazuhct`](https://tryhackme.com/r/room/wazuhct) | walkthrough | Wazuh | medium | Yes | No |
| [`idsevasion`](https://tryhackme.com/r/room/idsevasion) | walkthrough | Intrusion Detection  | medium | No | No |
| [`misp`](https://tryhackme.com/r/room/misp) | walkthrough | MISP | medium | Yes | No |
| [`livingofftheland`](https://tryhackme.com/r/room/livingofftheland) | walkthrough | Living Off the Land | medium | No | No |
| [`ollie`](https://tryhackme.com/r/room/ollie) | challenge | Ollie | medium | No | No |
| [`snortchallenges1`](https://tryhackme.com/r/room/snortchallenges1) | challenge | Snort Challenge - The Basics | medium | Yes | No |
| [`thehiveproject`](https://tryhackme.com/r/room/thehiveproject) | walkthrough | TheHive Project | medium | Yes | No |
| [`splunk201`](https://tryhackme.com/r/room/splunk201) | walkthrough | Incident Handling With Splunk | medium | Yes | No |
| [`bypassinguac`](https://tryhackme.com/r/room/bypassinguac) | walkthrough | Bypassing UAC | medium | No | No |
| [`nappingis1337`](https://tryhackme.com/r/room/nappingis1337) | challenge | Napping | medium | No | No |
| [`snortchallenges2`](https://tryhackme.com/r/room/snortchallenges2) | challenge | Snort Challenge - Live Attacks | medium | Yes | No |
| [`snort`](https://tryhackme.com/r/room/snort) | walkthrough | Snort | medium | Yes | No |
| [`biteme`](https://tryhackme.com/r/room/biteme) | challenge | biteme | medium | No | No |
| [`introtoc2`](https://tryhackme.com/r/room/introtoc2) | walkthrough | Intro to C2 | medium | Yes | No |
| [`ohmyweb`](https://tryhackme.com/r/room/ohmyweb) | challenge | Oh My WebServer | medium | No | No |
| [`redteamnetsec`](https://tryhackme.com/r/room/redteamnetsec) | walkthrough | Network Security Solutions | medium | No | No |
| [`windowsinternals`](https://tryhackme.com/r/room/windowsinternals) | walkthrough | Windows Internals | medium | No | No |
| [`adcertificatetemplates`](https://tryhackme.com/r/room/adcertificatetemplates) | walkthrough | AD Certificate Templates | medium | No | No |
| [`windowsforensics2`](https://tryhackme.com/r/room/windowsforensics2) | walkthrough | Windows Forensics 2 | medium | Yes | No |
| [`solar`](https://tryhackme.com/r/room/solar) | walkthrough | Solar, exploiting log4j | medium | No | No |
| [`redteamfirewalls`](https://tryhackme.com/r/room/redteamfirewalls) | walkthrough | Firewalls | medium | No | No |
| [`ret2libc`](https://tryhackme.com/r/room/ret2libc) | walkthrough | ret2libc | medium | No | No |
| [`lumberjackturtle`](https://tryhackme.com/r/room/lumberjackturtle) | challenge | Lumberjack Turtle | medium | No | No |
| [`windowsforensics1`](https://tryhackme.com/r/room/windowsforensics1) | walkthrough | Windows Forensics 1 | medium | Yes | No |
| [`hamlet`](https://tryhackme.com/r/room/hamlet) | challenge | Hamlet | medium | No | No |
| [`redteamthreatintel`](https://tryhackme.com/r/room/redteamthreatintel) | walkthrough | Red Team Threat Intel | medium | Yes | No |
| [`contiransomwarehgh`](https://tryhackme.com/r/room/contiransomwarehgh) | challenge | Conti | medium | No | No |
| [`weaponization`](https://tryhackme.com/r/room/weaponization) | walkthrough | Weaponization  | medium | Yes | No |
| [`road`](https://tryhackme.com/r/room/road) | challenge | Road | medium | No | No |
| [`c2carnage`](https://tryhackme.com/r/room/c2carnage) | challenge | Carnage | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/c2carnage/README.md) |
| [`windowsreversingintro`](https://tryhackme.com/r/room/windowsreversingintro) | walkthrough | Windows Reversing Intro | medium | No | No |
| [`opsec`](https://tryhackme.com/r/room/opsec) | walkthrough | Red Team OPSEC | medium | Yes | No |
| [`cybercrafted`](https://tryhackme.com/r/room/cybercrafted) | challenge | CyberCrafted | medium | No | No |
| [`revilcorp`](https://tryhackme.com/r/room/revilcorp) | challenge | REvil Corp | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/revilcorp/README.md) |
| [`containme1`](https://tryhackme.com/r/room/containme1) | challenge | ContainMe | medium | No | No |
| [`phishingyl`](https://tryhackme.com/r/room/phishingyl) | walkthrough | Phishing | medium | Yes | No |
| [`labyrinth8llv`](https://tryhackme.com/r/room/labyrinth8llv) | challenge | Minotaur's Labyrinth | medium | No | No |
| [`frankandherby`](https://tryhackme.com/r/room/frankandherby) | challenge | Frank & Herby make an app | medium | No | No |
| [`zeno`](https://tryhackme.com/r/room/zeno) | challenge | Zeno | medium | No | No |
| [`linprivesc`](https://tryhackme.com/r/room/linprivesc) | walkthrough | Linux Privilege Escalation | medium | Yes | No |
| [`btredlinejoxr3d`](https://tryhackme.com/r/room/btredlinejoxr3d) | walkthrough | Redline | medium | Yes | No |
| [`nmap03`](https://tryhackme.com/r/room/nmap03) | walkthrough | Nmap Advanced Port Scans | medium | Yes | No |
| [`nmap04`](https://tryhackme.com/r/room/nmap04) | walkthrough | Nmap Post Port Scans | medium | Yes | No |
| [`protocolsandservers2`](https://tryhackme.com/r/room/protocolsandservers2) | walkthrough | Protocols and Servers 2 | medium | Yes | No |
| [`mastermindsxlq`](https://tryhackme.com/r/room/mastermindsxlq) | challenge | Masterminds | medium | No | No |
| [`introductiontohoneypots`](https://tryhackme.com/r/room/introductiontohoneypots) | walkthrough | Introduction To Honeypots | medium | No | No |
| [`sqlinjectionlm`](https://tryhackme.com/r/room/sqlinjectionlm) | walkthrough | SQL Injection | medium | Yes | No |
| [`fileinc`](https://tryhackme.com/r/room/fileinc) | walkthrough | File Inclusion | medium | Yes | No |
| [`lockdown`](https://tryhackme.com/r/room/lockdown) | challenge | Lockdown | medium | No | No |
| [`palsforlife`](https://tryhackme.com/r/room/palsforlife) | challenge | PalsForLife | medium | No | No |
| [`empline`](https://tryhackme.com/r/room/empline) | challenge | Empline | medium | No | No |
| [`hipflask`](https://tryhackme.com/r/room/hipflask) | walkthrough | Hip Flask | medium | No | No |
| [`fortress`](https://tryhackme.com/r/room/fortress) | challenge | Fortress | medium | No | No |
| [`win64assembly`](https://tryhackme.com/r/room/win64assembly) | walkthrough | Windows x64 Assembly | medium | No | No |
| [`dunklematerieptxc9`](https://tryhackme.com/r/room/dunklematerieptxc9) | challenge | Dunkle Materie | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/dunklematerieptxc9/README.md) |
| [`chronicle`](https://tryhackme.com/r/room/chronicle) | challenge | Chronicle | medium | No | No |
| [`superspamr`](https://tryhackme.com/r/room/superspamr) | challenge | Super-Spam | medium | No | No |
| [`powershellforpentesters`](https://tryhackme.com/r/room/powershellforpentesters) | walkthrough | PowerShell for Pentesters | medium | No | No |
| [`cmspit`](https://tryhackme.com/r/room/cmspit) | challenge | CMSpit | medium | No | No |
| [`vulnnetactive`](https://tryhackme.com/r/room/vulnnetactive) | challenge | VulnNet: Active | medium | No | No |
| [`sweettoothinc`](https://tryhackme.com/r/room/sweettoothinc) | challenge | Sweettooth Inc. | medium | No | No |
| [`metamorphosis`](https://tryhackme.com/r/room/metamorphosis) | challenge | Metamorphosis | medium | No | No |
| [`raz0rblack`](https://tryhackme.com/r/room/raz0rblack) | challenge | RazorBlack | medium | No | No |
| [`linuxfunctionhooking`](https://tryhackme.com/r/room/linuxfunctionhooking) | walkthrough | Linux Function Hooking | medium | No | No |
| [`coldvvars`](https://tryhackme.com/r/room/coldvvars) | challenge | Cold VVars | medium | No | No |
| [`splunk3zs`](https://tryhackme.com/r/room/splunk3zs) | walkthrough | Splunk 3 | medium | No | No |
| [`thatstheticket`](https://tryhackme.com/r/room/thatstheticket) | challenge | That's The Ticket | medium | No | No |
| [`linuxserverforensics`](https://tryhackme.com/r/room/linuxserverforensics) | walkthrough | Linux Server Forensics  | medium | No | No |
| [`autopsy2ze0`](https://tryhackme.com/r/room/autopsy2ze0) | challenge | Disk Analysis & Autopsy | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/autopsy2ze0/README.md) |
| [`splunk2gcd5`](https://tryhackme.com/r/room/splunk2gcd5) | walkthrough | Splunk 2 | medium | Yes | No |
| [`sqhell`](https://tryhackme.com/r/room/sqhell) | challenge | SQHell | medium | No | No |
| [`redstoneonecarat`](https://tryhackme.com/r/room/redstoneonecarat) | challenge | Red Stone One Carat | medium | No | No |
| [`binaryheaven`](https://tryhackme.com/r/room/binaryheaven) | challenge | Binary Heaven | medium | No | No |
| [`tshark`](https://tryhackme.com/r/room/tshark) | walkthrough | TShark | medium | No | No |
| [`unstabletwin`](https://tryhackme.com/r/room/unstabletwin) | challenge | Unstable Twin | medium | No | No |
| [`vulnnetdotjar`](https://tryhackme.com/r/room/vulnnetdotjar) | challenge | VulnNet: dotjar | medium | No | No |
| [`cooctusadventures`](https://tryhackme.com/r/room/cooctusadventures) | challenge | Cooctus Stories | medium | No | No |
| [`learnssti`](https://tryhackme.com/r/room/learnssti) | walkthrough | SSTI | medium | No | No |
| [`allsignspoint2pwnage`](https://tryhackme.com/r/room/allsignspoint2pwnage) | challenge | AllSignsPoint2Pwnage | medium | No | No |
| [`vulnnetdotpy`](https://tryhackme.com/r/room/vulnnetdotpy) | challenge | VulnNet: dotpy | medium | No | No |
| [`debug`](https://tryhackme.com/r/room/debug) | challenge | Debug | medium | No | No |
| [`safezone`](https://tryhackme.com/r/room/safezone) | challenge | SafeZone | medium | No | No |
| [`pylonzf`](https://tryhackme.com/r/room/pylonzf) | challenge | pyLon | medium | No | No |
| [`somesint`](https://tryhackme.com/r/room/somesint) | walkthrough | KaffeeSec - SoMeSINT | medium | No | No |
| [`attackingics2`](https://tryhackme.com/r/room/attackingics2) | challenge | Attacking ICS Plant #2 | medium | No | No |
| [`vulnnet1`](https://tryhackme.com/r/room/vulnnet1) | challenge | VulnNet | medium | No | No |
| [`tokyoghoul666`](https://tryhackme.com/r/room/tokyoghoul666) | challenge | Tokyo Ghoul | medium | No | No |
| [`broker`](https://tryhackme.com/r/room/broker) | challenge | broker | medium | No | No |
| [`wekorra`](https://tryhackme.com/r/room/wekorra) | challenge | Wekor | medium | No | No |
| [`lunizzctfnd`](https://tryhackme.com/r/room/lunizzctfnd) | challenge | Lunizz CTF | medium | No | No |
| [`watcher`](https://tryhackme.com/r/room/watcher) | challenge | Watcher | medium | No | No |
| [`inferno`](https://tryhackme.com/r/room/inferno) | challenge | Inferno | medium | No | No |
| [`investigatingwindows2`](https://tryhackme.com/r/room/investigatingwindows2) | challenge | Investigating Windows 2.0 | medium | No | No |
| [`investigatingwindows3`](https://tryhackme.com/r/room/investigatingwindows3) | challenge | Investigating Windows 3.x | medium | No | No |
| [`classicpasswd`](https://tryhackme.com/r/room/classicpasswd) | challenge | Classic Passwd | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/classicpasswd/README.md) |
| [`madeyescastle`](https://tryhackme.com/r/room/madeyescastle) | challenge | Madeye's Castle | medium | No | No |
| [`keldagrim`](https://tryhackme.com/r/room/keldagrim) | challenge | Keldagrim | medium | No | No |
| [`nahamstore`](https://tryhackme.com/r/room/nahamstore) | challenge | NahamStore | medium | No | No |
| [`linuxagency`](https://tryhackme.com/r/room/linuxagency) | walkthrough | Linux Agency | medium | No | No |
| [`battery`](https://tryhackme.com/r/room/battery) | challenge | battery | medium | No | No |
| [`crackthehashlevel2`](https://tryhackme.com/r/room/crackthehashlevel2) | challenge | Crack The Hash Level 2 | medium | No | No |
| [`overpass3hosting`](https://tryhackme.com/r/room/overpass3hosting) | challenge | Overpass 3 -  Hosting | medium | No | No |
| [`windowseventlogs`](https://tryhackme.com/r/room/windowseventlogs) | walkthrough | Windows Event Logs | medium | Yes | No |
| [`unbakedpie`](https://tryhackme.com/r/room/unbakedpie) | challenge | Unbaked Pie | medium | No | No |
| [`catregex`](https://tryhackme.com/r/room/catregex) | walkthrough | Regular Expressions | medium | No | No |
| [`bookstoreoc`](https://tryhackme.com/r/room/bookstoreoc) | challenge | Bookstore | medium | No | No |
| [`dockerrodeo`](https://tryhackme.com/r/room/dockerrodeo) | walkthrough | The Docker Rodeo | medium | No | No |
| [`mitre`](https://tryhackme.com/r/room/mitre) | walkthrough | MITRE | medium | Yes | No |
| [`dllhijacking`](https://tryhackme.com/r/room/dllhijacking) | walkthrough | DLL HIJACKING | medium | No | No |
| [`theserverfromhell`](https://tryhackme.com/r/room/theserverfromhell) | challenge | The Server From Hell | medium | No | No |
| [`nerdherd`](https://tryhackme.com/r/room/nerdherd) | challenge | NerdHerd | medium | No | No |
| [`undiscoveredup`](https://tryhackme.com/r/room/undiscoveredup) | challenge | Undiscovered | medium | No | No |
| [`0day`](https://tryhackme.com/r/room/0day) | challenge | 0day | medium | No | No |
| [`marketplace`](https://tryhackme.com/r/room/marketplace) | challenge | The Marketplace | medium | No | No |
| [`csp`](https://tryhackme.com/r/room/csp) | walkthrough | Content Security Policy | medium | No | No |
| [`revenge`](https://tryhackme.com/r/room/revenge) | challenge | Revenge | medium | No | No |
| [`toc2`](https://tryhackme.com/r/room/toc2) | challenge | toc2 | medium | No | No |
| [`mnemonic`](https://tryhackme.com/r/room/mnemonic) | challenge | Mnemonic | medium | No | No |
| [`aster`](https://tryhackme.com/r/room/aster) | challenge | Aster | medium | No | No |
| [`ctfonepiece65`](https://tryhackme.com/r/room/ctfonepiece65) | challenge | One Piece | medium | No | No |
| [`encryptioncrypto101`](https://tryhackme.com/r/room/encryptioncrypto101) | walkthrough | Encryption - Crypto 101 | medium | Yes | No |
| [`jacobtheboss`](https://tryhackme.com/r/room/jacobtheboss) | challenge | Jacob the Boss | medium | No | No |
| [`ghizerctf`](https://tryhackme.com/r/room/ghizerctf) | challenge | Ghizer | medium | No | No |
| [`androidhacking101`](https://tryhackme.com/r/room/androidhacking101) | walkthrough | Android Hacking 101 | medium | No | No |
| [`theblobblog`](https://tryhackme.com/r/room/theblobblog) | challenge | The Blob Blog | medium | No | No |
| [`wwbuddy`](https://tryhackme.com/r/room/wwbuddy) | challenge | WWBuddy | medium | No | No |
| [`relevant`](https://tryhackme.com/r/room/relevant) | challenge | Relevant | medium | No | No |
| [`lookingglass`](https://tryhackme.com/r/room/lookingglass) | challenge | Looking Glass | medium | No | No |
| [`harder`](https://tryhackme.com/r/room/harder) | challenge | harder | medium | No | No |
| [`recovery`](https://tryhackme.com/r/room/recovery) | challenge | Recovery | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/recovery/README.md) |
| [`blog`](https://tryhackme.com/r/room/blog) | challenge | Blog | medium | No | No |
| [`hashingcrypto101`](https://tryhackme.com/r/room/hashingcrypto101) | walkthrough | Hashing - Crypto 101 | medium | Yes | No |
| [`windows10privesc`](https://tryhackme.com/r/room/windows10privesc) | walkthrough | Windows PrivEsc | medium | No | No |
| [`linuxprivescarena`](https://tryhackme.com/r/room/linuxprivescarena) | walkthrough | Linux PrivEsc Arena | medium | No | No |
| [`kothhackers`](https://tryhackme.com/r/room/kothhackers) | challenge | KoTH Hackers | medium | No | No |
| [`haskhell`](https://tryhackme.com/r/room/haskhell) | challenge | HaskHell | medium | No | No |
| [`mindgames`](https://tryhackme.com/r/room/mindgames) | challenge | Mindgames | medium | No | No |
| [`wonderland`](https://tryhackme.com/r/room/wonderland) | challenge | Wonderland | medium | No | No |
| [`peakhill`](https://tryhackme.com/r/room/peakhill) | challenge | Peak Hill | medium | No | No |
| [`gatekeeper`](https://tryhackme.com/r/room/gatekeeper) | challenge | Gatekeeper | medium | No | No |
| [`linuxprivesc`](https://tryhackme.com/r/room/linuxprivesc) | walkthrough | Linux PrivEsc | medium | Yes | No |
| [`jvmreverseengineering`](https://tryhackme.com/r/room/jvmreverseengineering) | challenge | JVM Reverse Engineering | medium | No | No |
| [`anonymous`](https://tryhackme.com/r/room/anonymous) | challenge | Anonymous | medium | No | No |
| [`theimpossiblechallenge`](https://tryhackme.com/r/room/theimpossiblechallenge) | challenge | The Impossible Challenge | medium | No | No |
| [`convertmyvideo`](https://tryhackme.com/r/room/convertmyvideo) | challenge | ConvertMyVideo | medium | No | No |
| [`windowsprivescarena`](https://tryhackme.com/r/room/windowsprivescarena) | walkthrough | Windows PrivEsc Arena | medium | No | No |
| [`cicada3301vol1`](https://tryhackme.com/r/room/cicada3301vol1) | walkthrough | Cicada-3301 Vol:1 | medium | No | No |
| [`nax`](https://tryhackme.com/r/room/nax) | challenge | Nax | medium | No | No |
| [`dogcat`](https://tryhackme.com/r/room/dogcat) | challenge | dogcat | medium | No | No |
| [`attacktivedirectory`](https://tryhackme.com/r/room/attacktivedirectory) | challenge | Attacktive Directory | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/attacktivedirectory/README.md) |
| [`hackpark`](https://tryhackme.com/r/room/hackpark) | walkthrough | HackPark | medium | Yes | No |
| [`rfirmware`](https://tryhackme.com/r/room/rfirmware) | walkthrough | Dumping Router Firmware | medium | No | No |
| [`nonamectf`](https://tryhackme.com/r/room/nonamectf) | challenge | NoNameCTF | medium | No | No |
| [`willow`](https://tryhackme.com/r/room/willow) | challenge | Willow | medium | No | No |
| [`hackernote`](https://tryhackme.com/r/room/hackernote) | walkthrough | hackerNote | medium | No | No |
| [`cmess`](https://tryhackme.com/r/room/cmess) | challenge | CMesS | medium | No | No |
| [`binex`](https://tryhackme.com/r/room/binex) | challenge | Binex | medium | No | No |
| [`ctfcollectionvol2`](https://tryhackme.com/r/room/ctfcollectionvol2) | challenge | CTF collection Vol.2 | medium | No | No |
| [`basicmalwarere`](https://tryhackme.com/r/room/basicmalwarere) | challenge | Basic Malware RE | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/basicmalwarere/README.md) |
| [`jokerctf`](https://tryhackme.com/r/room/jokerctf) | challenge | HA Joker CTF | medium | No | No |
| [`scripting`](https://tryhackme.com/r/room/scripting) | challenge | Scripting | medium | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/scripting/README.md) |
| [`biohazard`](https://tryhackme.com/r/room/biohazard) | challenge | Biohazard | medium | No | No |
| [`breakit`](https://tryhackme.com/r/room/breakit) | challenge | Break it | medium | No | No |
| [`brainstorm`](https://tryhackme.com/r/room/brainstorm) | challenge | Brainstorm | medium | No | No |
| [`bsidesgtdevelpy`](https://tryhackme.com/r/room/bsidesgtdevelpy) | challenge | Develpy | medium | No | No |
| [`boilerctf2`](https://tryhackme.com/r/room/boilerctf2) | challenge | Boiler CTF | medium | No | No |
| [`stuxctf`](https://tryhackme.com/r/room/stuxctf) | challenge | StuxCTF | medium | No | No |
| [`ultratech1`](https://tryhackme.com/r/room/ultratech1) | challenge | UltraTech | medium | No | No |
| [`goldeneye`](https://tryhackme.com/r/room/goldeneye) | challenge | GoldenEye | medium | No | No |
| [`mrrobot`](https://tryhackme.com/r/room/mrrobot) | challenge | Mr Robot CTF | medium | No | No |

</details>

<details>
<summary><b>🔴 Hard Rooms (115 rooms)</b> — Click to expand / collapse</summary>

| Code | Type | Title | Difficulty | Did I Complete the Room? | Do I Have the Writeup? |
| :--- | :--- | :--- | :--- | :---: | :---: |
| [`rubberstamp`](https://tryhackme.com/r/room/rubberstamp) | challenge | Rubber Stamp | hard | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/rubberstamp/README.md) |
| [`nginxcve2026123007`](https://tryhackme.com/r/room/nginxcve2026123007) | walkthrough | nginx: CVE-2026-123007 | hard | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/nginxcve2026123007/README.md) |
| [`attackingenterprisewifi`](https://tryhackme.com/r/room/attackingenterprisewifi) | walkthrough | Attacking Enterprise Wi-Fi | hard | No | No |
| [`operationreroute`](https://tryhackme.com/r/room/operationreroute) | challenge | Operation Reroute | hard | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/operationreroute/README.md) |
| [`deadendpoint`](https://tryhackme.com/r/room/deadendpoint) | challenge | Dead Endpoint | hard | No | No |
| [`attackingwpa3androgueaccesspoints`](https://tryhackme.com/r/room/attackingwpa3androgueaccesspoints) | walkthrough | Attacking WPA3 and Rogue Access Points | hard | No | No |
| [`detectingpersistentdllattacks`](https://tryhackme.com/r/room/detectingpersistentdllattacks) | walkthrough | Detecting Persistent DLL Attacks | hard | No | No |
| [`krbticketattacks`](https://tryhackme.com/r/room/krbticketattacks) | walkthrough | Silver, Golden, and Diamond Tickets Detection | hard | No | No |
| [`frankesqwen`](https://tryhackme.com/r/room/frankesqwen) | challenge | Frankesqwen | hard | No | No |
| [`hh-managementwantsaword-6bf3cc41`](https://tryhackme.com/r/room/hh-managementwantsaword-6bf3cc41) | challenge | Management Wants a Word | hard | No | No |
| [`detectmare`](https://tryhackme.com/r/room/detectmare) | challenge | DetectMare | hard | No | No |
| [`ironhold`](https://tryhackme.com/r/room/ironhold) | challenge | IronHold | hard | No | No |
| [`injectusix`](https://tryhackme.com/r/room/injectusix) | challenge | Injectus IX | hard | No | No |
| [`plantphotographer`](https://tryhackme.com/r/room/plantphotographer) | challenge | Plant Photographer | hard | No | No |
| [`operationendgame`](https://tryhackme.com/r/room/operationendgame) | challenge | Operation Endgame | hard | No | No |
| [`tapper`](https://tryhackme.com/r/room/tapper) | challenge | Azure: Tapper | hard | No | No |
| [`sq4-aoc2025-32LoZ4zePK`](https://tryhackme.com/r/room/sq4-aoc2025-32LoZ4zePK) | challenge | BreachBlocker Unlocker | hard | No | No |
| [`sq1-aoc2025-FzPnrt2SAu`](https://tryhackme.com/r/room/sq1-aoc2025-FzPnrt2SAu) | challenge | The Great Disappearing Act | hard | No | No |
| [`thelasttrial`](https://tryhackme.com/r/room/thelasttrial) | challenge | The Last Trial | hard | No | No |
| [`shockandsilence`](https://tryhackme.com/r/room/shockandsilence) | challenge | Shock and Silence | hard | No | No |
| [`crmsnatch`](https://tryhackme.com/r/room/crmsnatch) | challenge | CRM Snatch | hard | No | No |
| [`lostinramslation`](https://tryhackme.com/r/room/lostinramslation) | challenge | Lost in RAMslation | hard | No | No |
| [`elevatingmovement`](https://tryhackme.com/r/room/elevatingmovement) | challenge | Elevating Movement | hard | No | No |
| [`initialaccesspot`](https://tryhackme.com/r/room/initialaccesspot) | challenge | Initial Access Pot | hard | No | No |
| [`extract`](https://tryhackme.com/r/room/extract) | challenge | Extract | hard | No | No |
| [`contrabando`](https://tryhackme.com/r/room/contrabando) | challenge | Contrabando | hard | No | No |
| [`eventhorizonroom`](https://tryhackme.com/r/room/eventhorizonroom) | challenge | Event Horizon | hard | No | No |
| [`directorydfirroom`](https://tryhackme.com/r/room/directorydfirroom) | challenge | Directory | hard | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/directorydfirroom/README.md) |
| [`hfb1royalrouter`](https://tryhackme.com/r/room/hfb1royalrouter) | challenge | Royal Router | hard | No | No |
| [`hfb1sequeldump`](https://tryhackme.com/r/room/hfb1sequeldump) | challenge | Sequel Dump | hard | No | No |
| [`macosforensicsapplications`](https://tryhackme.com/r/room/macosforensicsapplications) | walkthrough | macOS Forensics: Applications | hard | No | No |
| [`hfb1precision`](https://tryhackme.com/r/room/hfb1precision) | challenge | Precision | hard | No | No |
| [`customtoolingviaburp`](https://tryhackme.com/r/room/customtoolingviaburp) | walkthrough | Custom Tooling using Burp | hard | No | No |
| [`ledger`](https://tryhackme.com/r/room/ledger) | challenge | Ledger | hard | No | No |
| [`moebius`](https://tryhackme.com/r/room/moebius) | challenge | Moebius | hard | No | No |
| [`macosforensicsartefacts`](https://tryhackme.com/r/room/macosforensicsartefacts) | walkthrough | macOS Forensics: Artefacts | hard | No | No |
| [`diskfiltration`](https://tryhackme.com/r/room/diskfiltration) | challenge | DiskFiltration | hard | No | No |
| [`attackingecboracles`](https://tryhackme.com/r/room/attackingecboracles) | walkthrough | Attacking ECB Oracles | hard | No | No |
| [`diskrupt`](https://tryhackme.com/r/room/diskrupt) | challenge | Diskrupt | hard | No | No |
| [`robots`](https://tryhackme.com/r/room/robots) | challenge | Robots | hard | No | No |
| [`fat32analysis`](https://tryhackme.com/r/room/fat32analysis) | walkthrough | FAT32 Analysis | hard | No | No |
| [`trypwnmetwo`](https://tryhackme.com/r/room/trypwnmetwo) | challenge | TryPwnMe Two | hard | No | No |
| [`adventofcyber24sidequest`](https://tryhackme.com/r/room/adventofcyber24sidequest) | challenge | Advent of Cyber '24 Side Quest | hard | No | No |
| [`hackback`](https://tryhackme.com/r/room/hackback) | challenge | Hack Back | hard | No | No |
| [`rabbitholeqq`](https://tryhackme.com/r/room/rabbitholeqq) | challenge | Rabbit Hole | hard | No | No |
| [`mountaineerlinux`](https://tryhackme.com/r/room/mountaineerlinux) | challenge | Mountaineer | hard | No | No |
| [`k2room`](https://tryhackme.com/r/room/k2room) | challenge | K2 | hard | No | No |
| [`dx2hellskitchen`](https://tryhackme.com/r/room/dx2hellskitchen) | challenge | DX2: Hell's Kitchen | hard | No | No |
| [`deadend`](https://tryhackme.com/r/room/deadend) | challenge | Dead End? | hard | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/deadend/README.md) |
| [`capturereturns`](https://tryhackme.com/r/room/capturereturns) | challenge | Capture Returns | hard | No | No |
| [`tryhack3mencryptionchallenge`](https://tryhackme.com/r/room/tryhack3mencryptionchallenge) | challenge | TryHack3M: TriCipher Summit | hard | No | No |
| [`burg3rbytes`](https://tryhackme.com/r/room/burg3rbytes) | challenge | TryHack3M: Burg3r Bytes | hard | No | No |
| [`elbandito`](https://tryhackme.com/r/room/elbandito) | challenge | El Bandito | hard | No | No |
| [`requestsmugglingbrowserdesync`](https://tryhackme.com/r/room/requestsmugglingbrowserdesync) | walkthrough | HTTP Browser Desync | hard | Yes | No |
| [`http2requestsmuggling`](https://tryhackme.com/r/room/http2requestsmuggling) | walkthrough | HTTP/2 Request Smuggling | hard | Yes | No |
| [`chrome`](https://tryhackme.com/r/room/chrome) | challenge | Chrome | hard | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/chrome/README.md) |
| [`exfilibur`](https://tryhackme.com/r/room/exfilibur) | challenge | Exfilibur | hard | No | No |
| [`resetui`](https://tryhackme.com/r/room/resetui) | challenge | Reset | hard | No | No |
| [`surfingyetiiscomingtotown`](https://tryhackme.com/r/room/surfingyetiiscomingtotown) | challenge | The Bandit Surfer | hard | No | No |
| [`adv3nt0fdbopsjcap`](https://tryhackme.com/r/room/adv3nt0fdbopsjcap) | challenge | The Return of the Yeti | hard | No | No |
| [`adventofcyber23sidequest`](https://tryhackme.com/r/room/adventofcyber23sidequest) | challenge | Advent of Cyber '23 Side Quest | hard | No | No |
| [`caldera`](https://tryhackme.com/r/room/caldera) | walkthrough | CALDERA | hard | No | No |
| [`fearsecond`](https://tryhackme.com/r/room/fearsecond) | challenge | Second | hard | No | No |
| [`dataxexfilt`](https://tryhackme.com/r/room/dataxexfilt) | walkthrough | Data Exfiltration | hard | No | No |
| [`seasurfer`](https://tryhackme.com/r/room/seasurfer) | challenge | Sea Surfer | hard | No | No |
| [`sandboxevasion`](https://tryhackme.com/r/room/sandboxevasion) | walkthrough | Sandbox Evasion | hard | No | No |
| [`plottedlms`](https://tryhackme.com/r/room/plottedlms) | challenge | Plotted-LMS | hard | No | No |
| [`abusingwindowsinternals`](https://tryhackme.com/r/room/abusingwindowsinternals) | walkthrough | Abusing Windows Internals | hard | No | No |
| [`runtimedetectionevasion`](https://tryhackme.com/r/room/runtimedetectionevasion) | walkthrough | Runtime Detection Evasion | hard | No | No |
| [`hackinghadoop`](https://tryhackme.com/r/room/hackinghadoop) | walkthrough | Hacking Hadoop | hard | No | No |
| [`plottedemr`](https://tryhackme.com/r/room/plottedemr) | challenge | Plotted-EMR | hard | No | No |
| [`passwordattacks`](https://tryhackme.com/r/room/passwordattacks) | walkthrough | Password Attacks | hard | Yes | No |
| [`squidgameroom`](https://tryhackme.com/r/room/squidgameroom) | challenge | Squid Game | hard | No | No |
| [`temple`](https://tryhackme.com/r/room/temple) | challenge | Temple | hard | No | No |
| [`uranium`](https://tryhackme.com/r/room/uranium) | challenge | Uranium CTF | hard | No | No |
| [`gamebuzz`](https://tryhackme.com/r/room/gamebuzz) | challenge | GameBuzz | hard | No | No |
| [`rocket`](https://tryhackme.com/r/room/rocket) | challenge | Rocket | hard | No | No |
| [`fusioncorp`](https://tryhackme.com/r/room/fusioncorp) | challenge | Fusion Corp | hard | No | No |
| [`yearofthejellyfish`](https://tryhackme.com/r/room/yearofthejellyfish) | challenge | Year of the Jellyfish | hard | No | No |
| [`m4tr1xexitdenied`](https://tryhackme.com/r/room/m4tr1xexitdenied) | challenge | M4tr1x: Exit Denied | hard | No | No |
| [`adana`](https://tryhackme.com/r/room/adana) | challenge | Different CTF | hard | No | No |
| [`enterprise`](https://tryhackme.com/r/room/enterprise) | challenge | Enterprise | hard | No | No |
| [`reloaded`](https://tryhackme.com/r/room/reloaded) | challenge | REloaded | hard | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/reloaded/README.md) |
| [`enterprize`](https://tryhackme.com/r/room/enterprize) | challenge | EnterPrize | hard | No | No |
| [`envizon`](https://tryhackme.com/r/room/envizon) | challenge | envizon | hard | No | No |
| [`yearoftheowl`](https://tryhackme.com/r/room/yearoftheowl) | challenge | Year of the Owl | hard | No | No |
| [`yearofthedog`](https://tryhackme.com/r/room/yearofthedog) | challenge | Year of the Dog | hard | No | No |
| [`misguidedghosts`](https://tryhackme.com/r/room/misguidedghosts) | challenge | Misguided Ghosts | hard | No | No |
| [`yearofthepig`](https://tryhackme.com/r/room/yearofthepig) | challenge | Year of the Pig | hard | No | No |
| [`zer0logon`](https://tryhackme.com/r/room/zer0logon) | walkthrough | Zero Logon | hard | Yes | No |
| [`motunui`](https://tryhackme.com/r/room/motunui) | challenge | Motunui | hard | No | No |
| [`forbusinessreasons`](https://tryhackme.com/r/room/forbusinessreasons) | challenge | For Business Reasons | hard | No | No |
| [`internal`](https://tryhackme.com/r/room/internal) | challenge | Internal | hard | No | No |
| [`spring`](https://tryhackme.com/r/room/spring) | challenge | Spring | hard | No | No |
| [`anonymousplayground`](https://tryhackme.com/r/room/anonymousplayground) | challenge | Anonymous Playground | hard | No | No |
| [`ra2`](https://tryhackme.com/r/room/ra2) | challenge | Ra 2 | hard | No | No |
| [`set`](https://tryhackme.com/r/room/set) | challenge | Set | hard | No | No |
| [`ra`](https://tryhackme.com/r/room/ra) | challenge | Ra | hard | No | No |
| [`davesblog`](https://tryhackme.com/r/room/davesblog) | challenge | Dave's Blog | hard | No | No |
| [`yotf`](https://tryhackme.com/r/room/yotf) | challenge | Year of the Fox | hard | No | No |
| [`carpediem1`](https://tryhackme.com/r/room/carpediem1) | challenge | Carpe Diem 1 | hard | No | No |
| [`pythonplayground`](https://tryhackme.com/r/room/pythonplayground) | challenge | Python Playground | hard | No | No |
| [`racetrackbank`](https://tryhackme.com/r/room/racetrackbank) | challenge | Racetrack Bank | hard | No | No |
| [`ironcorp`](https://tryhackme.com/r/room/ironcorp) | challenge | Iron Corp | hard | No | No |
| [`tempusfugitdurius`](https://tryhackme.com/r/room/tempusfugitdurius) | challenge | Tempus Fugit Durius | hard | No | No |
| [`brainpan`](https://tryhackme.com/r/room/brainpan) | challenge | Brainpan 1 | hard | No | No |
| [`cherryblossom`](https://tryhackme.com/r/room/cherryblossom) | challenge | CherryBlossom | hard | No | No |
| [`jack`](https://tryhackme.com/r/room/jack) | challenge | Jack | hard | No | No |
| [`dailybugle`](https://tryhackme.com/r/room/dailybugle) | challenge | Daily Bugle | hard | Yes | No |
| [`retro`](https://tryhackme.com/r/room/retro) | challenge | Retro | hard | No | No |
| [`hc0nchristmasctf`](https://tryhackme.com/r/room/hc0nchristmasctf) | challenge | hc0n Christmas CTF | hard | No | No |
| [`borderlands`](https://tryhackme.com/r/room/borderlands) | challenge | Borderlands | hard | No | No |
| [`adventuretime`](https://tryhackme.com/r/room/adventuretime) | challenge | Adventure Time | hard | No | No |
| [`forensics`](https://tryhackme.com/r/room/forensics) | challenge | Forensics  | hard | No | No |
| [`jurassicpark`](https://tryhackme.com/r/room/jurassicpark) | challenge | Jurassic Park | hard | No | No |

</details>

<details>
<summary><b>🟣 Insane Rooms (9 rooms)</b> — Click to expand / collapse</summary>

| Code | Type | Title | Difficulty | Did I Complete the Room? | Do I Have the Writeup? |
| :--- | :--- | :--- | :--- | :---: | :---: |
| [`cypheron`](https://tryhackme.com/r/room/cypheron) | challenge | Cypheron | insane | No | No |
| [`sq2-aoc2025-JxiOKUSD9R`](https://tryhackme.com/r/room/sq2-aoc2025-JxiOKUSD9R) | challenge | Scheme Catcher | insane | No | No |
| [`busyvimfrosteau`](https://tryhackme.com/r/room/busyvimfrosteau) | challenge | Frosteau Busy with Vim | insane | No | No |
| [`armageddon2r`](https://tryhackme.com/r/room/armageddon2r) | challenge | Snowy ARMageddon | insane | No | No |
| [`crocccrew`](https://tryhackme.com/r/room/crocccrew) | challenge | Crocc Crew | insane | No | No |
| [`osiris`](https://tryhackme.com/r/room/osiris) | challenge | Osiris | insane | No | No |
| [`inacave`](https://tryhackme.com/r/room/inacave) | challenge | You're in a cave  | insane | No | No |
| [`theseus`](https://tryhackme.com/r/room/theseus) | challenge | Theseus | insane | No | No |
| [`cct2019`](https://tryhackme.com/r/room/cct2019) | challenge | CCT2019 | insane | Yes | [Yes](https://github.com/MynameisKoi/CTF/blob/main/THM/cct2019/README.md) |

</details>

<details>
<summary><b>ℹ️ Info / Walkthrough Rooms (31 rooms)</b> — Click to expand / collapse</summary>

| Code | Type | Title | Difficulty | Did I Complete the Room? | Do I Have the Writeup? |
| :--- | :--- | :--- | :--- | :---: | :---: |
| [`aisecuritypathticketingevent`](https://tryhackme.com/r/room/aisecuritypathticketingevent) | walkthrough | AI Security Path Ticketing Event | info | Yes | No |
| [`hack2win`](https://tryhackme.com/r/room/hack2win) | walkthrough | Hack2Win: How you can grab extra tickets | info | Yes | No |
| [`training`](https://tryhackme.com/r/room/training) | walkthrough | Training Impact on Teams | info | Yes | No |
| [`papercut`](https://tryhackme.com/r/room/papercut) | walkthrough | PaperCut: CVE-2023-27350 | info | No | No |
| [`becomingafirstresponder`](https://tryhackme.com/r/room/becomingafirstresponder) | walkthrough | Becoming a First Responder | info | Yes | No |
| [`burpsuiterepeater`](https://tryhackme.com/r/room/burpsuiterepeater) | walkthrough | Burp Suite: Repeater | info | Yes | No |
| [`burpsuitebasics`](https://tryhackme.com/r/room/burpsuitebasics) | walkthrough | Burp Suite: The Basics | info | Yes | No |
| [`spring4shell`](https://tryhackme.com/r/room/spring4shell) | walkthrough | Spring4Shell: CVE-2022-22965 | info | No | No |
| [`dirtypipe`](https://tryhackme.com/r/room/dirtypipe) | walkthrough | Dirty Pipe: CVE-2022-0847 | info | No | No |
| [`pwnkit`](https://tryhackme.com/r/room/pwnkit) | walkthrough | Pwnkit: CVE-2021-4034 | info | No | No |
| [`securityawarenessintro`](https://tryhackme.com/r/room/securityawarenessintro) | walkthrough | Security Awareness | info | Yes | No |
| [`bypassdisablefunctions`](https://tryhackme.com/r/room/bypassdisablefunctions) | challenge | Bypass Disable Functions | info | No | No |
| [`principlesofsecurity`](https://tryhackme.com/r/room/principlesofsecurity) | walkthrough | Principles of Security | info | Yes | No |
| [`tickets1`](https://tryhackme.com/r/room/tickets1) | walkthrough | Learn and win prizes | info | Yes | No |
| [`windowsfundamentals3xzx`](https://tryhackme.com/r/room/windowsfundamentals3xzx) | walkthrough | Windows Fundamentals 3 | info | Yes | No |
| [`whatisnetworking`](https://tryhackme.com/r/room/whatisnetworking) | walkthrough | What is Networking? | info | Yes | No |
| [`osimodelzi`](https://tryhackme.com/r/room/osimodelzi) | walkthrough | OSI Model | info | Yes | No |
| [`packetsframes`](https://tryhackme.com/r/room/packetsframes) | walkthrough | Packets & Frames | info | Yes | No |
| [`introtolan`](https://tryhackme.com/r/room/introtolan) | walkthrough | Intro to LAN | info | Yes | No |
| [`extendingyournetwork`](https://tryhackme.com/r/room/extendingyournetwork) | walkthrough | Extending Your Network | info | Yes | No |
| [`polkit`](https://tryhackme.com/r/room/polkit) | walkthrough | Polkit: CVE-2021-3560 | info | No | No |
| [`windowsfundamentals2x0x`](https://tryhackme.com/r/room/windowsfundamentals2x0x) | walkthrough | Windows Fundamentals 2 | info | Yes | No |
| [`windowsfundamentals1xbx`](https://tryhackme.com/r/room/windowsfundamentals1xbx) | walkthrough | Windows Fundamentals 1 | info | Yes | No |
| [`linuxfundamentalspart3`](https://tryhackme.com/r/room/linuxfundamentalspart3) | walkthrough | Linux Fundamentals Part 3 | info | Yes | No |
| [`linuxfundamentalspart2`](https://tryhackme.com/r/room/linuxfundamentalspart2) | walkthrough | Linux Fundamentals Part 2 | info | Yes | No |
| [`overlayfs`](https://tryhackme.com/r/room/overlayfs) | walkthrough | OverlayFS - CVE-2021-3493 | info | No | No |
| [`sudovulnssamedit`](https://tryhackme.com/r/room/sudovulnssamedit) | walkthrough | Baron Samedit | info | No | No |
| [`historyofmalware`](https://tryhackme.com/r/room/historyofmalware) | walkthrough | History of Malware | info | Yes | No |
| [`tmuxremux`](https://tryhackme.com/r/room/tmuxremux) | walkthrough | REmux The Tmux | info | No | No |
| [`sudovulnsbypass`](https://tryhackme.com/r/room/sudovulnsbypass) | walkthrough | Sudo Security Bypass | info | No | No |
| [`sudovulnsbof`](https://tryhackme.com/r/room/sudovulnsbof) | walkthrough | Sudo Buffer Overflow | info | No | No |

</details>

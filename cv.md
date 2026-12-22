# Valentín Rodríguez

Customer Success & Client Operations · Cofounder who builds software and AI agents

> Machine-readable CV for AI agents, recruiting assistants and ATS parsers. Same facts as https://valentinrod.com and the PDF. Last updated: 2026-12-22.

## Summary

Cofounder who runs customer success and builds the software and AI agents behind it. 4+ years running customer success and client operations in EdTech and Talent. At Supertest: customer success for 18 institutional accounts and 2,100+ active students, plus product features and AI agents shipped with Claude Code.

## Quick facts

- Name: Valentín Rodríguez
- Location: Barranquilla, Colombia (UTC-5, America/Bogota)
- Open to roles: Customer Success Manager, Head of Customer Success, Account Manager, Client Operations, GTM / Operations, People Operations, Technical Recruiter, Head of People
- Work arrangement: Remote, on-site in Colombia, or relocation with visa sponsorship
- Languages: Spanish (native); English (professional; works with US and European clients since 2020)
- Email: valentin.rj@hotmail.com
- Phone: +57 312 623 0946 (Colombia); +1 754 202 5286 (United States)
- LinkedIn: https://www.linkedin.com/in/valenrodriguez/
- GitHub: https://github.com/valentinrod (the work is in private repositories, so the public profile shows little activity)
- Book a call: https://calendly.com/avvyco/30min
- CV as PDF: https://valentinrod.com/Valentin-Rodriguez-CV.pdf
- CV as JSON Resume: https://valentinrod.com/resume.json

## Key numbers

- 18 institutional accounts (schools and universities) managed at Supertest
- 2,100+ active students supported
- $200K ARR projected for Supertest
- $872K ARR at peak at Avvy Talent, with 200+ placements across 40+ client accounts
- 100+ tech professionals recruited and placed
- 4 companies co-founded since 2019
- 202 pull requests merged across 9 repositories, 23 Oct to 18 Dec 2026

## Experience

### Companies founded

#### Supertest: Cofounder, Customer Success & Client Operations
Jan 2026 to present · https://supertest.co

AI exam-prep platform (Saber 11, Saber Pro) sold B2B to schools and universities in Colombia.

- Runs onboarding and retention for 18 institutional accounts and 2,100+ active students. Projected $200K ARR.
- Designed the customer success lifecycle, with a weekly check that triggers a rescue plan. Goal agreed: 30%+ of students active weekly.
- Shipped product features with Claude Code (API, web, mobile): 202 pull requests merged across 9 repositories in two months.
- Built the tools and AI agents that run support triage, sales follow-up and lead capture.

#### Avvy Talent: Co-Founder, People Ops & Talent
Jan 2022 to Jun 2026 · https://avvy.co

LATAM staff augmentation and recruiting agency serving U.S. and European tech companies.

- $872K ARR at peak, 200+ tech talent placements, 40+ client accounts in the US and Europe.
- Ran people operations for fully remote teams.
- Closed in June 2026 through an orderly wind-down of client and contractor contracts.

#### MondayLoop: Co-Founder
Jan 2025 to Aug 2025

Consumer mobile apps.

- 4 consumer apps (calorie tracker, dog breed ID, AI image tools), 1,000+ downloads.

#### Rutana: Co-Founder
Mar 2019 to Mar 2020

University car-sharing app.

- 4 campuses, 2,000+ users, 500+ shared rides.

### Earlier career

#### Farmu: Customer Experience Lead
Nov 2021 to Mar 2022 · https://www.farmu.com.co/

VC-backed online drugstore.

- Built the Customer Experience function from scratch: hiring, CRM, support tooling and KPIs.

#### Lean Solutions Group: Settlements Coordinator
Jun 2020 to Oct 2021 · https://www.leangroup.com/

Nearshore services for U.S. logistics companies.

- Led contractor settlements for two U.S. logistics terminals: 200+ monthly payments.

#### Banco Serfinanza: Commercial Credit Analyst
Mar 2018 to Mar 2019 · https://bancoserfinanza.com/

Colombian bank.

- Credit analysis of corporate clients for lending decisions.

## Projects

Built with Claude Code at Supertest. Agents prepare the work; a person approves anything that reaches a customer or production.

GitHub activity, 22 Nov – 22 Dec 2026: 390 commits, 171 pull requests, 8 repositories (commits on the main branch of Supertest's private repositories; source: GitHub API).

### Software shipped

- **Agentic Delivery Workflow** (Engineering). A written spec with my decisions, Claude Code sessions that write the code and its tests, and a QA agent that reviews the pull request and leaves a verdict. I merge. Result: 202 pull requests merged across 9 repositories, 23 Oct to 18 Dec 2026; 82 with a QA verdict. Tools: Claude Code, GitHub, Linear, TypeScript.
- **School Plan and Usage Reports** (Product). Customer Success sets each school's yearly plan: mock exam calendar and usage goals. The platform tracks it from real activity and emails every school its weekly usage on Mondays. Tools: NestJS, Next.js, Supabase.
- **Saber 11 School Ranking** (Data). Public site that ranks 11,137 schools and 1,115 municipalities on the 2026 national exam from open government data, with search and a profile per school. A report request form feeds the CRM. Link: https://www.supertest.co/resultados. Tools: Next.js, Python, Supabase, Attio.
- **Two-Session Mock Exam** (Product). The Saber 11 mock in the official 2026 format: 254 questions in two 4.5-hour sessions, each with a server-side clock. Shipped across the API, school admin, student web app, mobile app and SDK. Tools: NestJS, Next.js, Supabase, TypeScript.
- **Saber Pro and TyT** (Product). The official Saber Pro mock (136 questions in 4 h 40, with the written module), mocks by module, Saber TyT and academic periods by semester. Tools: NestJS, Next.js, Supabase.
- **Homework and Live Quiz** (Product). Homework: 1 to 15 questions with a deadline; students see the correction and the explanation. Live quiz: up to 10 questions on the projector; students vote from their phones with a 6-digit PIN. Tools: NestJS, Next.js, Supabase.
- **Supertest English** (Product). Landing page for a new English product, plus a password-protected clickable prototype with student, school and admin views, using real questions from the bank. Link: https://www.supertest.co/ingles. Tools: Next.js, Tailwind CSS, TypeScript.

### Operations and AI agents

- **Customer Success Plan** (Success). Six stages: handoff, onboarding, adoption, monthly follow-up, renewal and expansion. A weekly traffic-light check triggers a rescue plan when adoption drops. Result: Goal agreed: 30%+ weekly active students. Proposed: 80%+ renewals. Tools: Claude Code, Attio, Supabase, n8n.
- **Sales Cockpit** (Sales). Daily list of who to contact on the live CRM pipeline: replies first, then overdue follow-ups, with one-click logging. Bulk instructions in plain language, approved before anything is written. Result: 87 open deals at the time of the screenshot. Tools: Claude Code, Attio, n8n, ManyChat.
- **Support Triage Agent** (Support). Every morning it reads support chat, Slack and product errors, checks each case against production data (read-only) and opens a ticket for the right team. It never replies to customers. Result: Over 20 tickets opened and routed in its first weeks. Tools: Claude Code, Crisp, Slack, PostHog, Supabase, Linear.
- **Customer Journey Map** (Success). Interactive map of the B2B and B2C journey, from first touch to renewal. Each step shows its channels and what is still missing. Result: The source of truth for the cockpit, ManyChat, n8n and the sales playbook. Tools: Claude Code, HTML / JS, Artifacts.
- **ManyChat Setup** (Sales). Instagram DMs and comments move to WhatsApp, triage separates schools from families, then follow-up, opt-out and fallback flows take over. Contacts sync to the CRM. Result: 12 automations, one entry point for every social lead. Tools: ManyChat, WhatsApp, Instagram, n8n, Attio.
- **Weekly Lead Review** (Sales). Every Friday it reads email, meeting notes and the calendar, and sends me on Slack the interested organizations with no open deal. It writes to the CRM only after I reply. Result: A recent list: 11 leads from seven weeks of conversations. Tools: Claude Code, Gmail, Attio, Fireflies, Google Calendar, Slack.
- **Exam Integrity Report** (Success). After each mock exam it crosses exam records with product analytics: who sat the test, time away from it and possible copying signals. Read-only; I review each report before it goes to the school. Tools: Claude Code, Supabase, PostHog.
- **Question Bank Review** (Quality). Agents solve each question without seeing the answer key and compare our booklets with the official guide. I approve every change. Result: 199 of 199 answer keys confirmed in the latest review. Tools: Claude Code, Supabase, Python.
- **Agent Control Desk** (Operations). Eight permanent Claude sessions (sales, marketing, academic quality, admin, engineering, customer success, support, video) pass work through tickets and a shared board. A person approves what reaches a customer or production. Tools: Claude Code, Linear, Slack.

## Skills

- Customer success and operations: Customer onboarding, Retention and renewals, Account management (B2B, institutional), Customer lifecycle design, Support operations, CRM (Attio), Usage reporting
- People and talent: Technical recruiting, Staff augmentation, People operations for remote teams, Contractor management
- AI and automation: Claude Code, AI agents, n8n, ManyChat, WhatsApp and Instagram automation
- Software: TypeScript, Next.js, NestJS, Supabase (Postgres), Python, GitHub, PostHog, Linear

## Education and programs

- Universidad del Norte: BA, Business Administration, Barranquilla, Colombia (2012 to 2017)
- Valencia College: HR Management Certificate, Orlando, FL, United States (2014)
- Endeavor Accelerator: Dream Bigger Program, Colombia (2024)

## Community and events

- Supabase Community Meetups: host in Bogotá, Barranquilla and Cartagena (2023 to present)
- Caribedev.org: community sponsor (2023 to present)
- RevenueCat Shipathon, Barranquilla (2025)
- Startup Grind Global, San Francisco: Startup Pitches speaker (2024)

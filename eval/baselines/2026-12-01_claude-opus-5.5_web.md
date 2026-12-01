# Frontier baseline: Claude Opus 5.5 with web search

Model: Claude Opus 5.5, run as a Claude Code subagent. Web search and web fetch were allowed, and the model chose when to use them, as in a chat app. Reading local files was not allowed. It searched for q011 and q024; each answer notes this. This is the baseline used for the scores.

Questions: 14 from `eval/questions.toml` (q002, q003, q004, q005, q007, q008, q009, q010, q011, q013, q016, q018, q022, q024), asked in one session, each to be answered independently. The model was told today's date (1 December 2026) and was not told about the gold answers or this repository.

Scores and the comparison with the local system are in `eval/experiments.md`, section "Comparison with a frontier model".

The answers below are the model's output as returned.

### q004
Searched: no
Short: Generally no: AI that infers employees' emotions in the workplace is prohibited under the EU AI Act, unless it is used for medical or safety reasons.
Full: AI Act Article 5(1)(f) prohibits placing on the market, putting into service or using AI systems that infer the emotions of a natural person in the workplace or in education institutions. The only exceptions are systems intended for medical or safety reasons, for example detecting pilot or driver fatigue. A webcam tool that reads employees' emotions during meetings is a textbook case of this ban. Productivity, engagement or "meeting sentiment" are not valid exceptions. An "emotion recognition system" is defined in Article 3(39) as a system that identifies or infers emotions or intentions from biometric data, and facial expressions captured on a webcam count (see also Recital 44). The prohibitions have applied since 2 February 2025 (Article 113(a)). Breaches carry fines of up to EUR 35 million or 7% of worldwide annual turnover, whichever is higher (Article 99(3)). The ban applies to you as the deployer, not only to the vendor. The GDPR also applies separately: facial images processed to analyse people can be biometric data under Article 9, and employee consent is rarely valid because of the power imbalance in employment (Article 7, Recital 43). Detecting only physical states such as tiredness, or obvious expressions without inferring emotions, may fall outside the ban, but that line is narrow. This is general information, not legal advice.

### q008
Searched: no
Short: Annex III lists the use cases in eight areas whose AI systems are classified as high-risk under Article 6(2) of the AI Act.
Full: Under Article 6(2), AI systems used in the areas listed in Annex III are high-risk. The eight areas are:
1. Biometrics: remote biometric identification, biometric categorisation by sensitive attributes, and emotion recognition, where permitted.
2. Critical infrastructure: safety components in critical digital infrastructure, road traffic, and the supply of water, gas, heating and electricity.
3. Education and vocational training: admission, evaluating learning outcomes, assessing education level, and proctoring.
4. Employment and workers management: recruitment and selection (for example CV filtering and targeted job ads), and decisions on promotion, termination, task allocation and performance monitoring.
5. Access to essential private and public services: eligibility for public benefits, creditworthiness and credit scoring (with an exception for fraud detection), risk assessment and pricing for life and health insurance, and emergency call triage.
6. Law enforcement: for example risk assessments, polygraphs, evidence reliability and profiling.
7. Migration, asylum and border control.
8. Administration of justice and democratic processes, including AI intended to influence elections.
Article 6(3) lets an Annex III system escape the high-risk classification if it poses no significant risk, for example when it performs only a narrow procedural or preparatory task. Profiling of natural persons is always high-risk. The Commission can amend Annex III under Article 7.

### q011
Searched: yes: Orrick, DLA Piper and CMS notes on the Digital Omnibus on AI (Regulation (EU) 2026/1744), the Slovenian regulator AKOS FAQ, and EPRS
Short: A CV-screening tool is high-risk under AI Act Annex III point 4(a), and after the 2026 Digital Omnibus on AI its high-risk obligations apply from 2 December 2027, not 2 August 2026.
Full: AI systems intended for recruitment or selection, in particular to analyse and filter job applications and evaluate candidates, are high-risk under Article 6(2) and Annex III point 4(a). In the original AI Act, Article 113 made these obligations apply from 2 August 2026. The Digital Omnibus on AI, Regulation (EU) 2026/1744, in force since 27 July 2026, postponed that date. Annex III high-risk systems now have to comply from 2 December 2027. Annex I product-embedded systems follow from 2 August 2028. From that date:
- As provider, you must meet Articles 8 to 17: risk management, data governance, technical documentation, logging, transparency, human oversight, accuracy and robustness, a quality management system, conformity assessment, CE marking and registration (Articles 43, 48 and 49).
- As deployer, you must meet Article 26: use the system according to its instructions, assign human oversight, monitor it, keep logs and inform workers' representatives and affected workers. Article 86 gives people a right to an explanation of decisions.
Under the transitional rule in Article 111, systems placed on the market before the application date are caught only if they are later significantly changed. The Article 4 AI literacy duty and the Article 5 prohibitions already apply. Check the consolidated text on EUR-Lex for exact wording.

### q002
Searched: no
Short: Under the GDPR you must notify your lead supervisory authority without undue delay and, where feasible, within 72 hours of becoming aware of the breach, and you must also tell affected customers if the breach is likely to pose a high risk to them.
Full: Customer email addresses are personal data, so a leak is a personal data breach (GDPR Article 4(12)).
- To the regulator: Article 33(1) requires notification to the competent supervisory authority without undue delay and, where feasible, within 72 hours of becoming aware. If you are later than that, explain the delay. If you process data across borders, notify your lead authority under Article 56. You can skip notification only if the breach is unlikely to result in a risk to individuals. With exposed emails, phishing risk usually makes it reportable. Article 33(3) lists the required content. You can provide information in phases (Article 33(4)).
- To customers: Article 34 requires you to tell affected people without undue delay if the breach is likely to result in a high risk, for example if passwords or sensitive data leaked with the emails. Exceptions are in Article 34(3), such as encrypted data.
- Processors must tell the controller without undue delay (Article 33(2)).
- Document every breach, even ones you do not report (Article 33(5)).
If you are an essential or important entity under NIS2, a significant incident also needs an early warning to the CSIRT or competent authority within 24 hours (NIS2 Article 23). The Digital Omnibus proposes extending the GDPR deadline to 96 hours, but that is not law yet.

### q005
Searched: no
Short: Usually yes: replacing names with random IDs is pseudonymisation, and pseudonymised data remains personal data for you as long as you, or someone reasonably likely to, can link the IDs back to people.
Full: GDPR Article 4(5) defines pseudonymisation as processing data so it can no longer be attributed to a specific person without additional information that is kept separately and protected. Recital 26 says pseudonymised data that could be attributed to a person by using additional information "should be considered" information on an identifiable person. Only anonymous data, where identification is no longer reasonably likely by any means reasonably likely to be used, falls outside the GDPR. So if you keep the mapping table, or the remaining fields (email, IP, location, behaviour) allow re-identification, the data is still personal data for you, and all GDPR obligations apply. Pseudonymisation still helps you. It is a recognised safeguard under Articles 25 and 32, it supports compatible further use under Article 6(4)(e), and it can lower breach risk under Article 34. In EDPS v SRB (C-413/23 P, September 2025), the CJEU held that pseudonymised data may not be personal data for a recipient who has no reasonable means to re-identify it. That is a recipient-relative view and does not help the controller holding the key. The Digital Omnibus proposals on the definition of personal data and pseudonymisation are still under negotiation. Truly random IDs with the key destroyed, and no other identifying fields, may approach anonymisation, but assess this carefully.

### q010
Searched: no
Short: GDPR Article 22 gives people the right not to be subject to decisions based solely on automated processing, including profiling, that produce legal or similarly significant effects, subject to three exceptions and mandatory safeguards.
Full:
- Article 22(1): A data subject has the right not to be subject to a decision based solely on automated processing, including profiling, that produces legal effects concerning them or similarly significantly affects them. Examples are automatic refusal of online credit or e-recruiting without human involvement (Recital 71). The CJEU in SCHUFA (C-634/21, 2023) read it as a general prohibition and held that a credit score can itself be such a decision when it plays a determining role.
- Article 22(2): Such decisions are allowed only if (a) necessary for entering into or performing a contract, (b) authorised by EU or Member State law with suitable safeguards, or (c) based on the person's explicit consent.
- Article 22(3): For (a) and (c), the controller must implement suitable safeguards, at least the right to obtain human intervention, to express their point of view and to contest the decision.
- Article 22(4): Decisions must not be based on special category data (Article 9(1)) unless Article 9(2)(a) or (g) applies and safeguards are in place.
Related duties: Articles 13(2)(f), 14(2)(g) and 15(1)(h) require meaningful information about the logic involved and the consequences. The CJEU clarified this further in Dun & Bradstreet Austria (C-203/22, 2025). Token human review does not take a decision outside Article 22.

### q003
Searched: no
Short: Yes, in most cases: under the EU Data Act and the GDPR, the user of a connected product can demand the data it generates, and you must provide it without undue delay and free of charge, subject to limited exceptions.
Full: The Data Act has applied since 12 September 2025. Article 4(1) requires the data holder to make readily available product data and related service data, plus the metadata needed to interpret it, available to the user. You must do so without undue delay, easily, securely, free of charge, in a comprehensive, commonly used and machine-readable format, and where technically feasible continuously and in real time. Article 5 lets the user direct you to share it with a third party. Article 3(1) adds access-by-design for products placed on the market after 12 September 2026. Limits:
- It covers raw and pre-processed data, not inferred or derived insights (Recital 15).
- Trade secrets can be protected with confidentiality measures and, in exceptional cases, withheld (Article 4(6) to (8)).
- You may refuse where access would seriously undermine security requirements (Article 4(2)).
- Micro and small enterprises are exempt from Chapter II if they have no partner or linked enterprise above that size (Article 7).
Where the data is personal data, the GDPR applies in parallel. Article 15 gives the right of access to a copy within one month (Article 12(3)), and Article 20 gives portability. Verify the requester's identity, and take care with data about other household members.

### q007
Searched: no
Short: Under the EU Data Act, a "related service" is a digital service, including software, connected to a product so that without it the product cannot perform one or more of its functions, or added later by the manufacturer or a third party to add to, update or adapt the product's functions.
Full: Data Act Article 2(6) defines a "related service" as a digital service, other than an electronic communications service, including software, that is either:
1. connected with the product at the time of purchase, rent or lease so that its absence would prevent the connected product from performing one or more of its functions; or
2. subsequently connected to the product by the manufacturer or a third party to add to, update or adapt the functions of the connected product.
Typical examples are the companion app that controls a smart thermostat, a cloud service that processes a device's readings, or later firmware or feature add-ons. Plain connectivity services such as a telecom SIM are excluded. The term matters because "related service data" (Article 2(16)) falls within the user's access and sharing rights in Articles 3 to 5, alongside "product data" (Article 2(15)). Providers of related services can be data holders with the same obligations, and Article 3(3) requires pre-contractual information on the data a related service will generate. "Connected product" is defined in Article 2(5). Recitals 15 to 17 explain the scope.

### q013
Searched: no
Short: No: under the EU Data Act, from 12 January 2027 providers of data processing (cloud) services may not charge any switching charges, including data egress charges, for switching providers.
Full: Data Act Article 29 phases out switching charges:
- Article 29(1): From 12 January 2027, providers may not impose any switching charges on customers for the switching process.
- Article 29(2) and (3): From 12 September 2025 until 12 January 2027, providers could charge only reduced switching charges that do not exceed the costs directly linked to the switching process.
- "Switching charges" (Article 2(36)) include data egress charges (Article 2(35)).
- Article 29(4): Before you sign a contract, providers must give clear information on standard service fees and early-termination penalties, and on any reduced switching charges that still apply.
Normal service fees for the period before switching completes, and contractual early-termination fees on fixed-term contracts, are separate and can still apply if clearly disclosed (Recital 88 and Article 25(2)(d)). For in-parallel use of several providers (multi-cloud), Article 34(2) still allows data egress charges, limited to the costs incurred. Article 31 gives limited carve-outs, for example for custom-built services, which can be relevant. The broader Digital Omnibus proposes some Data Act changes, including on cloud switching for certain legacy contracts and smaller providers, but these were still under negotiation and are not yet law.

### q009
Searched: no
Short: NIS2 Article 21 requires essential and important entities to take appropriate and proportionate technical, operational and organisational cybersecurity risk-management measures, based on an all-hazards approach, including at least ten listed measures.
Full: Article 21(1) requires measures to manage risks to network and information systems and to prevent or minimise the impact of incidents. The measures must be proportionate to the entity's exposure, size, and the likelihood and severity of incidents, taking into account the state of the art and costs. Under Article 21(2), they must include at least:
(a) risk analysis and information system security policies;
(b) incident handling;
(c) business continuity, backup management, disaster recovery and crisis management;
(d) supply chain security;
(e) security in acquisition, development and maintenance, including vulnerability handling and disclosure;
(f) policies to assess the effectiveness of these measures;
(g) basic cyber hygiene and training;
(h) cryptography and encryption policies;
(i) human resources security, access control and asset management;
(j) multi-factor or continuous authentication, secured communications and emergency communications where appropriate.
Article 21(3) requires you to consider each supplier's vulnerabilities and secure development practices, and the coordinated EU supply chain risk assessments. Article 21(4) requires corrective measures without undue delay when you find non-compliance. Article 21(5) allows implementing acts. Commission Implementing Regulation (EU) 2024/2690 sets detailed requirements for digital infrastructure and digital service providers. Under Article 20, management bodies must approve and oversee these measures and receive training.

### q016
Searched: no
Short: As a bank you report major ICT-related incidents under DORA, not NIS2, because DORA is sector-specific law that takes precedence over NIS2 for financial entities.
Full: Credit institutions are listed in NIS2 Annex I (banking sector), but NIS2 Article 4 says that where a sector-specific EU act imposes equivalent cybersecurity risk-management and incident-reporting obligations, the NIS2 provisions do not apply. DORA is that act for the financial sector (DORA Recital 16, Article 1(2)). Under DORA:
- Article 17 requires an ICT-related incident management process.
- Article 18 and the RTS (Delegated Regulation (EU) 2024/1772) set how to classify incidents as "major".
- Article 19(1) requires you to report major ICT-related incidents to your financial competent authority, such as the national supervisor or the ECB/SSM.
- Article 19(4) and the RTS/ITS on reporting (Delegated Regulation (EU) 2025/301) set the timelines: an initial notification within 4 hours of classifying the incident as major, and no later than 24 hours after becoming aware; an intermediate report within 72 hours of the initial notification; and a final report within 1 month.
- Article 19(2) lets you voluntarily notify significant cyber threats.
- Article 19(3) requires you to inform clients if an incident affects their financial interests.
Competent authorities forward reports to the NIS2 CSIRTs or authorities, so information still reaches the NIS2 system. DORA does not replace GDPR. If personal data is affected, you must also notify the data protection authority within 72 hours (GDPR Article 33).

### q018
Searched: no
Short: Several clocks can run in parallel: GDPR (72 hours to the regulator, and without undue delay to individuals if high risk), NIS2 (24h, 72h and 1 month) or DORA (4h/24h, 72h and 1 month) if they apply to you, plus possible sector rules.
Full:
- GDPR (always, when personal data is breached): notify the supervisory authority without undue delay and, where feasible, within 72 hours of awareness (Article 33(1)), unless the breach is unlikely to result in a risk. Notify data subjects without undue delay if the risk is high (Article 34). Processors notify the controller without undue delay (Article 33(2)). Document all breaches (Article 33(5)).
- NIS2 (essential or important entities, significant incidents), Article 23(4): early warning to the CSIRT or competent authority within 24 hours of awareness; incident notification within 72 hours; an intermediate report on request; and a final report within one month of the notification. Recipients of services may need to be informed without undue delay (Article 23(1) and (2)).
- DORA (financial entities, major ICT incidents), Article 19 plus the RTS: initial notification within 4 hours of classification as major, and no later than 24 hours from awareness; intermediate report within 72 hours; final report within 1 month. NIS2 then does not apply (NIS2 Article 4).
- AI Act Article 73 (serious incidents caused by high-risk AI systems): 15 days, shortened to 2 or 10 days in some cases.
- Others may apply: eIDAS trust services, telecoms, or national rules.
The Digital Omnibus proposes a 96-hour GDPR deadline and a single reporting point, but it is not yet law.

### q022
Searched: no
Short: Regulators have fined companies for GDPR breaches mainly through large fines on big tech for unlawful transfers, transparency and legal-basis failures, plus many smaller fines for security failures, and they often combine fines with orders to stop processing.
Full: Article 83 sets two tiers: up to EUR 10 million or 2% of worldwide annual turnover (for example security under Article 32 and breach notification under Articles 33 and 34), and up to EUR 20 million or 4% (principles, legal basis, data subject rights and transfers). Fines must be effective, proportionate and dissuasive, and they weigh the Article 83(2) factors such as gravity, intent, mitigation and cooperation. The EDPB's 2023 guidelines on calculating fines standardise the method. Cross-border cases go through the one-stop-shop and Article 65 dispute resolution, which has often pushed fines higher. Notable examples:
- Meta, EUR 1.2 billion (Irish DPC, 2023): EU-US transfers.
- Amazon, EUR 746 million (Luxembourg, 2021): advertising consent.
- TikTok, EUR 345 million (2023, children's data) and EUR 530 million (2025, transfers to China).
- Instagram, EUR 405 million (2022): children's data.
- LinkedIn, EUR 310 million (2024): behavioural advertising legal basis.
- Uber, EUR 290 million (Dutch DPA, 2024): driver data transfers.
- Clearview AI: multiple fines (for example EUR 30.5 million, Netherlands, 2024).
- Meta, EUR 251 million (2024): breach and security failures.
Regulators also use reprimands, processing bans (Article 58(2)), and orders to delete data. Under the CJEU's Deutsche Wohnen ruling (C-807/21), a fine requires intent or negligence, and fines against group companies are based on group turnover. My figures run to my knowledge cutoff. Check the GDPR Enforcement Tracker or EDPB news for newer cases.

### q024
Searched: yes: Lewis Silkin (Nov 2026), Cuatrecasas, Addleshaw Goddard, IAPP reports on the Council position, EDRi comparison table, EDPB/EDPS statement
Short: There are no new GDPR rules in force yet: the Digital Omnibus GDPR amendments, proposed by the Commission on 19 November 2025, are still being negotiated, with the Council agreeing its position in October 2026 and Parliament's position and trilogues still pending.
Full: The Commission's digital omnibus proposal (COM(2025) 837) would amend the GDPR, the ePrivacy Directive and the Data Act. The main GDPR changes proposed and under debate are:
- Personal data definition (Article 4(1)): the Commission proposed an entity-relative test, reflecting EDPS v SRB (C-413/23 P). The Council rejected changing the definition and instead proposes a new Article 25a on when pseudonymised data is personal data.
- AI: confirming legitimate interest (Article 6(1)(f)) as a possible basis for AI development and operation, with safeguards, plus a limited derogation for residual special category data in AI training (Article 9).
- Data subject rights: letting controllers refuse or charge for abusive access requests (Article 12 and Article 15).
- Breach notification (Article 33): only high-risk breaches reported to authorities, a 96-hour deadline, and a single reporting entry point. The Council supports national entry points with an EU information point.
- DPIAs: EU-wide lists and templates (Article 35).
- Cookies: moving device-access rules into the GDPR (proposed Articles 88a and 88b), with more consent exemptions. The Council dropped the automated browser-signal mechanism.
- Lighter information duties and a clearer definition of scientific research.
Until the act is adopted and published in the Official Journal, the current GDPR applies unchanged. The EDPB and EDPS have raised concerns, especially about the definition of personal data. EU leaders aim to finish by the end of 2027.

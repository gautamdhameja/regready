# Frontier baseline: Claude Opus 5.5 with web search, all questions

Model: Claude Opus 5.5, run as a Claude Code subagent. Web search and web fetch were allowed, and the model chose when to use them, as in a chat app. Reading local files was not allowed. Each answer notes whether it searched. This is the baseline for the full comparison.

Questions: all 24 in `eval/questions.toml`, asked in one session, each to be answered independently. The model was told today's date (2 December 2026) and was not told about the gold answers or this repository. The instructions were the same as for `2026-12-01_claude-opus-5.5_web.md`.

Scores and the comparison with the local system are in `eval/experiments.md`, section "Full comparison with a frontier model".

The answers below are the model's output as returned.

### q001
Searched: no
Short: Yes. Under the AI Act, people must be told they are interacting with an AI system unless that is obvious from the context.
Full: AI Act Article 50(1) requires providers to design and develop AI systems that interact directly with people so that those people are informed they are dealing with an AI system. The exception is where this is obvious to a reasonably well-informed, observant and circumspect person, given the circumstances and context. Article 50(5) says the information must be given in a clear and distinguishable way, at the latest at the first interaction, and must meet accessibility requirements. Article 50 has applied since 2 August 2026 (Article 113). If you build the assistant on a third-party model but put it into service under your own name, you are probably the "provider" of the AI system (Article 3(3)) and the duty falls on you. In practice, put a short notice such as "You're chatting with an AI assistant" at the start of the chat and keep it visible. Also note Article 50(2), which covers machine-readable marking of AI-generated content, and Article 50(4), which covers deepfakes and AI-generated text published to inform the public. These matter if the assistant produces such content. GDPR transparency duties (Articles 13 and 14) also apply to any personal data the chat processes. This is general information, not legal advice.

### q002
Searched: no
Short: Under the GDPR, you must notify your lead supervisory authority within 72 hours of becoming aware of the breach, unless it is unlikely to cause a risk, and tell affected customers without undue delay if the risk is high.
Full: GDPR Article 33(1) requires the controller to notify the competent supervisory authority without undue delay and, where feasible, within 72 hours of becoming aware of a personal data breach. This does not apply if the breach is unlikely to result in a risk to individuals' rights and freedoms. If you notify late, you must give the reasons for the delay. For cross-border processing, the competent authority is your lead authority (Article 56). The notice must include the content set out in Article 33(3), and you may provide information in phases (Article 33(4)). If the breach is likely to cause a high risk, for example phishing exposure from leaked emails combined with other data, Article 34 requires you to tell the affected people without undue delay. Article 34(3) lists exceptions, such as when the data was encrypted. A processor must tell you without undue delay (Article 33(2)). Document every breach, including ones you do not report (Article 33(5)). If you fall under NIS2 or DORA, separate incident reports may also be due; see Article 23 of NIS2 and Article 19 of DORA. Leaked email addresses alone are often treated as a risk, so a report is usually expected. This is general information, not legal advice.

### q003
Searched: no
Short: Generally yes: the Data Act gives users of connected products a right to access the product and related-service data, and the GDPR adds rights over their personal data.
Full: Since 12 September 2025, Data Act Article 4(1) has required the data holder to make readily available product data and related-service data, plus the metadata needed to interpret it, accessible to the user. This must happen without undue delay, easily, securely, free of charge, in a comprehensive, structured, commonly used and machine-readable format, and continuously and in real time where relevant and technically feasible. This applies where the user cannot access the data directly from the device (Article 3(1)). The user can also ask you to share the data with a third party (Article 5). There are limits. You may protect trade secrets through agreed measures, and in exceptional cases you may withhold or suspend sharing (Article 4(6) to (8)). You may also restrict access where it would undermine safety requirements (Article 4(2)). The obligation covers raw and pre-processed data, not inferred or derived data. Where the data is personal data about the customer, GDPR Article 15 (access) and Article 20 (portability) also apply, with a one-month response deadline (Article 12(3)). If other household members' personal data is involved, you need a GDPR legal basis to share it (Data Act Article 4(12)). This is general information, not legal advice.

### q004
Searched: no
Short: Almost certainly not: the AI Act bans emotion recognition in the workplace, except for medical or safety reasons.
Full: AI Act Article 5(1)(f) prohibits placing on the market, putting into service or using AI systems to infer the emotions of a natural person in the workplace and in education institutions. The only exception is a system intended for medical or safety reasons, which a meeting-mood tool would not be. This ban has applied since 2 February 2025 (Article 113(a)). "Emotion recognition system" is defined in Article 3(39), and recital 44 explains the concerns: limited reliability, lack of specificity and the power imbalance at work. Breaching Article 5 carries fines of up to EUR 35 million or 7% of worldwide annual turnover, whichever is higher (Article 99(3)). Detecting obvious physical states such as a smile, without inferring emotion, falls outside the definition (recital 18). However, a tool marketed as reading emotions in meetings is the core case the ban targets. Separately, the GDPR would also be a serious obstacle. The tool would involve biometric data (Article 9) and monitoring of employees, where consent is rarely valid, and national employment law and works council rights may also apply. This is general information, not legal advice.

### q005
Searched: no
Short: Usually yes: replacing names with random IDs is pseudonymisation, and pseudonymised data remains personal data for anyone who can re-identify it.
Full: GDPR Article 4(5) defines pseudonymisation as processing data so that it can no longer be attributed to a specific person without additional information that is kept separately and protected. Recital 26 states that pseudonymised data which could be attributed to a person using additional information should be considered information about an identifiable person. Only truly anonymous data falls outside the GDPR. To judge identifiability, you consider all means reasonably likely to be used, taking into account cost, time and available technology. If you hold the mapping table, or the remaining fields such as location, timestamps or device IDs allow re-identification, the data is personal data for you. Pseudonymisation is still valuable: it is a recognised safeguard under Article 25 (data protection by design) and Article 32 (security), and it is relevant to Article 89 (research). The CJEU's 2025 judgment in EDPS v SRB (C-413/23 P) confirmed that the test can depend on the recipient. Data may not be personal data for a recipient who has no reasonable means of re-identifying people, but it stays personal data for the controller who holds the key. The pending GDPR Digital Omnibus proposals would codify this, but they are not yet law. This is general information, not legal advice.

### q006
Searched: no
Short: Yes: if you use an AI system under your own authority in a professional context, you are a "deployer", even if you bought it rather than built it.
Full: AI Act Article 3(4) defines a deployer as a natural or legal person, public authority, agency or other body using an AI system under its authority, except where the AI system is used in the course of a personal non-professional activity. Buying a tool and using it in your business makes you a deployer. The provider (Article 3(3)) is whoever develops the system, or has it developed, and places it on the market under its own name. Deployer obligations depend on the system. For high-risk systems, Article 26 requires you to: use the system according to its instructions; assign competent human oversight; ensure input data is relevant; monitor operation and report serious incidents; keep logs for at least six months; and inform workers' representatives and affected employees before using it at work. Public bodies and some private deployers, such as those using credit-scoring or insurance-pricing systems, must carry out a fundamental rights impact assessment (Article 27). For emotion recognition, biometric categorisation and deepfakes, Article 50(3) and (4) impose transparency duties. Article 4 deals with AI literacy. You can become a provider yourself if you rebrand the system, substantially modify it, or change its intended purpose so that it becomes high-risk (Article 25(1)). This is general information, not legal advice.

### q007
Searched: no
Short: Under the Data Act, a "related service" is a digital service, such as an app or software, linked to a connected product so that the product cannot perform one or more of its functions without it, or added later to change those functions.
Full: Data Act Article 2(6) defines a related service as a digital service, other than an electronic communications service, including software. It must be connected with the product at the time of purchase, rent or lease in such a way that its absence would prevent the connected product from performing one or more of its functions. It also covers a service that the manufacturer or a third party connects to the product afterwards to add to, update or adapt its functions. Typical examples are the companion app that controls a smart thermostat, cloud software that runs a device's scheduling features, or a later firmware feature pack. A "connected product" is defined in Article 2(5). Recitals 15 to 17 explain that the scope covers data generated through use of the product or service, not content such as videos a user records. The classification matters because Article 3 (access by design), Article 4 (user access) and Article 5 (sharing with third parties) apply to "related service data" as well as product data. Pre-contractual information duties for related services are in Article 3(3). Generic services that are not needed for the product's functions, such as a general streaming app, are normally not related services. This is general information, not legal advice.

### q008
Searched: no
Short: Annex III lists the "stand-alone" use cases that make an AI system high-risk, grouped into eight areas.
Full: Under AI Act Article 6(2), AI systems listed in Annex III are high-risk. The eight areas are:
(1) biometrics: remote biometric identification, biometric categorisation by sensitive attributes, and emotion recognition, where permitted;
(2) critical infrastructure: safety components in digital infrastructure, road traffic and utilities;
(3) education and vocational training: admission, evaluating learning outcomes, assessing the appropriate level of education, and proctoring;
(4) employment and worker management: recruitment and selection, including filtering applications, and decisions on promotion, termination, task allocation and monitoring;
(5) access to essential private and public services: eligibility for public benefits, creditworthiness and credit scoring (except fraud detection), life and health insurance pricing, and emergency call triage;
(6) law enforcement;
(7) migration, asylum and border control;
(8) administration of justice and democratic processes, including AI intended to influence elections.
Article 6(3) offers an exception: a listed system is not high-risk if it does not pose a significant risk, for example if it performs a narrow procedural task. That exception never applies if the system profiles people. A provider that relies on it must document its assessment (Article 6(4)) and still register the system (Article 49(2)). The Commission can amend the list (Article 7). Under the 2026 Digital Omnibus on AI, Annex III obligations apply from 2 December 2027. This is general information, not legal advice.

### q009
Searched: no
Short: NIS2 Article 21 requires essential and important entities to take appropriate and proportionate technical, operational and organisational cybersecurity risk-management measures, including a minimum list of ten areas.
Full: Article 21(1) requires measures to manage risks to the network and information systems used for operations or services, and to prevent or minimise the impact of incidents. The measures must be proportionate to the entity's exposure, size, the likelihood and severity of incidents, the state of the art and cost. Article 21(2) says the measures must follow an all-hazards approach and include at least:
(a) risk analysis and information system security policies;
(b) incident handling;
(c) business continuity, backup management, disaster recovery and crisis management;
(d) supply chain security;
(e) security in acquisition, development and maintenance, including vulnerability handling and disclosure;
(f) policies to assess the effectiveness of the measures;
(g) basic cyber hygiene and training;
(h) cryptography and encryption;
(i) human resources security, access control and asset management;
(j) multi-factor or continuous authentication, secured communications and emergency communication systems.
Article 21(3) requires you to consider each supplier's vulnerabilities and secure development practices. Article 21(4) requires corrective measures without undue delay when you find non-compliance. Article 20 makes management bodies approve and oversee these measures, and management can be held liable. For digital providers such as cloud, data centre and MSP providers, Implementing Regulation (EU) 2024/2690 sets out detailed technical requirements. National transposition laws apply directly to you. This is general information, not legal advice.

### q010
Searched: no
Short: GDPR Article 22 gives people the right not to be subject to decisions based solely on automated processing, including profiling, that produce legal or similarly significant effects, subject to three exceptions and safeguards.
Full:
- Article 22(1): A data subject has the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning them or similarly significantly affects them. Examples include automatic refusal of credit online or e-recruiting without human involvement (recital 71). Courts and the EDPB read this as a prohibition, not just a right to object. The CJEU in SCHUFA (C-634/21) held that a credit score can itself be such a decision where it plays a decisive role.
- Article 22(2): Such decisions are allowed only if they are (a) necessary for entering into or performing a contract, (b) authorised by EU or Member State law with suitable safeguards, or (c) based on explicit consent.
- Article 22(3): In cases (a) and (c), the controller must implement safeguards, at least the right to obtain human intervention, to express one's point of view and to contest the decision.
- Article 22(4): Such decisions must not be based on special category data unless Article 9(2)(a) or (g) applies and safeguards are in place.
Related duties are to inform people about the logic involved and the significance of the processing (Articles 13(2)(f), 14(2)(g) and 15(1)(h)). The CJEU in Dun & Bradstreet Austria (C-203/22, 2025) clarified how far that explanation must go. A DPIA is typically required (Article 35(3)(a)). This is general information, not legal advice.

### q011
Searched: yes: law firm summaries of the Digital Omnibus on AI (Orrick, DLA Piper, Loyens & Loeff, Addleshaw Goddard), Council press coverage
Short: CV-screening is high-risk under Annex III point 4(a), and after the 2026 Digital Omnibus on AI those obligations apply from 2 December 2027, not 2 August 2026.
Full: AI systems used for recruitment or selection, in particular to place targeted job ads, analyse and filter applications, or evaluate candidates, are listed in AI Act Annex III point 4(a) and are high-risk under Article 6(2). The original Article 113 applied Annex III obligations from 2 August 2026. The Digital Omnibus on AI, which entered into force on 27 July 2026, moved this to 2 December 2027 for Annex III systems. Systems embedded in products under Annex I now have until 2 August 2028. Under the transitional rule in Article 111(2), a system already placed on the market before the application date is covered only if its design is significantly changed afterwards. Even so, plan for compliance, because updates can trigger coverage. Once the obligations apply, providers must meet Articles 8 to 17, including risk management, data governance, documentation, logging, human oversight, accuracy and a quality management system. They must also complete a conformity assessment and register the system. As a deployer you must meet Article 26, which includes informing workers' representatives. Some rules already apply: the Article 5 bans, including emotion recognition at work, AI literacy (Article 4), and GDPR Article 22 on automated rejections. Check the consolidated text on EUR-Lex for exact wording. This is general information, not legal advice.

### q012
Searched: yes: Orrick, DLA Piper and Addleshaw Goddard summaries of the Digital Omnibus on AI
Short: Yes: the Digital Omnibus on AI added two prohibitions to Article 5, covering AI that generates non-consensual intimate imagery ("nudifier" apps) and AI that generates child sexual abuse material, applying from 2 December 2026.
Full: The Digital Omnibus on AI was adopted in mid-2026 and entered into force on 27 July 2026. It amended AI Act Article 5 to add two new prohibited practices. The first covers AI systems that generate or manipulate realistic intimate or sexually explicit images of identifiable people without their consent, such as "nudify" tools. The second covers AI systems that generate child sexual abuse material. According to published summaries, the bans cover systems designed for these purposes and systems where such output is reasonably foreseeable and reproducible without reasonable, proportionate and effective safeguards. The CSAM provision allows a "without right" defence under Member State law. Both apply from 2 December 2026, which is today. They sit alongside the original Article 5(1)(a) to (h) prohibitions, which have applied since 2 February 2025: manipulation, exploitation of vulnerabilities, social scoring, crime prediction based solely on profiling, untargeted facial image scraping, emotion recognition at work and school, biometric categorisation by sensitive traits, and real-time remote biometric identification for law enforcement. The fine level is the same: up to EUR 35 million or 7% of turnover (Article 99(3)). I relied on secondary summaries for the exact paragraph numbering, so check the consolidated text on EUR-Lex. This is general information, not legal advice.

### q013
Searched: no
Short: No: from 12 January 2027, the Data Act bans switching charges, including data egress charges, for switching cloud providers.
Full: Data Act Article 29(1) says that from 12 January 2027, providers of data processing services must not impose any switching charges on customers for the switching process. Until then, Article 29(2) and (3) allow only reduced charges that do not exceed the provider's costs directly linked to the switching process. "Switching charges" are defined in Article 2(36) and include data egress charges. Article 29(4) requires the provider to give clear information on standard service fees, early termination penalties and any reduced switching charges before you sign. Note two limits. First, ordinary early termination fees under a fixed-term contract are not switching charges and can still apply if they were agreed transparently (recital 89). Second, the free-switching rule is about switching, not parallel use. Under Article 34(2), when you use several providers at once (multi-cloud), the provider may still charge data egress fees, but not more than its costs. Contract terms must also allow switching within the notice and transition periods set in Article 25, by default a maximum two-month notice period and a 30-day transition period. This is general information, not legal advice.

### q014
Searched: no
Short: No: the Article 3(1) design-for-access obligation applies only to connected products and related services placed on the market after 12 September 2026, but user access rights still cover data your existing devices already make readily available.
Full: Data Act Article 3(1) requires connected products to be designed and manufactured, and related services designed and provided, so that product and related-service data is easily, securely and directly accessible to the user by default, where relevant and technically feasible. Article 50 makes the Regulation apply from 12 September 2025, but says Article 3(1) applies to products and services placed on the market after 12 September 2026. Devices you placed on the market before that date do not have to be redesigned. Each individual unit is "placed on the market" when first supplied, so units of an existing model supplied after 12 September 2026 are in scope even if the model launched earlier. Many lawyers read it this way, so check your position. For devices already sold, Article 4 still gives users the right to obtain readily available data from you as data holder. Article 5 still lets them share it with third parties. Article 3(2) and (3) on pre-contractual information also apply. This is general information, not legal advice.

### q015
Searched: yes: Orrick summary of the Digital Omnibus on AI
Short: Possibly, but only under strict conditions: the AI Act allows processing of special category data where strictly necessary for bias detection and correction, and the 2026 Digital Omnibus on AI extended this beyond high-risk systems.
Full: GDPR Article 9(1) prohibits processing data on racial or ethnic origin and other special categories unless an Article 9(2) exception applies. AI Act Article 10(5) provides such a basis for providers of high-risk AI systems. They may process special category data to the extent strictly necessary to detect and correct bias, subject to the conditions in Article 10(5)(a) to (f). The conditions are: other data, including synthetic or anonymised data, would not do the job; technical limits on re-use and state-of-the-art security, including pseudonymisation; strict access controls and documentation; no transfer to third parties; deletion once the bias is corrected or the retention period ends; and records explaining why the processing was strictly necessary. The Digital Omnibus on AI, in force since 27 July 2026, extended this basis to providers and deployers of other AI systems and models, with similar "strict necessity" safeguards. It does not create a duty to test for bias. You still need an Article 6 GDPR legal basis, a DPIA (Article 35), and transparency to the people concerned. Collecting ethnicity data specifically for testing remains sensitive, and some Member States restrict it further. Check the consolidated text for the exact new provision. This is general information, not legal advice.

### q016
Searched: no
Short: As a bank, you report major ICT-related incidents under DORA, which takes precedence over NIS2's incident reporting for financial entities.
Full: Credit institutions are financial entities under DORA (Article 2(1)(a)). DORA is a sector-specific Union legal act for NIS2 purposes. NIS2 Article 4 and recital 28 say that where such an act imposes equivalent requirements, those apply instead of NIS2's risk-management and reporting rules, and DORA Article 1(2) confirms its lex specialis role. Under DORA Article 19(1), you report major ICT-related incidents, classified under Article 18 and its RTS, to your financial competent authority, for example the national supervisor or the ECB for significant banks. The timelines in Article 19(4) and the implementing technical standards are:
- initial notification within 4 hours of classifying the incident as major, and no later than 24 hours after becoming aware of it;
- an intermediate report within 72 hours of the initial notification;
- a final report within one month.
You may also notify significant cyber threats voluntarily (Article 19(2)), and you must inform clients without undue delay if their financial interests are affected (Article 19(3)). Member States may require reports to also go to the NIS2 CSIRT or authority (Article 19(1)), so check national law. GDPR Article 33 breach reporting applies separately if personal data is affected. This is general information, not legal advice.

### q017
Searched: no
Short: Mainly the GDPR's rules on automated decisions (Article 22) now, and the AI Act's high-risk regime for recruitment systems (Annex III point 4) from 2 December 2027, plus national employment law.
Full:
- GDPR: Fully automated rejections producing significant effects are prohibited under Article 22(1) unless one of the Article 22(2) exceptions applies. These are necessity for entering a contract, which is interpreted narrowly, authorisation by law, or explicit consent, which is hard to make valid in hiring. Where permitted, Article 22(3) requires human intervention, the ability to contest, and the chance to give one's view. You must also explain the logic involved (Articles 13(2)(f) and 15(1)(h)), run a DPIA (Article 35), and respect Article 22(4) on sensitive data.
- AI Act: Recruitment and selection systems are high-risk (Article 6(2), Annex III point 4(a)). Since the 2026 Digital Omnibus on AI, these obligations apply from 2 December 2027. Providers must meet Articles 8 to 17 and conformity assessment. Deployers must meet Article 26: human oversight by competent people, monitoring, log retention and informing workers' representatives. Affected people also gain a right to an explanation (Article 86). Some rules apply already: Article 5(1)(f), which bans emotion recognition in interviews, and Article 4 on AI literacy.
- Also relevant: EU non-discrimination directives, national works council and co-determination rights (for example in Germany), and, for platform workers, the Platform Work Directive (EU) 2024/2831.
Adding meaningful human review of rejections is the usual fix. This is general information, not legal advice.

### q018
Searched: no
Short: Typically 72 hours to the data protection authority under the GDPR, plus, if you are an NIS2 entity, a 24-hour early warning, a 72-hour notification and a one-month final report to the CSIRT or authority, or DORA timelines if you are a financial entity.
Full:
- GDPR: Notify the supervisory authority without undue delay and, where feasible, within 72 hours of becoming aware of the breach, unless it is unlikely to result in risk (Article 33(1)). Notify affected people without undue delay if there is a high risk (Article 34). Processors must alert controllers without undue delay (Article 33(2)).
- NIS2, if you are an essential or important entity and the incident is significant (Article 23(3)): an early warning within 24 hours of becoming aware (Article 23(4)(a)), an incident notification within 72 hours (Article 23(4)(b)), intermediate reports on request (Article 23(4)(c)), and a final report within one month of the notification (Article 23(4)(d)). Trust service providers have a 24-hour notification. Recipients of your service may need to be informed (Article 23(1) and (2)).
- DORA, for financial entities: an initial notification within 4 hours of classification as major (no later than 24 hours after awareness), an intermediate report within 72 hours, and a final report within one month (Article 19 and its ITS). DORA replaces NIS2 reporting for these entities.
These regimes run in parallel and go to different authorities. NIS2 Article 23 and recital 108 encourage authorities to cooperate, and some Member States run single reporting portals. Sector rules, such as telecoms, may add more. This is general information, not legal advice.

### q019
Searched: no
Short: No: the Data Act is expressly without prejudice to the GDPR, and the GDPR prevails if they conflict.
Full: Data Act Article 1(5) states that it is without prejudice to EU data protection law, including the GDPR and the ePrivacy Directive. In the event of a conflict, EU data protection law prevails. Recital 7 confirms that the Data Act does not create a legal basis for processing personal data. In practice:
- If the user is the data subject, they can use both Data Act Article 4 and GDPR Articles 15 and 20. The Data Act's right is broader, covering non-personal data and continuous or real-time access, and works alongside GDPR portability.
- If the user is not the data subject, for example data about other household members or employees, Article 4(12) says personal data may only be made available where there is a valid GDPR legal basis under Article 6, and Article 9 conditions where relevant. Article 5(7) applies the same rule to sharing with third parties.
- The data holder needs its own GDPR legal basis to use personal data (Article 4(13) and (14) concern non-personal data contracts).
- Third parties receiving data must also comply with the GDPR (Article 6(2)(a) and (b) restrict profiling and reuse).
Where mixed datasets cannot be separated, the GDPR applies to the whole set. This is general information, not legal advice.

### q020
Searched: no
Short: I can't confirm compliance without details, but for a typical customer-facing chatbot the key AI Act duties are transparency under Article 50, avoiding Article 5 prohibited practices, AI literacy, and checking whether its use is high-risk.
Full: Work through these points:
1. Role: Are you the provider, because you built or branded the system (Article 3(3)), or only the deployer (Article 3(4))?
2. Prohibited practices (Article 5): The chatbot must not manipulate or exploit vulnerabilities, infer emotions at work or school, and so on. From 2 December 2026, there are also new bans on nudifier and CSAM generation.
3. Transparency (Article 50(1)): Users must be told they are interacting with AI unless that is obvious, at the latest at first interaction (Article 50(5)). If it generates synthetic text, audio or images, Article 50(2) machine-readable marking applies. These have applied since 2 August 2026.
4. Risk class: An ordinary support chatbot is not high-risk. But if it decides on credit, insurance, jobs, benefits or similar, Annex III applies, with obligations from 2 December 2027 after the Digital Omnibus on AI.
5. AI literacy (Article 4): Staff who operate it need adequate AI literacy.
6. The underlying model: General-purpose AI model obligations (Articles 53 to 55) fall on the model provider, not usually on you.
7. Outside the AI Act: GDPR (legal basis, transparency, DPIA, international transfers), consumer law and, where relevant, the DSA also apply.
Share what the chatbot does, who uses it and where it is deployed for a more specific check. This is general information, not legal advice.

### q021
Searched: yes: DLA Piper, USD, DQS, Reed Smith and Locaterisk summaries of the German NIS2 implementation
Short: Germany implemented NIS2 through the NIS2UmsuCG, in force since 6 December 2025, which largely rewrites the BSI Act (BSIG) and adds German specifics such as BSI registration, management duties and extra rules for critical infrastructure operators.
Full: Key points:
- Scope: about 29,500 entities, up from roughly 4,500 KRITIS operators. They are classed as "besonders wichtige Einrichtungen" (particularly important entities) and "wichtige Einrichtungen" (important entities), mirroring NIS2 Article 3.
- No general transition period: obligations applied from 6 December 2025.
- Registration with the BSI through its portal (sections 33 and 34 BSIG) within three months of falling in scope. The initial deadline was around 6 March 2026, and some reports mention a later BSI tolerance to 31 July 2026.
- Risk-management measures in section 30 BSIG, transposing NIS2 Article 21, and three-stage incident reporting to the BSI at 24 hours, 72 hours and one month (section 32 BSIG, transposing Article 23).
- Management duties (section 38 BSIG): managers must approve and supervise the measures, take regular training, and can be personally liable, reflecting NIS2 Article 20.
- Operators of critical facilities (KRITIS) keep additional duties, including attack-detection systems and periodic audits or proof of compliance to the BSI.
- Fines track NIS2 Article 34: up to EUR 10 million or 2% of turnover for particularly important entities, and EUR 7 million or 1.4% for important entities.
- Federal administration bodies are covered, with special rules.
Physical resilience of critical entities is handled separately by the KRITIS umbrella law (KRITIS-Dachgesetz). Check the BSI's current guidance. This is general information, not legal advice.

### q022
Searched: no
Short: Regulators have issued fines from small amounts up to EUR 1.2 billion, mostly for unlawful international transfers, lack of a legal basis, transparency failures, children's data and poor security.
Full: GDPR Article 83 lets authorities fine up to EUR 20 million or 4% of worldwide annual turnover for core breaches (Article 83(5)), and up to EUR 10 million or 2% for others, such as security failures (Article 83(4)). They must weigh the factors in Article 83(2). Notable examples:
- Meta: EUR 1.2 billion (Irish DPC, 2023) for EU-US transfers under standard contractual clauses (Article 46).
- Amazon: EUR 746 million (Luxembourg CNPD, 2021) for behavioural advertising without a valid legal basis.
- TikTok: EUR 530 million (DPC, 2025) for transfers to China and transparency failures. An earlier EUR 345 million fine (2023) concerned children's data.
- Meta/Instagram: EUR 405 million (DPC, 2022) for children's data.
- LinkedIn: EUR 310 million (DPC, 2024) for legal basis for ad targeting.
- Uber: EUR 290 million (Dutch AP, 2024) for drivers' data transfers to the US.
- Meta: EUR 251 million (DPC, 2024) for the 2018 security breach (Articles 25 and 33).
- Clearview AI: multiple fines, for example EUR 30.5 million (Dutch AP, 2024).
Cross-border cases go through the one-stop shop and EDPB dispute resolution (Article 65), which has pushed fines higher. Many fines are under appeal. National authorities also impose many smaller fines for CCTV, marketing and breach-notification failures. Public trackers such as enforcementtracker.com list cases. This is general information, not legal advice.

### q023
Searched: no
Short: The EDPB says legitimate interest (GDPR Article 6(1)(f)) requires a three-step test: a legitimate interest, necessity, and a balancing test that the controller must document. It is not a fallback basis.
Full: The main source is EDPB Guidelines 1/2024 on processing based on Article 6(1)(f), adopted for consultation in October 2024. Key points:
1. Legitimate interest: The interest must be lawful, clearly and precisely articulated, and real and present, not speculative. Commercial interests can qualify, consistent with the CJEU in Royal Dutch Tennis Association (C-621/22).
2. Necessity: The processing must be necessary for the interest. If less intrusive means exist, the test fails, and data minimisation applies.
3. Balancing: The data subjects' interests and rights must not override yours. This depends on the nature of the data, the context, their reasonable expectations (recital 47), the impact and any safeguards.
The EDPB stresses accountability: document the assessment and explain it in privacy notices (Article 13(1)(d)). It also confirms the absolute right to object to direct marketing (Article 21(2) and (3)) and the case-by-case right to object otherwise (Article 21(1)). Public authorities cannot use Article 6(1)(f) for their tasks. The guidelines cover fraud prevention, direct marketing, network security and intra-group transfers. EDPB Opinion 28/2024 applies the same three-step test to developing and deploying AI models. This is general information, not legal advice.

### q024
Searched: yes: IAPP, Cuatrecasas, Addleshaw Goddard, Lewis Silkin and EDRi coverage of the Digital Omnibus negotiations
Short: The GDPR changes in the Digital Omnibus are still proposals, not law: the Commission proposed them in November 2025, the Council has agreed its position, and Parliament's position and trilogues were still pending in late 2026.
Full: The Commission's Digital Omnibus proposal (November 2025, procedure 2025/0360(COD)) would amend the GDPR in several ways. The main proposals are:
- Personal data definition: clarify that data is not personal for an entity that cannot reasonably identify the person, reflecting the CJEU's SRB judgment. The Council reportedly keeps the definition but adds a new provision (Article 25a) on when pseudonymised data is personal data.
- AI: a recognised legitimate interest for developing and operating AI systems and models, and a limited derogation for residual special category data in AI training, with safeguards.
- Breach notification: report to authorities only breaches likely to cause high risk, with the deadline extended to 96 hours and a single EU reporting entry point.
- Data subject rights: allow controllers to refuse or charge for abusive access requests.
- Cookies and terminal equipment: move rules from the ePrivacy Directive into the GDPR, with exemptions for low-risk purposes and support for automated browser consent signals.
- Harmonisation: EU-wide lists of processing that requires a DPIA and a common breach template.
Status: The Council agreed its negotiating mandate in autumn 2026. As of early November, Parliament had not set its position, so trilogues had not begun. The final text may differ substantially. Civil society groups such as EDRi are pushing back. The current GDPR applies unchanged until the amendments are adopted and in force. Separately, the AI-specific Digital Omnibus (Regulation (EU) 2026/1744) is already law, but it amends the AI Act, not the GDPR. This is general information, not legal advice.

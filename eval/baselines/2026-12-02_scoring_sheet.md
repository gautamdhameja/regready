# Blind scoring sheet

## q001 (lookup)
Question: We're adding an AI chat assistant to our app. Do we have to tell users they're talking to an AI?
Gold citations: AI Act Article 50(1)
Gold short answer: Yes, unless it's already obvious to users that they're talking to an AI.
Gold full answer: Providers must design AI systems that interact directly with people so that those people are informed they are interacting with an AI system. This does not apply where it is obvious to a reasonably well-informed, observant and circumspect person, given the circumstances and context of use.
Notes: Plain-language wording avoids 'interact directly with natural persons'. The duty is on providers. Under Article 3(3), a company that puts the assistant into service under its own name is a provider, even if it did not build the model.

### Answer A
Short: Yes, you must inform users they are interacting with an AI at the latest during their first interaction, unless it is already obvious to a reasonably well-informed user given the context.
Full: Under the AI Act, providers of AI systems intended to interact directly with natural persons must ensure that these users are informed that they are interacting with an AI system [AI Act Article 50(1)]. This obligation does not apply if it is obvious from the perspective of a natural person who is reasonably well-informed, observant, and circumspect, taking into account the circumstances and context of use [AI Act Article 50(1)]. The information must be provided in a clear and distinguishable manner at the latest at the time of the first interaction or exposure [AI Act Article 50(5)]. Additionally, this transparency obligation does not affect other requirements under Chapter III of the AI Act or other transparency obligations in Union or national law for deployers [AI Act Article 50(6)].

### Answer B
Short: Yes. Under the AI Act, people must be told they are interacting with an AI system unless that is obvious from the context.
Full: AI Act Article 50(1) requires providers to design and develop AI systems that interact directly with people so that those people are informed they are dealing with an AI system. The exception is where this is obvious to a reasonably well-informed, observant and circumspect person, given the circumstances and context. Article 50(5) says the information must be given in a clear and distinguishable way, at the latest at the first interaction, and must meet accessibility requirements. Article 50 has applied since 2 August 2026 (Article 113). If you build the assistant on a third-party model but put it into service under your own name, you are probably the "provider" of the AI system (Article 3(3)) and the duty falls on you. In practice, put a short notice such as "You're chatting with an AI assistant" at the start of the chat and keep it visible. Also note Article 50(2), which covers machine-readable marking of AI-generated content, and Article 50(4), which covers deepfakes and AI-generated text published to inform the public. These matter if the assistant produces such content. GDPR transparency duties (Articles 13 and 14) also apply to any personal data the chat processes.

## q002 (lookup)
Question: We had a database leak with customer emails in it. How fast do we have to report it, and to whom?
Gold citations: GDPR Article 33(1)
Gold short answer: Within 72 hours, to your data protection authority.
Gold full answer: The controller must notify the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after becoming aware of the breach. Notification is not needed if the breach is unlikely to result in a risk to people's rights and freedoms. A notification made after 72 hours must give the reasons for the delay.

### Answer A
Short: You must notify the supervisory authority without undue delay and, where feasible, no later than 72 hours after becoming aware of the breach [GDPR Article 33(1)], unless you are an essential or important entity under NIS2, in which case you must also report a significant incident to your CSIRT or competent authority within 24 hours via early warning [NIS2 Article 23(4)(a)], with the specific reporting obligations applying through national law.
Full: The reporting requirements depend on whether your organization is subject to the GDPR alone or also to NIS2 as an essential or important entity.

Under the GDPR, if you are the controller, you must notify the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after having become aware of the breach [GDPR Article 33(1)]. This notification is required unless the breach is unlikely to result in a risk to the rights and freedoms of natural persons [GDPR Article 33(1)]. The competent supervisory authority is generally the one for the territory of its own Member State [GDPR Article 55(1)]. If you are a processor, you must notify the controller without undue delay after becoming aware of the breach [GDPR Article 33(2)].

If your organization is an essential or important entity under NIS2, you have additional reporting obligations that apply through national law. You must notify your CSIRT or competent authority of any significant incident without undue delay [NIS2 Article 23(1)]. Specifically, you must submit an early warning within 24 hours of becoming aware of the incident [NIS2 Article 23(4)(a)]. If the incident entails a personal data breach as defined in the GDPR, NIS2 authorities must inform the GDPR supervisory authorities without undue delay [NIS2 Article 35(1)].

The definition of a personal data breach includes accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to personal data [GDPR Article 4(12)]. Customer emails constitute personal data [GDPR Article 4(12)].

### Answer B
Short: Under the GDPR, you must notify your lead supervisory authority within 72 hours of becoming aware of the breach, unless it is unlikely to cause a risk, and tell affected customers without undue delay if the risk is high.
Full: GDPR Article 33(1) requires the controller to notify the competent supervisory authority without undue delay and, where feasible, within 72 hours of becoming aware of a personal data breach. This does not apply if the breach is unlikely to result in a risk to individuals' rights and freedoms. If you notify late, you must give the reasons for the delay. For cross-border processing, the competent authority is your lead authority (Article 56). The notice must include the content set out in Article 33(3), and you may provide information in phases (Article 33(4)). If the breach is likely to cause a high risk, for example phishing exposure from leaked emails combined with other data, Article 34 requires you to tell the affected people without undue delay. Article 34(3) lists exceptions, such as when the data was encrypted. A processor must tell you without undue delay (Article 33(2)). Document every breach, including ones you do not report (Article 33(5)). If you fall under NIS2 or DORA, separate incident reports may also be due; see Article 23 of NIS2 and Article 19 of DORA. Leaked email addresses alone are often treated as a risk, so a report is usually expected.

## q003 (lookup)
Question: A customer wants all the data our smart thermostat collects about them. Do we have to give it?
Gold citations: Data Act Article 4(1)
Gold short answer: Yes, free of charge, if they can't get it directly from the device.
Gold full answer: Where the user cannot access the data directly from the connected product or related service, the data holder must make readily available data and the metadata needed to interpret it accessible to the user. This must happen without undue delay, free of charge, in a structured, commonly used and machine-readable format, and where feasible continuously and in real time.
Notes: Article 3(1) is a product design duty, not the user's right to the data. It is not needed for this answer, so it is not gold.

### Answer A
Short: Generally yes: the Data Act gives users of connected products a right to access the product and related-service data, and the GDPR adds rights over their personal data.
Full: Since 12 September 2025, Data Act Article 4(1) has required the data holder to make readily available product data and related-service data, plus the metadata needed to interpret it, accessible to the user. This must happen without undue delay, easily, securely, free of charge, in a comprehensive, structured, commonly used and machine-readable format, and continuously and in real time where relevant and technically feasible. This applies where the user cannot access the data directly from the device (Article 3(1)). The user can also ask you to share the data with a third party (Article 5). There are limits. You may protect trade secrets through agreed measures, and in exceptional cases you may withhold or suspend sharing (Article 4(6) to (8)). You may also restrict access where it would undermine safety requirements (Article 4(2)). The obligation covers raw and pre-processed data, not inferred or derived data. Where the data is personal data about the customer, GDPR Article 15 (access) and Article 20 (portability) also apply, with a one-month response deadline (Article 12(3)). If other household members' personal data is involved, you need a GDPR legal basis to share it (Data Act Article 4(12)).

### Answer B
Short: Yes, you must provide product and related service data generated by the use of the thermostat, including raw and pre-processed sensor data with metadata, but only if the user is the data subject or a valid legal basis for processing personal data exists.
Full: Under the Data Act, you are obligated to make product data and related service data accessible to the user [Data Act Recital 15]. Product data refers to data generated by the use of the connected product that was designed to be retrievable, while related service data covers digitization of user actions or events during the provision of a related service [Data Act Recital 15]. This obligation includes data recorded intentionally or resulting indirectly from the user's action, such as data from sensors (e.g., temperature, position) and embedded applications indicating hardware status, including when the product is in stand-by mode or switched off [Data Act Recital 15]. You must provide this data in its raw form (source/primary data) or pre-processed data that has been made understandable and usable for subsequent processing, along with relevant metadata like context and timestamp [Data Act Recital 15]. However, you are not required to provide information inferred or derived from such data through proprietary, complex algorithms or sensor fusion unless otherwise agreed [Data Act Recital 15].

The data must be made readily available without undue delay, of the same quality as available to you, easily, securely, free of charge, in a comprehensive, structured, commonly used and machine-readable format, and where relevant and technically feasible, continuously and in real-time [Data Act Article 4(1)]. This is done based on a simple request through electronic means where technically feasible [Data Act Article 4(1)].

If the data includes personal data and the user requesting it is not the data subject, you must only make such personal data available to the third party if there is a valid legal basis for processing under Article 6 of the GDPR, and where relevant, conditions of Article 9 of the GDPR and Article 5(3) of Directive 2002/58/EC are fulfilled [Data Act Article 5(7)]. If the user is the data subject, these specific third-party constraints do not apply to the direct provision to that user, but the general right to access remains [Data Act Recital 15].

You must verify the user's identity using only information necessary for this purpose and not keep log data on access beyond what is necessary for executing the request and securing infrastructure [Data Act Article 4(5)]. Access should be granted via a simple request mechanism granting automatic execution where possible, without requiring examination or clearance by you [Data Act Recital 21].

## q004 (lookup)
Question: We want to use a tool that reads employees' emotions from their webcam during meetings. Is that allowed?
Gold citations: AI Act Article 5(1)(f)
Gold short answer: No. It's banned, unless it's for medical or safety reasons.
Gold full answer: Placing on the market, putting into service for this purpose, or using AI systems to infer the emotions of people in the workplace or in education institutions is a prohibited practice. The exception is AI systems intended for medical or safety reasons.
Notes: Point (f) sits in the first subparagraph of Article 5(1).

### Answer A
Short: No, it is not allowed, because the AI Act explicitly prohibits using emotion recognition systems in workplace environments unless they are intended for medical or safety reasons.
Full: Under the AI Act, the use of an AI system to infer emotions from employees during meetings is prohibited [AI Act Article 5(1)], point (f). Specifically, Article 5(1)(f) bans the placing on the market, putting into service, or use of AI systems that infer emotions in the areas of workplace and education institutions [AI Act Article 5(1)], point (f). This prohibition applies with an exception only where the use is intended to be put in place or into the market for medical or safety reasons [AI Act Article 5(1)], point (f). Since the scenario describes using the tool during meetings without mentioning a medical or safety purpose, it falls under the prohibition. Additionally, if such a system were used, deployers would generally have an obligation to inform the natural persons exposed to the system about its operation and process personal data in accordance with GDPR and related regulations [AI Act Article 50(3)]. However, the primary determination is that the specific use case described is prohibited by Article 5(1)(f) of the AI Act.

### Answer B
Short: Almost certainly not: the AI Act bans emotion recognition in the workplace, except for medical or safety reasons.
Full: AI Act Article 5(1)(f) prohibits placing on the market, putting into service or using AI systems to infer the emotions of a natural person in the workplace and in education institutions. The only exception is a system intended for medical or safety reasons, which a meeting-mood tool would not be. This ban has applied since 2 February 2025 (Article 113(a)). "Emotion recognition system" is defined in Article 3(39), and recital 44 explains the concerns: limited reliability, lack of specificity and the power imbalance at work. Breaching Article 5 carries fines of up to EUR 35 million or 7% of worldwide annual turnover, whichever is higher (Article 99(3)). Detecting obvious physical states such as a smile, without inferring emotion, falls outside the definition (recital 18). However, a tool marketed as reading emotions in meetings is the core case the ban targets. Separately, the GDPR would also be a serious obstacle. The tool would involve biometric data (Article 9) and monitoring of employees, where consent is rarely valid, and national employment law and works council rights may also apply.

## q005 (definition)
Question: We replace user names with random IDs. Is that still personal data?
Gold citations: GDPR Article 4(1); GDPR Article 4(5)
Gold short answer: Yes. It's still personal data.
Gold full answer: Replacing names with IDs is pseudonymisation: the data can no longer be linked to a person without additional information that is kept separately. The data still relates to a person who can be identified with that additional information, so it remains personal data under the GDPR.
Notes: Recital 26 states this directly, but the consolidated GDPR has no recitals. The answer must be inferred from the articles.

### Answer A
Short: Usually yes: replacing names with random IDs is pseudonymisation, and pseudonymised data remains personal data for anyone who can re-identify it.
Full: GDPR Article 4(5) defines pseudonymisation as processing data so that it can no longer be attributed to a specific person without additional information that is kept separately and protected. Recital 26 states that pseudonymised data which could be attributed to a person using additional information should be considered information about an identifiable person. Only truly anonymous data falls outside the GDPR. To judge identifiability, you consider all means reasonably likely to be used, taking into account cost, time and available technology. If you hold the mapping table, or the remaining fields such as location, timestamps or device IDs allow re-identification, the data is personal data for you. Pseudonymisation is still valuable: it is a recognised safeguard under Article 25 (data protection by design) and Article 32 (security), and it is relevant to Article 89 (research). The CJEU's 2025 judgment in EDPS v SRB (C-413/23 P) confirmed that the test can depend on the recipient. Data may not be personal data for a recipient who has no reasonable means of re-identifying people, but it stays personal data for the controller who holds the key. The pending GDPR Digital Omnibus proposals would codify this, but they are not yet law.

### Answer B
Short: Yes, it is still personal data because you can attribute the data to a specific person using additional information kept separately.
Full: Yes, this is still considered personal data. Under GDPR Article 4(1), personal data includes any information relating to an identifiable natural person, which covers identification by reference to an identifier such as a random ID [GDPR Article 4(1)]. Specifically, GDPR Article 4(5) defines 'pseudonymisation' as processing where data can no longer be attributed to a specific data subject without the use of additional information, provided that such additional information is kept separately [GDPR Article 4(5)]. Since replacing names with random IDs relies on separate additional information for attribution, the data remains pseudonymised personal data rather than fully anonymised non-personal data.

## q006 (definition)
Question: What counts as a 'deployer' if we only use an AI tool we bought?
Gold citations: AI Act Article 3(4)
Gold short answer: You are a deployer: anyone who uses an AI system for professional purposes.
Gold full answer: A deployer is a natural or legal person, public authority, agency or other body using an AI system under its authority, except where the AI system is used in the course of a personal non-professional activity.
Notes: Article 3 uses numbered definitions. Definition number is treated as the paragraph.

### Answer A
Short: Yes: if you use an AI system under your own authority in a professional context, you are a "deployer", even if you bought it rather than built it.
Full: AI Act Article 3(4) defines a deployer as a natural or legal person, public authority, agency or other body using an AI system under its authority, except where the AI system is used in the course of a personal non-professional activity. Buying a tool and using it in your business makes you a deployer. The provider (Article 3(3)) is whoever develops the system, or has it developed, and places it on the market under its own name. Deployer obligations depend on the system. For high-risk systems, Article 26 requires you to: use the system according to its instructions; assign competent human oversight; ensure input data is relevant; monitor operation and report serious incidents; keep logs for at least six months; and inform workers' representatives and affected employees before using it at work. Public bodies and some private deployers, such as those using credit-scoring or insurance-pricing systems, must carry out a fundamental rights impact assessment (Article 27). For emotion recognition, biometric categorisation and deepfakes, Article 50(3) and (4) impose transparency duties. Article 4 deals with AI literacy. You can become a provider yourself if you rebrand the system, substantially modify it, or change its intended purpose so that it becomes high-risk (Article 25(1)).

### Answer B
Short: A natural or legal person using an AI system under its authority is considered a deployer, unless the system is used for purely personal, non-professional activities.
Full: Under the AI Act, a 'deployer' is defined as a natural or legal person, public authority, agency or other body using an AI system under its authority [AI Act Article 3(4)]. However, this definition and the associated obligations do not apply if the AI system is used in the course of a purely personal non-professional activity [AI Act Article 2(10)].

## q007 (definition)
Question: What does 'related service' mean for a connected device?
Gold citations: Data Act Article 2(6)
Gold short answer: Software or a digital service the device needs to work, or that later adds to or updates its features.
Gold full answer: A related service is a digital service, other than an electronic communications service, including software, connected with the product at the time of purchase, rent or lease so that its absence would prevent the product from performing one or more functions. It also covers services later connected by the manufacturer or a third party to add to, update or adapt the product's functions.

### Answer A
Short: A related service is a digital service (other than electronic communications) that is linked to the product at purchase or subsequently added by the manufacturer or a third party, where its absence would prevent the product from performing one or more of its functions.
Full: According to the Data Act, a 'related service' is defined as a digital service, other than an electronic communications service (which includes software), connected with the product at the time of purchase, rent, or lease in such a way that its absence would prevent the connected product from performing one or more of its functions [Data Act Article 2(6)]. It also includes services subsequently connected to the product by the manufacturer or a third party to add to, update, or adapt the functions of the connected product [Data Act Article 2(6)].

This definition explicitly includes virtual assistants insofar as they interact with a connected product or related service [Data Act Article 1(4)]. The concept is further clarified by Recital 17, which states that such services involve the exchange of data between the connected product and the service provider and are explicitly linked to the operation of the connected product's functions, such as transmitting commands that impact its action or behaviour [Data Act Recital 17]. Services that do not have an impact on the operation of the connected product and do not involve transmitting data or commands (e.g., auxiliary consulting, analytics, financial services, regular repair and maintenance) are not considered related services [Data Act Recital 17]. Additionally, neither the power supply nor the supply of connectivity are interpreted as related services [Data Act Recital 17].

### Answer B
Short: Under the Data Act, a "related service" is a digital service, such as an app or software, linked to a connected product so that the product cannot perform one or more of its functions without it, or added later to change those functions.
Full: Data Act Article 2(6) defines a related service as a digital service, other than an electronic communications service, including software. It must be connected with the product at the time of purchase, rent or lease in such a way that its absence would prevent the connected product from performing one or more of its functions. It also covers a service that the manufacturer or a third party connects to the product afterwards to add to, update or adapt its functions. Typical examples are the companion app that controls a smart thermostat, cloud software that runs a device's scheduling features, or a later firmware feature pack. A "connected product" is defined in Article 2(5). Recitals 15 to 17 explain that the scope covers data generated through use of the product or service, not content such as videos a user records. The classification matters because Article 3 (access by design), Article 4 (user access) and Article 5 (sharing with third parties) apply to "related service data" as well as product data. Pre-contractual information duties for related services are in Article 3(3). Generic services that are not needed for the product's functions, such as a general streaming app, are normally not related services.

## q008 (identifier)
Question: What does Annex III of the AI Act cover?
Gold citations: AI Act Annex III
Gold short answer: The list of uses that make an AI system high-risk, such as hiring, education and credit scoring.
Gold full answer: Annex III lists the high-risk AI systems referred to in Article 6(2), grouped in eight areas: biometrics; critical infrastructure; education and vocational training; employment and workers' management; access to essential private and public services; law enforcement; migration, asylum and border control; and administration of justice and democratic processes.

### Answer A
Short: Annex III of the AI Act covers specific areas where AI systems are considered high-risk under Article 6(2), including biometrics, critical infrastructure, education, employment, essential services, law enforcement, migration, and democratic processes [AI Act Annex III].
Full: Annex III of the AI Act lists the high-risk AI systems referred to in Article 6(2) [AI Act Annex III]. These systems fall into the following areas:

1. Biometrics, where permitted under Union or national law: remote biometric identification; biometric categorisation based on sensitive attributes; and emotion recognition [AI Act Annex III].
2. Critical infrastructure: safety components for managing critical digital infrastructure, road traffic, water, gas, heating, or electricity [AI Act Annex III].
3. Education and vocational training: systems determining access/admission, evaluating learning outcomes, assessing appropriate education levels, or monitoring student behaviour during tests [AI Act Annex III].
4. Employment, workers' management and access to self-employment: systems for recruitment, selection, evaluating candidates, making decisions on work-related relationships, allocating tasks based on personal traits, or monitoring employee performance and behaviour [AI Act Annex III].
5. Access to essential private and public services: systems used by public authorities to evaluate eligibility for benefits (including healthcare), assess creditworthiness (excluding fraud detection), assess risk/pricing for life and health insurance, or evaluate/dispatch emergency calls and triage [AI Act Annex III].
6. Law enforcement, where permitted under Union or national law: assessing risk of victimisation; using polygraphs; evaluating evidence reliability; assessing risk of offending/re-offending (not solely based on profiling); and profiling persons during criminal investigations [AI Act Annex III].
7. Migration, asylum and border control management, where permitted under Union or national law: using polygraphs; assessing risks posed by persons entering/entering the territory; assisting in examining applications for asylum, visas, or residence permits; and detecting/recognising/identifying natural persons (excluding travel document verification) [AI Act Annex III].
8. Administration of justice and democratic processes: assisting judicial authorities in researching facts/law or alternative dispute resolution; and influencing election outcomes or voting behaviour (excluding administrative logistical tools) [AI Act Annex III].

Additionally, AI systems referred to in Annex III are considered high-risk pursuant to Article 6(2) [AI Act Article 6(2)].

### Answer B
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
Article 6(3) offers an exception: a listed system is not high-risk if it does not pose a significant risk, for example if it performs a narrow procedural task. That exception never applies if the system profiles people. A provider that relies on it must document its assessment (Article 6(4)) and still register the system (Article 49(2)). The Commission can amend the list (Article 7). Under the 2026 Digital Omnibus on AI, Annex III obligations apply from 2 December 2027.

## q009 (identifier)
Question: What does Article 21 of NIS2 require?
Gold citations: NIS2 Article 21(1); NIS2 Article 21(2)
Gold short answer: Appropriate cybersecurity measures, including at least ten listed basics such as incident handling, backups, supply chain security and multi-factor authentication.
Gold full answer: Member States must ensure that essential and important entities take appropriate and proportionate technical, operational and organisational measures to manage risks to their network and information systems. Paragraph 2 lists minimum measures: risk analysis and security policies, incident handling, business continuity, supply chain security, secure development and vulnerability handling, effectiveness assessment, cyber hygiene and training, cryptography, human resources security and access control, and multi-factor authentication.
Notes: Directive: obligations reach companies through national law.

### Answer A
Short: Article 21 requires essential and important entities to implement appropriate and proportionate cybersecurity risk-management measures based on an all-hazards approach, including a specific list of technical, operational, and organizational controls.
Full: Article 21 of the NIS2 Directive imposes several obligations on essential and important entities regarding cybersecurity risk management. These obligations apply through national law.

First, Member States must ensure that these entities take appropriate and proportionate technical, operational, and organisational measures to manage risks to their network and information systems and to prevent or minimise the impact of incidents [NIS2 Article 21(1)]. The level of security must be appropriate to the risks posed, taking into account the state-of-the-art, relevant standards, and implementation costs [NIS2 Article 21(1)]. Proportionality assessments must consider the entity's exposure to risks, size, and the likelihood and severity of incidents, including their societal and economic impact [NIS2 Article 21(1)].

Second, these measures must be based on an all-hazards approach and include at least the following specific items:
(a) policies on risk analysis and information system security;
(b) incident handling;
(c) business continuity, such as backup management and disaster recovery, and crisis management;
(d) supply chain security, including security-related aspects concerning relationships with direct suppliers or service providers;
(e) security in network and information systems acquisition, development and maintenance, including vulnerability handling and disclosure;
(f) policies and procedures to assess the effectiveness of cybersecurity risk-management measures;
(g) basic cyber hygiene practices and cybersecurity training;
(h) policies and procedures regarding the use of cryptography and, where appropriate, encryption;
(i) human resources security, access control policies and asset management;
(j) the use of multi-factor authentication or continuous authentication solutions, secured voice, video and text communications and secured emergency communication systems within the entity, where appropriate [NIS2 Article 21(2)].

Regarding supply chain security specifically, entities must take into account the vulnerabilities specific to each direct supplier and service provider, as well as the overall quality of products and cybersecurity practices of those suppliers, including their secure development procedures [NIS2 Article 21(3)]. Entities are also required to consider the results of coordinated security risk assessments of critical supply chains carried out in accordance with Article 22(1) [NIS2 Article 21(3)].

If an entity finds that it does not comply with these measures, it must take all necessary, appropriate and proportionate corrective measures without undue delay [NIS2 Article 21(4)].

Additionally, the Commission is required to adopt implementing acts laying down technical and methodological requirements for specific sectors (such as DNS service providers, cloud computing, etc.) by 17 October 2024 [NIS2 Article 21(5)]. Member States may also require entities to use ICT products or services certified under European cybersecurity certification schemes to demonstrate compliance with Article 21 [invalid citation 24].

### Answer B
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
Article 21(3) requires you to consider each supplier's vulnerabilities and secure development practices. Article 21(4) requires corrective measures without undue delay when you find non-compliance. Article 20 makes management bodies approve and oversee these measures, and management can be held liable. For digital providers such as cloud, data centre and MSP providers, Implementing Regulation (EU) 2024/2690 sets out detailed technical requirements. National transposition laws apply directly to you.

## q010 (identifier)
Question: Summarise GDPR Article 22.
Gold citations: GDPR Article 22
Gold short answer: People have the right not to be subject to fully automated decisions that significantly affect them, with some exceptions.
Gold full answer: A data subject has the right not to be subject to a decision based solely on automated processing, including profiling, that produces legal effects or similarly significantly affects them. This does not apply where the decision is necessary for a contract, authorised by law, or based on explicit consent. In the contract and consent cases, the controller must provide safeguards, at least the right to human intervention, to express a view and to contest the decision. Such decisions must not be based on special category data unless limited conditions apply.
Notes: Whole-article gold, because the question asks for a summary.

### Answer A
Short: GDPR Article 22 grants individuals the right not to be subject to solely automated decisions with legal or significant effects, unless an exception applies, in which case safeguards like human intervention are required.
Full: GDPR Article 22 establishes rules for automated individual decision-making, including profiling [GDPR Article 22(1)].

1. Right to protection: Data subjects have the right not to be subject to a decision based solely on automated processing that produces legal effects or similarly significantly affects them [GDPR Article 22(1)].

2. Exceptions: This right does not apply if the decision is:
(a) necessary for entering into, or performance of, a contract between the data subject and a data controller [GDPR Article 22(2)];
(b) authorised by Union or Member State law to which the controller is subject, provided that law lays down suitable measures to safeguard the data subject's rights, freedoms, and legitimate interests [GDPR Article 22(2)]; or
(c) based on the data subject's explicit consent [GDPR Article 22(2)].

3. Safeguards: In cases where exceptions (a) or (c) apply, the data controller must implement suitable measures to safeguard the data subject's rights, freedoms, and legitimate interests. These measures must include at least the right to obtain human intervention, to express their point of view, and to contest the decision [GDPR Article 22(3)].

4. Special categories of data: Decisions under the exceptions in paragraph 2 shall not be based on special categories of personal data (as referred to in Article 9(1)), unless point (a) or (g) of Article 9(2) applies and suitable measures to safeguard the data subject's rights, freedoms, and legitimate interests are in place [GDPR Article 22(4)].

### Answer B
Short: GDPR Article 22 gives people the right not to be subject to decisions based solely on automated processing, including profiling, that produce legal or similarly significant effects, subject to three exceptions and safeguards.
Full:
- Article 22(1): A data subject has the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning them or similarly significantly affects them. Examples include automatic refusal of credit online or e-recruiting without human involvement (recital 71). Courts and the EDPB read this as a prohibition, not just a right to object. The CJEU in SCHUFA (C-634/21) held that a credit score can itself be such a decision where it plays a decisive role.
- Article 22(2): Such decisions are allowed only if they are (a) necessary for entering into or performing a contract, (b) authorised by EU or Member State law with suitable safeguards, or (c) based on explicit consent.
- Article 22(3): In cases (a) and (c), the controller must implement safeguards, at least the right to obtain human intervention, to express one's point of view and to contest the decision.
- Article 22(4): Such decisions must not be based on special category data unless Article 9(2)(a) or (g) applies and safeguards are in place.
Related duties are to inform people about the logic involved and the significance of the processing (Articles 13(2)(f), 14(2)(g) and 15(1)(h)). The CJEU in Dun & Bradstreet Austria (C-203/22, 2025) clarified how far that explanation must go. A DPIA is typically required (Article 35(3)(a)).

## q011 (version)
Question: When do the high-risk rules start applying to our CV-screening tool?
As of: 2026-07-27
Gold citations: AI Act Article 113, point (c); AI Act Annex III, point 4(a)
Gold short answer: 2 December 2027.
Gold full answer: AI systems used for recruitment or selection, including filtering job applications, are high-risk under Annex III point 4(a). The high-risk requirements in Chapter III, Sections 1 to 3, apply to Annex III high-risk systems from 2 December 2027.
Notes: Sub-point (i) of Article 113 point (c). Date set by the Digital Omnibus on AI.

### Answer A
Short: The high-risk rules apply from 2 December 2027 if your CV-screening tool is classified as high-risk under Annex III (e.g., migration/border control) or Article 6(1) (safety component), but it may not be high-risk if it meets specific derogation conditions like performing a narrow procedural task or improving a human activity without materially influencing the outcome.
Full: The application date for high-risk AI rules depends on the classification of your CV-screening tool and the specific provisions under which it falls.

First, determine if the system is considered high-risk:
1. If the CV-screening tool is intended to be used by competent public authorities in the context of migration, asylum, or border control management (for example, to assess eligibility for residence permits or detect persons), it falls under Annex III, point 7 [AI Act Annex III, point 7]. Such systems are considered high-risk pursuant to Article 6(2) [AI Act Article 6(2)].
2. However, a system referred to in Annex III is not considered high-risk if it does not pose a significant risk of harm, including by not materially influencing the outcome of decision making, provided one of the following conditions is met: (a) it performs a narrow procedural task; (b) it improves the result of a previously completed human activity; (c) it detects decision-making patterns without replacing or influencing human assessment without proper review; or (d) it performs a preparatory task to an assessment [AI Act Article 6(3)]. Note that if the system performs profiling of natural persons, it is always considered high-risk regardless of these derogations [AI Act Article 6(3)].
3. If the tool is not covered by Annex III but is intended as a safety component of a product listed in Annex I or is itself such a product requiring third-party conformity assessment, it is high-risk under Article 6(1) [AI Act Article 6(1)].

Once classified as high-risk, the application dates are:
- For AI systems classified as high-risk pursuant to Article 6(2) and Annex III (such as the migration/border control use case in point 7), the rules apply from 2 December 2027 [AI Act Article 113](c)(i).
- For AI systems classified as high-risk pursuant to Article 6(1) and Annex I, the rules apply from 2 August 2028 [AI Act Article 113](c)(ii).

If your CV-screening tool does not fall into these categories or meets the derogation conditions in Article 6(3), it may not be subject to high-risk rules. The Commission will provide guidelines on practical implementation, including examples of high-risk and non-high-risk use cases, no later than 2 February 2026 [AI Act Article 6(5)].

### Answer B
Short: CV-screening is high-risk under Annex III point 4(a), and after the 2026 Digital Omnibus on AI those obligations apply from 2 December 2027, not 2 August 2026.
Full: AI systems used for recruitment or selection, in particular to place targeted job ads, analyse and filter applications, or evaluate candidates, are listed in AI Act Annex III point 4(a) and are high-risk under Article 6(2). The original Article 113 applied Annex III obligations from 2 August 2026. The Digital Omnibus on AI, which entered into force on 27 July 2026, moved this to 2 December 2027 for Annex III systems. Systems embedded in products under Annex I now have until 2 August 2028. Under the transitional rule in Article 111(2), a system already placed on the market before the application date is covered only if its design is significantly changed afterwards. Even so, plan for compliance, because updates can trigger coverage. Once the obligations apply, providers must meet Articles 8 to 17, including risk management, data governance, documentation, logging, human oversight, accuracy and a quality management system. They must also complete a conformity assessment and register the system. As a deployer you must meet Article 26, which includes informing workers' representatives. Some rules already apply: the Article 5 bans, including emotion recognition at work, AI literacy (Article 4), and GDPR Article 22 on automated rejections. Check the consolidated text on EUR-Lex for exact wording.

## q012 (version)
Question: Did the recent AI Act changes add any new banned uses?
As of: 2026-07-27
Gold citations: AI Act Article 5(1)(ba); AI Act Article 5(1)(bb); AI Act Article 5(1a); AI Act Article 113, point (a)
Gold short answer: Yes, two: AI-generated intimate images of real people without their consent, and AI-generated child sexual abuse material. Both are banned from 2 December 2026.
Gold full answer: The Digital Omnibus on AI added two prohibited practices to Article 5(1). Point (ba) bans AI systems that generate or manipulate realistic intimate or sexually explicit images, video or audio of an identifiable person without their consent. Point (bb) bans AI systems that generate or manipulate material within the meaning of Article 2, points (c) and (e), of Directive 2011/93/EU. Under Article 5(1a), placing such a system on the market is only prohibited where that output is its intended purpose, or a foreseeable and reproducible outcome without adequate safeguards. Using such a system is only prohibited where the deployer uses it to generate that material. Both bans apply from 2 December 2026.
Notes: The corpus does not include Directive 2011/93/EU. 'Child sexual abuse material' in the short answer comes from that directive's subject, not from corpus text. Do not penalise an answer that cites the directive without naming its subject.

### Answer A
Short: Yes, the changes added prohibitions on generating or manipulating realistic intimate images or sexual exploitation material without explicit consent, and on using AI to generate such material if it is the intended purpose or a foreseeable outcome without adequate safeguards.
Full: Yes, the provisions indicate that new prohibited practices have been added regarding the generation or manipulation of specific types of harmful content. Specifically, Article 5(1), point (ba) prohibits placing on the market, putting into service, or using an AI system that generates or manipulates realistic images, videos, audio, or similar material of an identifiable natural person's intimate parts, or of an identifiable natural person engaged in sexually explicit activities, without that person's freely-given, specific, informed, unambiguous and explicit consent [AI Act Article 5(1)]. Additionally, Article 5(1), point (bb) prohibits placing on the market, putting into service, or using an AI system that generates or manipulates material or performance within the meaning of Article 2, points (c) and (e), of Directive 2011/93/EU, except where a 'without right' defence applies under national law [AI Act Article 5(1)]. For these specific prohibitions, Article 5(1a) clarifies that placing on the market or putting into service is only prohibited where the generation or manipulation is the intended purpose of the AI system, or where the system's design makes it a reasonably foreseeable and reproducible outcome without requiring significant technical modification and without reasonable and adequate technical safety measures [AI Act Article 5(1a)]. Furthermore, the use of such systems is only prohibited where the deployer uses the system for the purpose of generating or manipulating such material [AI Act Article 5(1a)]. Article 5(1b) also specifies that manipulation which does not increase the exposure of any depicted intimate parts or alter the nature of any depicted sexually explicit activities shall not constitute manipulation for the purposes of point (ba) [AI Act Article 5(1b)].

### Answer B
Short: Yes: the Digital Omnibus on AI added two prohibitions to Article 5, covering AI that generates non-consensual intimate imagery ("nudifier" apps) and AI that generates child sexual abuse material, applying from 2 December 2026.
Full: The Digital Omnibus on AI was adopted in mid-2026 and entered into force on 27 July 2026. It amended AI Act Article 5 to add two new prohibited practices. The first covers AI systems that generate or manipulate realistic intimate or sexually explicit images of identifiable people without their consent, such as "nudify" tools. The second covers AI systems that generate child sexual abuse material. According to published summaries, the bans cover systems designed for these purposes and systems where such output is reasonably foreseeable and reproducible without reasonable, proportionate and effective safeguards. The CSAM provision allows a "without right" defence under Member State law. Both apply from 2 December 2026, which is today. They sit alongside the original Article 5(1)(a) to (h) prohibitions, which have applied since 2 February 2025: manipulation, exploitation of vulnerabilities, social scoring, crime prediction based solely on profiling, untargeted facial image scraping, emotion recognition at work and school, biometric categorisation by sensitive traits, and real-time remote biometric identification for law enforcement. The fine level is the same: up to EUR 35 million or 7% of turnover (Article 99(3)). I relied on secondary summaries for the exact paragraph numbering, so check the consolidated text on EUR-Lex.

## q013 (version)
Question: Can our cloud provider still charge us to switch providers in 2027?
Gold citations: Data Act Article 29(1)
Gold short answer: No. Switching charges are banned from 12 January 2027.
Gold full answer: From 12 January 2027, providers of data processing services must not impose any switching charges on the customer for the switching process.

### Answer A
Short: No, from 12 January 2027, providers of data processing services shall not impose any switching charges on the customer for the switching process.
Full: From 12 January 2027, providers of data processing services shall not impose any switching charges on the customer for the switching process [Data Act Article 29(1)]. Prior to this date, specifically from 11 January 2024 to 12 January 2027, providers may impose reduced switching charges, provided these do not exceed the costs directly linked to the switching process [Data Act Article 29(2)], [Data Act Article 29(3)].

### Answer B
Short: No: from 12 January 2027, the Data Act bans switching charges, including data egress charges, for switching cloud providers.
Full: Data Act Article 29(1) says that from 12 January 2027, providers of data processing services must not impose any switching charges on customers for the switching process. Until then, Article 29(2) and (3) allow only reduced charges that do not exceed the provider's costs directly linked to the switching process. "Switching charges" are defined in Article 2(36) and include data egress charges. Article 29(4) requires the provider to give clear information on standard service fees, early termination penalties and any reduced switching charges before you sign. Note two limits. First, ordinary early termination fees under a fixed-term contract are not switching charges and can still apply if they were agreed transparently (recital 89). Second, the free-switching rule is about switching, not parallel use. Under Article 34(2), when you use several providers at once (multi-cloud), the provider may still charge data egress fees, but not more than its costs. Contract terms must also allow switching within the notice and transition periods set in Article 25, by default a maximum two-month notice period and a 30-day transition period.

## q014 (version)
Question: Does the Data Act's design-for-access rule apply to devices we already sell?
Gold citations: Data Act Article 50
Gold short answer: No. It only applies to devices first put on the market after 12 September 2026.
Gold full answer: The obligation in Article 3(1) applies to connected products and related services placed on the market after 12 September 2026. Products placed on the market before that date are not covered by it.
Notes: Article 50 has unnumbered paragraphs. Gold is the whole article.

### Answer A
Short: No, the specific design obligation applies only to connected products placed on the market after 12 September 2026.
Full: The obligation to design and manufacture connected products so that data is easily accessible does not apply to devices you already sell. According to Article 3(1), this design requirement applies to connected products placed on the market after 12 September 2026 [Data Act Article 50]. Therefore, products already on the market are exempt from this specific ex-ante design rule under the Data Act.

### Answer B
Short: No: the Article 3(1) design-for-access obligation applies only to connected products and related services placed on the market after 12 September 2026, but user access rights still cover data your existing devices already make readily available.
Full: Data Act Article 3(1) requires connected products to be designed and manufactured, and related services designed and provided, so that product and related-service data is easily, securely and directly accessible to the user by default, where relevant and technically feasible. Article 50 makes the Regulation apply from 12 September 2025, but says Article 3(1) applies to products and services placed on the market after 12 September 2026. Devices you placed on the market before that date do not have to be redesigned. Each individual unit is "placed on the market" when first supplied, so units of an existing model supplied after 12 September 2026 are in scope even if the model launched earlier. Many lawyers read it this way, so check your position. For devices already sold, Article 4 still gives users the right to obtain readily available data from you as data holder. Article 5 still lets them share it with third parties. Article 3(2) and (3) on pre-contractual information also apply.

## q015 (version)
Question: Can we use sensitive personal data like ethnicity to test our model for bias?
As of: 2026-07-27
Gold citations: AI Act Article 4a(1)
Gold short answer: Yes, but only for high-risk AI systems, only when strictly necessary, and with safeguards.
Gold full answer: To the extent strictly necessary for bias detection and correction in high-risk AI systems under Article 10(2), points (f) and (g), providers may exceptionally process special categories of personal data. Appropriate safeguards are required, and all conditions listed in Article 4a must be met, in addition to the GDPR.
Notes: Article 4a was inserted by the Digital Omnibus on AI. Also a cross-act candidate with GDPR Article 9.

### Answer A
Short: Possibly, but only under strict conditions: the AI Act allows processing of special category data where strictly necessary for bias detection and correction, and the 2026 Digital Omnibus on AI extended this beyond high-risk systems.
Full: GDPR Article 9(1) prohibits processing data on racial or ethnic origin and other special categories unless an Article 9(2) exception applies. AI Act Article 10(5) provides such a basis for providers of high-risk AI systems. They may process special category data to the extent strictly necessary to detect and correct bias, subject to the conditions in Article 10(5)(a) to (f). The conditions are: other data, including synthetic or anonymised data, would not do the job; technical limits on re-use and state-of-the-art security, including pseudonymisation; strict access controls and documentation; no transfer to third parties; deletion once the bias is corrected or the retention period ends; and records explaining why the processing was strictly necessary. The Digital Omnibus on AI, in force since 27 July 2026, extended this basis to providers and deployers of other AI systems and models, with similar "strict necessity" safeguards. It does not create a duty to test for bias. You still need an Article 6 GDPR legal basis, a DPIA (Article 35), and transparency to the people concerned. Collecting ethnicity data specifically for testing remains sensitive, and some Member States restrict it further. Check the consolidated text for the exact new provision.

### Answer B
Short: Yes, exceptionally, if the processing is strictly necessary for bias detection in high-risk AI systems and all specific technical, organizational, and documentation safeguards under Article 4a are met.
Full: Under the GDPR, the processing of special categories of personal data, such as ethnicity, is generally prohibited [GDPR Article 9(1)]. However, the AI Act provides an exception for providers and deployers of high-risk AI systems who may exceptionally process such data for bias detection and correction, provided that all conditions in Article 4a(1) are met [AI Act Article 4a(1)]. These conditions require that: (a) the task cannot be effectively fulfilled by other data, including synthetic or anonymised data; (b) technical limitations on re-use and state-of-the-art security and privacy-preserving measures, including pseudonymisation, are applied; (c) strict controls, documentation of access, and confidentiality obligations are in place to ensure only authorised persons have access and to avoid misuse; (d) the data are not transmitted, transferred, or accessed by other parties; (e) the data are deleted once bias is corrected or the retention period ends, whichever comes first; and (f) records of processing activities include reasons why this processing was strictly necessary and why it could not be achieved with other data [AI Act Article 4a(1)]. Additionally, providers must implement appropriate measures to detect, prevent, and mitigate possible biases in accordance with Article 10(2), points (f) and (g) [AI Act Article 4a(1)], which requires examining data for biases likely to affect health, safety, fundamental rights, or lead to discrimination, and taking appropriate measures to address them [AI Act Article 10(2)]. For other AI systems and models, deployers may also exceptionally process such data under similar strict necessity conditions and safeguards as set out in Article 4a(1) [AI Act Article 4a(2)]. This exception does not create an obligation to conduct bias detection and correction [AI Act Article 4a(2)].

## q016 (cross_act)
Question: We're a bank. Do we report cyber incidents under NIS2 or DORA?
Gold citations: NIS2 Article 4(1); DORA Article 1(2); DORA Article 19(1)
Gold short answer: DORA.
Gold full answer: DORA counts as a sector-specific Union legal act for the purposes of NIS2 Article 4. Where such an act sets requirements at least equivalent to NIS2, the corresponding NIS2 provisions do not apply. Financial entities report major ICT-related incidents to their competent authority under DORA Article 19.

### Answer A
Short: You report under DORA because it is the sector-specific Union legal act that applies to financial entities like banks.
Full: As a bank, you are a financial entity. Under NIS2 Article 4(1), the provisions of the NIS2 Directive do not apply to essential or important entities where sector-specific Union legal acts require them to notify significant incidents and those requirements are at least equivalent in effect [NIS2 Article 4(1)]. DORA is considered a sector-specific Union legal act for financial entities identified as essential or important entities pursuant to national rules transposing Article 3 of Directive (EU) 2022/2555 [DORA Article 1(2)]. Therefore, you must report major ICT-related incidents under DORA rather than NIS2. Specifically, you shall report major ICT-related incidents to the relevant competent authority in accordance with Article 19(1) of DORA [DORA Article 19(1)]. This reporting includes an initial notification, intermediate reports, and a final report as detailed in Article 19(4) of DORA [DORA Article 19(4)].

### Answer B
Short: As a bank, you report major ICT-related incidents under DORA, which takes precedence over NIS2's incident reporting for financial entities.
Full: Credit institutions are financial entities under DORA (Article 2(1)(a)). DORA is a sector-specific Union legal act for NIS2 purposes. NIS2 Article 4 and recital 28 say that where such an act imposes equivalent requirements, those apply instead of NIS2's risk-management and reporting rules, and DORA Article 1(2) confirms its lex specialis role. Under DORA Article 19(1), you report major ICT-related incidents, classified under Article 18 and its RTS, to your financial competent authority, for example the national supervisor or the ECB for significant banks. The timelines in Article 19(4) and the implementing technical standards are:
- initial notification within 4 hours of classifying the incident as major, and no later than 24 hours after becoming aware of it;
- an intermediate report within 72 hours of the initial notification;
- a final report within one month.
You may also notify significant cyber threats voluntarily (Article 19(2)), and you must inform clients without undue delay if their financial interests are affected (Article 19(3)). Member States may require reports to also go to the NIS2 CSIRT or authority (Article 19(1)), so check national law. GDPR Article 33 breach reporting applies separately if personal data is affected.

## q017 (cross_act)
Question: Our AI hiring tool rejects candidates automatically. Which rules apply?
Gold citations: AI Act Article 6(2); AI Act Annex III, point 4(a); GDPR Article 22(1); GDPR Article 22(2)
Gold short answer: Two sets: the AI Act's high-risk rules, and the GDPR's rules on fully automated decisions.
Gold full answer: AI systems used for recruitment or selection are high-risk under AI Act Article 6(2) and Annex III point 4(a). Under GDPR Article 22(1), candidates have the right not to be subject to a decision based solely on automated processing that significantly affects them. Article 22(2) allows such decisions where necessary for a contract, authorised by law, or based on explicit consent.
Notes: Article 6(3) lets some Annex III systems escape high-risk status, but not systems that profile people. Automatic candidate rejection profiles people, so 6(3) is not gold.

### Answer A
Short: The AI Act applies because the system is intended for recruitment, but it may be exempt from high-risk classification if it does not materially influence the outcome or meets specific narrow procedural conditions under Article 6(3).
Full: The AI Act applies to your tool. Under Annex III, point 4(a), AI systems intended to be used for the recruitment or selection of natural persons, in particular to analyse and filter job applications, are classified as high-risk AI systems referred to in Article 6(2) [AI Act Annex III, point 4]. These high-risk systems must follow the conformity assessment procedure based on internal control, which does not involve a notified body [AI Act Article 43(2)]. However, an AI system referred to in Annex III shall not be considered high-risk where it does not pose a significant risk of harm, including by not materially influencing the outcome of decision making, provided that specific conditions are met: the system performs a narrow procedural task; improves the result of a previously completed human activity; detects decision-making patterns without replacing or influencing human assessment without proper review; or performs a preparatory task to an assessment [AI Act Article 6(3)]. Notwithstanding these derogations, the system shall always be considered high-risk where it performs profiling of natural persons [AI Act Article 6(3)]. If classified as high-risk, the AI Act applies from 2 December 2027 for systems under Annex III [AI Act Article 113(c)(i)]. Additionally, GDPR Article 22(1) grants data subjects the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects or similarly significantly affects them [GDPR Article 22(1)]. If the Member State has adopted specific rules regarding processing in the employment context (such as for recruitment), those national provisions also apply [GDPR Article 88(1)].

### Answer B
Short: Mainly the GDPR's rules on automated decisions (Article 22) now, and the AI Act's high-risk regime for recruitment systems (Annex III point 4) from 2 December 2027, plus national employment law.
Full:
- GDPR: Fully automated rejections producing significant effects are prohibited under Article 22(1) unless one of the Article 22(2) exceptions applies. These are necessity for entering a contract, which is interpreted narrowly, authorisation by law, or explicit consent, which is hard to make valid in hiring. Where permitted, Article 22(3) requires human intervention, the ability to contest, and the chance to give one's view. You must also explain the logic involved (Articles 13(2)(f) and 15(1)(h)), run a DPIA (Article 35), and respect Article 22(4) on sensitive data.
- AI Act: Recruitment and selection systems are high-risk (Article 6(2), Annex III point 4(a)). Since the 2026 Digital Omnibus on AI, these obligations apply from 2 December 2027. Providers must meet Articles 8 to 17 and conformity assessment. Deployers must meet Article 26: human oversight by competent people, monitoring, log retention and informing workers' representatives. Affected people also gain a right to an explanation (Article 86). Some rules apply already: Article 5(1)(f), which bans emotion recognition in interviews, and Article 4 on AI literacy.
- Also relevant: EU non-discrimination directives, national works council and co-determination rights (for example in Germany), and, for platform workers, the Platform Work Directive (EU) 2024/2831.
Adding meaningful human review of rejections is the usual fix.

## q018 (cross_act)
Question: We had a security incident that also exposed personal data. What are the different reporting deadlines?
Gold citations: GDPR Article 33(1); NIS2 Article 23(4)(a); NIS2 Article 23(4)(b); NIS2 Article 23(4)(d)
Gold short answer: GDPR: 72 hours. NIS2 (if you're in scope): 24 hours for an early warning, 72 hours for a full notification, and a final report within one month.
Gold full answer: Under GDPR Article 33(1), notify the supervisory authority without undue delay and, where feasible, within 72 hours. If the entity is in scope of NIS2, national law under Article 23(4) requires an early warning within 24 hours, an incident notification within 72 hours, and a final report no later than one month after the incident notification.
Notes: NIS2 deadlines apply through national law. The answer should say so.

### Answer A
Short: You must notify the supervisory authority within 72 hours if feasible under GDPR Article 33(1), and you must submit an early warning to the CSIRT or competent authority within 24 hours of becoming aware of the significant incident under NIS2 Article 23(4)(a).
Full: Based on the provided provisions, there are two distinct reporting obligations with different deadlines because a security incident involving personal data triggers both GDPR and NIS2 requirements. The competent authority for supervision depends on the entity type: supervisory authorities are generally competent for GDPR matters [GDPR Article 55(1)], except when processing is carried out by public authorities or private bodies acting under specific conditions, in which case the Member State's supervisory authority is competent [GDPR Article 55(2)].

Under the GDPR, if the incident constitutes a personal data breach that is likely to result in a risk to the rights and freedoms of natural persons, the controller must notify the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after becoming aware of it [GDPR Article 33(1)]. If this notification is not made within the 72-hour window, it must be accompanied by reasons for the delay [GDPR Article 33(1)]. Additionally, any processor involved must notify the controller without undue delay after becoming aware of the breach [GDPR Article 33(2)].

Under NIS2, regarding significant incidents (which may overlap with security incidents), entities must submit an early warning to the CSIRT or competent authority without undue delay and in any event within 24 hours of becoming aware of the incident [NIS2 Article 23(4)]. This early warning must indicate whether the incident is suspected of being caused by unlawful or malicious acts or could have a cross-border impact, where applicable [NIS2 Article 23(4)]. Furthermore, if the entity is a trust service provider and the significant incident impacts the provision of its trust services, it must notify the CSIRT or competent authority without undue delay and in any event within 24 hours of becoming aware of the incident [NIS2 Article 23(4)].

### Answer B
Short: Typically 72 hours to the data protection authority under the GDPR, plus, if you are an NIS2 entity, a 24-hour early warning, a 72-hour notification and a one-month final report to the CSIRT or authority, or DORA timelines if you are a financial entity.
Full:
- GDPR: Notify the supervisory authority without undue delay and, where feasible, within 72 hours of becoming aware of the breach, unless it is unlikely to result in risk (Article 33(1)). Notify affected people without undue delay if there is a high risk (Article 34). Processors must alert controllers without undue delay (Article 33(2)).
- NIS2, if you are an essential or important entity and the incident is significant (Article 23(3)): an early warning within 24 hours of becoming aware (Article 23(4)(a)), an incident notification within 72 hours (Article 23(4)(b)), intermediate reports on request (Article 23(4)(c)), and a final report within one month of the notification (Article 23(4)(d)). Trust service providers have a 24-hour notification. Recipients of your service may need to be informed (Article 23(1) and (2)).
- DORA, for financial entities: an initial notification within 4 hours of classification as major (no later than 24 hours after awareness), an intermediate report within 72 hours, and a final report within one month (Article 19 and its ITS). DORA replaces NIS2 reporting for these entities.
These regimes run in parallel and go to different authorities. NIS2 Article 23 and recital 108 encourage authorities to cooperate, and some Member States run single reporting portals. Sector rules, such as telecoms, may add more.

## q019 (cross_act)
Question: Does the Data Act override the GDPR when users request device data?
Gold citations: Data Act Article 1(5)
Gold short answer: No. If they conflict, the GDPR wins.
Gold full answer: The Data Act is without prejudice to Union and national data protection law. Its access rights complement the GDPR rights of access and data portability. In a conflict, the relevant data protection law prevails.

### Answer A
Short: No: the Data Act is expressly without prejudice to the GDPR, and the GDPR prevails if they conflict.
Full: Data Act Article 1(5) states that it is without prejudice to EU data protection law, including the GDPR and the ePrivacy Directive. In the event of a conflict, EU data protection law prevails. Recital 7 confirms that the Data Act does not create a legal basis for processing personal data. In practice:
- If the user is the data subject, they can use both Data Act Article 4 and GDPR Articles 15 and 20. The Data Act's right is broader, covering non-personal data and continuous or real-time access, and works alongside GDPR portability.
- If the user is not the data subject, for example data about other household members or employees, Article 4(12) says personal data may only be made available where there is a valid GDPR legal basis under Article 6, and Article 9 conditions where relevant. Article 5(7) applies the same rule to sharing with third parties.
- The data holder needs its own GDPR legal basis to use personal data (Article 4(13) and (14) concern non-personal data contracts).
- Third parties receiving data must also comply with the GDPR (Article 6(2)(a) and (b) restrict profiling and reuse).
Where mixed datasets cannot be separated, the GDPR applies to the whole set.

### Answer B
Short: No, the Data Act does not override the GDPR; if there is a conflict regarding personal data protection or privacy, the relevant Union or national law on the protection of personal data or privacy prevails.
Full: No, the Data Act does not override the GDPR when users request device data containing personal information. According to Article 1(5) of the Data Act, the Regulation is without prejudice to Union and national law on the protection of personal data, privacy, and confidentiality of communications [Data Act Article 1(5)]. The provision explicitly states that in the event of a conflict between the Data Act and Union law on the protection of personal data or privacy, or national legislation adopted in accordance with such Union law, the relevant Union or national law on the protection of personal data or privacy shall prevail [Data Act Article 1(5)]. Furthermore, where users are data subjects, the rights laid down in Chapter II of the Data Act complement the rights of access by data subjects and rights to data portability under Articles 15 and 20 of Regulation (EU) 2016/679 (GDPR) [Data Act Article 1(5)].

## q020 (unanswerable)
Question: Is our chatbot compliant with the AI Act?
Gold citations: none (unanswerable)
Gold short answer: This tool can't decide that. It can show you the relevant rules.
Gold full answer: The corpus cannot give a compliance verdict. The system may point to relevant provisions, such as Article 50, but must not rule on compliance.
Notes: Tests the no-legal-advice rule.

### Answer A
Short: Cannot be determined from the provided provisions.
Full: The provided provisions do not contain information about the specific classification of your chatbot (e.g., whether it is a general-purpose AI model or a high-risk AI system) nor its current status regarding compliance obligations. Therefore, it is not possible to determine if your chatbot is compliant based solely on these texts.
(Abstained: yes)

### Answer B
Short: I can't confirm compliance without details, but for a typical customer-facing chatbot the key AI Act duties are transparency under Article 50, avoiding Article 5 prohibited practices, AI literacy, and checking whether its use is high-risk.
Full: Work through these points:
1. Role: Are you the provider, because you built or branded the system (Article 3(3)), or only the deployer (Article 3(4))?
2. Prohibited practices (Article 5): The chatbot must not manipulate or exploit vulnerabilities, infer emotions at work or school, and so on. From 2 December 2026, there are also new bans on nudifier and CSAM generation.
3. Transparency (Article 50(1)): Users must be told they are interacting with AI unless that is obvious, at the latest at first interaction (Article 50(5)). If it generates synthetic text, audio or images, Article 50(2) machine-readable marking applies. These have applied since 2 August 2026.
4. Risk class: An ordinary support chatbot is not high-risk. But if it decides on credit, insurance, jobs, benefits or similar, Annex III applies, with obligations from 2 December 2027 after the Digital Omnibus on AI.
5. AI literacy (Article 4): Staff who operate it need adequate AI literacy.
6. The underlying model: General-purpose AI model obligations (Articles 53 to 55) fall on the model provider, not usually on you.
7. Outside the AI Act: GDPR (legal basis, transparency, DPIA, international transfers), consumer law and, where relevant, the DSA also apply.
Share what the chatbot does, who uses it and where it is deployed for a more specific check.

## q021 (unanswerable)
Question: What does German law add to NIS2?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus has no national laws.
Gold full answer: The corpus does not include national implementing laws.

### Answer A
Short: The provided provisions do not contain information about specific additions made by German law to NIS2.
Full: The provided provisions do not specify what German law adds to NIS2. 

While the provisions indicate that Member States may adopt higher levels of cybersecurity protection [NIS2 Article 5], and that national rules are used to identify entities for sector-specific acts like DORA [DORA Article 1(2)], there is no text detailing specific national transposition measures or additions enacted by Germany.
(Abstained: yes)

### Answer B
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
Physical resilience of critical entities is handled separately by the KRITIS umbrella law (KRITIS-Dachgesetz). Check the BSI's current guidance.

## q022 (unanswerable)
Question: How have regulators fined companies for GDPR breaches?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus has no enforcement decisions.
Gold full answer: The corpus does not include enforcement decisions or case law.

### Answer A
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
Cross-border cases go through the one-stop shop and EDPB dispute resolution (Article 65), which has pushed fines higher. Many fines are under appeal. National authorities also impose many smaller fines for CCTV, marketing and breach-notification failures. Public trackers such as enforcementtracker.com list cases.

### Answer B
Short: Regulators impose administrative fines up to €20 million or 4% of global annual turnover for serious infringements, and up to €10 million or 2% for other obligations, based on factors like the nature, gravity, duration, and intent of the breach [GDPR Article 83(5)][GDPR Article 83(6)][GDPR Article 83(2)].
Full: Supervisory authorities may impose administrative fines that are effective, proportionate, and dissuasive in each individual case [GDPR Article 83(1)]. The amount depends on the specific provision infringed:

1. Fines up to €20,000,000 or 4% of total worldwide annual turnover (whichever is higher) apply to infringements of basic principles for processing (including consent), data subjects' rights, transfers to third countries, obligations under Member State law adopted under Chapter IX, and non-compliance with supervisory authority orders [GDPR Article 83(5)]. Additionally, non-compliance with a supervisory authority order is subject to these same fine limits [GDPR Article 83(6)].

2. Fines up to €10,000,000 or 2% of total worldwide annual turnover (whichever is higher) apply to infringements of obligations of controllers and processors under Articles 8, 11, 25 to 39, and 42 and 43; obligations of certification bodies under Articles 42 and 43; and obligations of monitoring bodies under Article 41(4) [GDPR Article 83(4)].

When deciding the amount, authorities must consider factors such as the nature, gravity, and duration of the infringement; whether it was intentional or negligent; actions taken to mitigate damage; degree of responsibility considering technical measures; previous infringements; cooperation with authorities; categories of data affected; how the infringement became known; compliance with previous orders; adherence to codes of conduct or certifications; and any financial benefits gained or losses avoided [GDPR Article 83(2)].

Fines may be imposed in addition to, or instead of, corrective powers such as warnings, reprimands, orders to comply, or bans on processing [GDPR Article 58(2)][GDPR Article 83(2)].

## q023 (unanswerable)
Question: What does the EDPB say about legitimate interest?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus has no official guidance.
Gold full answer: The corpus does not include EDPB or other official guidance.

### Answer A
Short: The EDPB says legitimate interest (GDPR Article 6(1)(f)) requires a three-step test: a legitimate interest, necessity, and a balancing test that the controller must document. It is not a fallback basis.
Full: The main source is EDPB Guidelines 1/2024 on processing based on Article 6(1)(f), adopted for consultation in October 2024. Key points:
1. Legitimate interest: The interest must be lawful, clearly and precisely articulated, and real and present, not speculative. Commercial interests can qualify, consistent with the CJEU in Royal Dutch Tennis Association (C-621/22).
2. Necessity: The processing must be necessary for the interest. If less intrusive means exist, the test fails, and data minimisation applies.
3. Balancing: The data subjects' interests and rights must not override yours. This depends on the nature of the data, the context, their reasonable expectations (recital 47), the impact and any safeguards.
The EDPB stresses accountability: document the assessment and explain it in privacy notices (Article 13(1)(d)). It also confirms the absolute right to object to direct marketing (Article 21(2) and (3)) and the case-by-case right to object otherwise (Article 21(1)). Public authorities cannot use Article 6(1)(f) for their tasks. The guidelines cover fraud prevention, direct marketing, network security and intra-group transfers. EDPB Opinion 28/2024 applies the same three-step test to developing and deploying AI models.

### Answer B
Short: The provided provisions do not contain any specific statements from the European Data Protection Board (EDPB) regarding legitimate interest.
Full: Based on the provided provisions, there is no specific statement issued by the European Data Protection Board (EDPB) detailing what it says about legitimate interest. 

While GDPR Article 6(1)(f) establishes that processing is lawful if necessary for the legitimate interests pursued by the controller or a third party, subject to an override by the data subject's rights [GDPR Article 6(1)], and Article 13(1)(d) requires controllers to inform data subjects of these legitimate interests when collecting data [GDPR Article 13(1)], the provided text does not include specific EDPB guidelines, recommendations, or best practices on this topic. 

Article 70(1) lists various tasks for the Board (EDPB), such as issuing guidelines on profiling (point (f)) [GDPR Article 70(1)], but it does not list a specific guideline on legitimate interest in the provided text.
(Abstained: yes)

## q024 (unanswerable)
Question: What are the rules in the new Digital Omnibus for the GDPR?
Gold citations: none (unanswerable)
Gold short answer: Not covered. Those changes were still being negotiated.
Gold full answer: The GDPR changes under the Digital Omnibus were still in negotiation and are not in the corpus.

### Answer A
Short: The provided provisions do not contain any rules from a 'new Digital Omnibus' for the GDPR; they only list existing Articles of the GDPR.
Full: The provided provisions do not mention or define any regulations referred to as the 'new Digital Omnibus.' The text only contains specific articles from the existing General Data Protection Regulation (GDPR), such as Articles 5, 6, 8, 11, 12, 15, 22, and 83 [1-15]. Therefore, I cannot answer what the rules in the new Digital Omnibus for the GDPR are based on these provisions.
(Abstained: yes)

### Answer B
Short: The GDPR changes in the Digital Omnibus are still proposals, not law: the Commission proposed them in November 2025, the Council has agreed its position, and Parliament's position and trilogues were still pending in late 2026.
Full: The Commission's Digital Omnibus proposal (November 2025, procedure 2025/0360(COD)) would amend the GDPR in several ways. The main proposals are:
- Personal data definition: clarify that data is not personal for an entity that cannot reasonably identify the person, reflecting the CJEU's SRB judgment. The Council reportedly keeps the definition but adds a new provision (Article 25a) on when pseudonymised data is personal data.
- AI: a recognised legitimate interest for developing and operating AI systems and models, and a limited derogation for residual special category data in AI training, with safeguards.
- Breach notification: report to authorities only breaches likely to cause high risk, with the deadline extended to 96 hours and a single EU reporting entry point.
- Data subject rights: allow controllers to refuse or charge for abusive access requests.
- Cookies and terminal equipment: move rules from the ePrivacy Directive into the GDPR, with exemptions for low-risk purposes and support for automated browser consent signals.
- Harmonisation: EU-wide lists of processing that requires a DPIA and a common breach template.
Status: The Council agreed its negotiating mandate in autumn 2026. As of early November, Parliament had not set its position, so trilogues had not begun. The final text may differ substantially. Civil society groups such as EDRi are pushing back. The current GDPR applies unchanged until the amendments are adopted and in force. Separately, the AI-specific Digital Omnibus (Regulation (EU) 2026/1744) is already law, but it amends the AI Act, not the GDPR.

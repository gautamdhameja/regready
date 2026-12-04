# Blind scoring sheet

## q001 (lookup)
Question: We're adding an AI chat assistant to our app. Do we have to tell users they're talking to an AI?
Gold citations: AI Act Article 50(1)
Gold short answer: Yes, unless it's already obvious to users that they're talking to an AI.
Gold full answer: Providers must design AI systems that interact directly with people so that those people are informed they are interacting with an AI system. This does not apply where it is obvious to a reasonably well-informed, observant and circumspect person, given the circumstances and context of use.
Notes: Plain-language wording avoids 'interact directly with natural persons'. The duty is on providers. Under Article 3(3), a company that puts the assistant into service under its own name is a provider, even if it did not build the model.

### Answer A
Short: Yes, you must inform users that they are interacting with an AI system at the latest at the time of their first interaction, unless it is already obvious to a reasonably well-informed, observant and circumspect person given the context.
Full: Under the AI Act, providers of AI systems intended to interact directly with natural persons must ensure that those persons are informed they are interacting with an AI system [AI Act Article 50(1)]. This obligation applies unless it is obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect, taking into account the circumstances and context of use [AI Act Article 50(1)]. The information must be provided in a clear and distinguishable manner at the latest at the time of the first interaction or exposure [AI Act Article 50(5)]. This transparency obligation does not apply to AI systems authorised by law to detect, prevent, investigate or prosecute criminal offences, unless those systems are available for the public to report a criminal offence [AI Act Article 50(1)]. Additionally, this requirement is without prejudice to other transparency obligations laid down in Union or national law for deployers of AI systems [AI Act Article 50(6)].

### Answer B
Short: Yes, you must inform users that they are interacting with an AI system at the latest at the time of the first interaction, unless it is obvious to a reasonably well-informed, observant and circumspect person given the context.
Full: Under the AI Act, providers and deployers of AI systems intended to interact directly with natural persons must ensure that those persons are informed that they are interacting with an AI system [AI Act Article 50(1)]. This information must be provided in a clear and distinguishable manner at the latest at the time of the first interaction or exposure [AI Act Article 50(5)]. However, this obligation does not apply if it is obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect, taking into account the circumstances and context of use [AI Act Article 50(1)]. Additionally, these transparency obligations do not affect other requirements under Chapter III or other transparency obligations laid down in Union or national law for deployers of AI systems [AI Act Article 50(6)].

## q002 (lookup)
Question: We had a database leak with customer emails in it. How fast do we have to report it, and to whom?
Gold citations: GDPR Article 33(1)
Gold short answer: Within 72 hours, to your data protection authority.
Gold full answer: The controller must notify the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after becoming aware of the breach. Notification is not needed if the breach is unlikely to result in a risk to people's rights and freedoms. A notification made after 72 hours must give the reasons for the delay.

### Answer A
Short: You must notify the supervisory authority without undue delay and, where feasible, no later than 72 hours after becoming aware of the breach [GDPR Article 33(1)].
Full: Under the GDPR, you are required to report a personal data breach (defined as a breach of security leading to unauthorized access to personal data, such as customer emails) to the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after having become aware of it [GDPR Article 33(1)]. This obligation applies unless the breach is unlikely to result in a risk to the rights and freedoms of natural persons [GDPR Article 33(1)]. The competent supervisory authority is generally the one for the territory of the Member State where you are established or where the processing occurs [GDPR Article 55(1)].

Additionally, if the breach is likely to result in a high risk to the rights and freedoms of natural persons, you must also communicate the breach to the affected data subjects without undue delay [GDPR Article 34(1)]. You must document the facts, effects, and remedial action taken regarding the breach to enable the supervisory authority to verify compliance [GDPR Article 33(5)].

If your organization is classified as an essential or important entity under NIS2, you also have separate reporting obligations for significant incidents. You must notify your CSIRT or competent authority without undue delay [NIS2 Article 23(1)]. Specifically, you must submit an early warning within 24 hours of becoming aware of the incident and an incident notification within 72 hours [NIS2 Article 23(4)]. If the NIS2 infringement entails a personal data breach, the NIS2 competent authorities must inform the GDPR supervisory authorities without undue delay [NIS2 Article 35(1)].

### Answer B
Short: You must notify the relevant supervisory authority without undue delay and, where feasible, no later than 72 hours after becoming aware of the breach [GDPR Article 33(1)].
Full: Because the leak involves customer emails, it constitutes a personal data breach as defined in Article 4(12) [GDPR Article 4(12)]. Under the GDPR, you are required to notify the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after having become aware of it, unless the breach is unlikely to result in a risk to the rights and freedoms of natural persons [GDPR Article 33(1)]. If the notification is not made within the 72-hour window, it must be accompanied by reasons for the delay [GDPR Article 33(1)]. The competent supervisory authority is determined by Article 55(1), which states that each authority is competent on the territory of its own Member State [GDPR Article 55(1)]. Additionally, if you are acting as a processor, you must notify the controller without undue delay after becoming aware of the breach [GDPR Article 33(2)].

If your organization is classified as an essential or important entity under NIS2, you also have separate reporting obligations for significant incidents. You must notify your CSIRT or competent authority without undue delay [NIS2 Article 23(1)]. Specifically, you must submit an early warning within 24 hours of becoming aware of the incident and an incident notification within 72 hours [NIS2 Article 23(4)]. However, if the NIS2 competent authorities become aware that an infringement entails a personal data breach as defined in GDPR Article 4(12) which is to be notified pursuant to GDPR Article 33, they must inform the supervisory authorities referred to in GDPR Articles 55 or 56 without undue delay [NIS2 Article 35(1)].

The provisions provided do not specify how to determine if your organization is an 'essential' or 'important' entity under NIS2, nor do they provide guidance on which specific supervisory authority is competent if cross-border processing is involved (which would be determined by GDPR Article 56). Furthermore, the provisions do not detail the requirements for communicating the breach to the data subjects themselves, other than stating that this is required if the breach is likely to result in a high risk [GDPR Article 34(1)].

## q003 (lookup)
Question: A customer wants all the data our smart thermostat collects about them. Do we have to give it?
Gold citations: Data Act Article 4(1)
Gold short answer: Yes, free of charge, if they can't get it directly from the device.
Gold full answer: Where the user cannot access the data directly from the connected product or related service, the data holder must make readily available data and the metadata needed to interpret it accessible to the user. This must happen without undue delay, free of charge, in a structured, commonly used and machine-readable format, and where feasible continuously and in real time.
Notes: Article 3(1) is a product design duty, not the user's right to the data. It is not needed for this answer, so it is not gold.

### Answer A
Short: Yes, you must make the product and related service data available to the user free of charge in a machine-readable format upon request, but only if that data is not 'inferred or derived' through proprietary algorithms.
Full: Under the Data Act, you are required to make data accessible to the user. Specifically, where data cannot be directly accessed by the user from the connected product (the smart thermostat), you must make readily available data and relevant metadata accessible to the user without undue delay [Data Act Article 4(1)]. This data must be provided easily, securely, free of charge, in a comprehensive, structured, commonly used and machine-readable format, and where relevant and technically feasible, continuously and in real-time [Data Act Article 4(1)]. The request can be made via simple electronic means where technically feasible [Data Act Article 4(1)].

However, this obligation applies to 'product data' and 'related service data', which are defined as data representing the digitisation of user actions and events, including raw or pre-processed data from sensors (such as temperature, position, etc.) and metadata like timestamps [Data Act Recital 15]. You do not have to provide data that is 'inferred or derived' from such data, particularly if it results from additional investments in proprietary, complex algorithms (e.g., sensor fusion using proprietary software), unless otherwise agreed between the user and the data holder [Data Act Recital 15].

If the data contains personal data, you must also ensure there is a valid legal basis for processing under GDPR Article 6 and, where relevant, Article 9 before making it available to any third party if the user requests sharing with one [Data Act Article 5(7)]. If the user is requesting the data for themselves, the Data Act grants them the right to access this data [Data Act Article 4(1)], complementing their rights under GDPR Article 15 (Right of access) which includes confirmation of processing and access to personal data [GDPR Article 15(1)]. You must not require information beyond what is necessary to verify the user's identity [Data Act Article 4(5)].

### Answer B
Short: Yes, you must make the product and related service data generated by the use of the thermostat available to the user without undue delay, free of charge, and in a machine-readable format upon request.
Full: Under the Data Act, you are required to make data accessible to the user. Specifically:

1. **Scope of Data**: You must provide product data (generated by the use of the connected thermostat) and related service data (generated during the provision of a related service) [Data Act Recital 15]. This includes data recorded intentionally or indirectly from user actions, such as data from sensors, embedded applications indicating hardware status, and data generated even when the product is in stand-by mode [Data Act Recital 15]. The data must include relevant metadata, such as basic context and timestamp [Data Act Recital 15].

2. **Exclusions**: You are not required to provide information that is inferred or derived from the raw data through proprietary, complex algorithms (e.g., sensor fusion using proprietary software), unless otherwise agreed between you and the user [Data Act Recital 15].

3. **Format and Conditions**: The data must be made available easily, securely, free of charge, in a comprehensive, structured, commonly used, and machine-readable format [Data Act Article 4(1)]. It should be provided without undue delay upon a simple electronic request where technically feasible [Data Act Article 4(1)]. Where relevant and technically feasible, the data should be provided continuously and in real-time [Data Act Article 4(1)]. The quality of the data provided must be the same as that available to you as the data holder [Data Act Article 4(1)].

4. **Verification**: You may only require information from the user that is necessary to verify their status as a user [Data Act Article 4(5)]. You must not keep log data on the user's access beyond what is necessary for executing the request and maintaining security [Data Act Article 4(5)].

5. **Personal Data**: If the data contains personal data of a subject other than the user requesting it, you may only share it with a third party if there is a valid legal basis under GDPR (Article 6) and relevant conditions are met [Data Act Article 5(7)]. However, for direct access by the user themselves, the primary obligation is to provide the data as described above [Data Act Article 4(1)].

## q004 (lookup)
Question: We want to use a tool that reads employees' emotions from their webcam during meetings. Is that allowed?
Gold citations: AI Act Article 5(1)(f)
Gold short answer: No. It's banned, unless it's for medical or safety reasons.
Gold full answer: Placing on the market, putting into service for this purpose, or using AI systems to infer the emotions of people in the workplace or in education institutions is a prohibited practice. The exception is AI systems intended for medical or safety reasons.
Notes: Point (f) sits in the first subparagraph of Article 5(1).

### Answer A
Short: No, it is prohibited to use AI systems to infer emotions in the workplace, unless the system is intended for medical or safety reasons.
Full: Under the AI Act, the use of an AI system to infer the emotions of a natural person in the areas of workplace and education institutions is prohibited [AI Act Article 5(1)], point (f). This prohibition applies with the exception that it does not cover uses intended to be put in place or into the market for medical or safety reasons [AI Act Article 5(1)], point (f).

Additionally, such processing involves biometric data for the purpose of uniquely identifying a natural person or inferring sensitive characteristics, which is generally prohibited under GDPR Article 9(1) [GDPR Article 9(1)]. While there are exceptions for processing special categories of personal data under GDPR Article 9(2), such as explicit consent [GDPR Article 9(2)], point (a) or necessary reasons of substantial public interest [GDPR Article 9(2)], point (g), the specific prohibition in the AI Act regarding workplace emotion recognition stands as the primary constraint on this practice.

Furthermore, deployers of emotion recognition systems are required to inform the natural persons exposed to the system about its operation and process personal data in accordance with GDPR [AI Act Article 50(3)]. However, since the use itself is prohibited under Article 5(1)(f) of the AI Act (except for medical/safety reasons), the transparency obligation does not legitimize the prohibited use.

### Answer B
Short: No, it is prohibited to use AI systems to infer emotions in the workplace, unless the system is intended for medical or safety reasons.
Full: Under the AI Act, the use of an AI system to infer emotions in the areas of workplace and education institutions is prohibited [AI Act Article 5(1)], point (f). This prohibition applies unless the use of the AI system is intended to be put in place or into the market for medical or safety reasons [AI Act Article 5(1)], point (f).

Additionally, if such a system were deployed, deployers would have an obligation to inform the natural persons exposed to the system about its operation and process personal data in accordance with GDPR and related directives [AI Act Article 50(3)]. However, since the primary use case described (reading emotions during meetings) falls under the general prohibition for workplaces without the specified medical or safety exception, the practice is not allowed.

## q005 (definition)
Question: We replace user names with random IDs. Is that still personal data?
Gold citations: GDPR Article 4(1); GDPR Article 4(5)
Gold short answer: Yes. It's still personal data.
Gold full answer: Replacing names with IDs is pseudonymisation: the data can no longer be linked to a person without additional information that is kept separately. The data still relates to a person who can be identified with that additional information, so it remains personal data under the GDPR.
Notes: Recital 26 states this directly, but the consolidated GDPR has no recitals. The answer must be inferred from the articles.

### Answer A
Short: Yes, it is still personal data because the data can be attributed to a specific person using additional information kept separately.
Full: Yes, replacing user names with random IDs results in pseudonymised data, which remains personal data under the GDPR. According to Article 4(5), 'pseudonymisation' means processing personal data so it can no longer be attributed to a specific data subject without additional information, provided that such additional information is kept separately and subject to technical and organisational measures [GDPR Article 4(5)]. Since the random IDs are not sufficient on their own to identify the individual without this separate additional information, the data falls under the definition of pseudonymisation. Article 4(1) defines 'personal data' as any information relating to an identified or identifiable natural person, and an identifiable person is one who can be identified indirectly [GDPR Article 4(1)]. The AI Act also aligns with this by defining personal data according to GDPR Article 4(1) [AI Act Article 3(50)] and non-personal data as data other than personal data [AI Act Article 3(51)]. Therefore, because the data can still be linked back to an individual via the separate additional information, it is considered personal data.

### Answer B
Short: Yes, it is still personal data because the individuals can be identified using additional information kept separately.
Full: Replacing user names with random IDs constitutes pseudonymisation, which means the data remains personal data [GDPR Article 4(5)]. Pseudonymisation is defined as processing where data can no longer be attributed to a specific data subject without the use of additional information, provided that such additional information is kept separately and subject to technical and organisational measures [GDPR Article 4(5)]. Personal data is defined as any information relating to an identified or identifiable natural person, and an identifiable person is one who can be identified indirectly by reference to an identifier [GDPR Article 4(1)]. Since the random IDs allow for identification when combined with the separately kept additional information, the data falls under this definition [GDPR Article 4(1)].

## q006 (definition)
Question: What counts as a 'deployer' if we only use an AI tool we bought?
Gold citations: AI Act Article 3(4)
Gold short answer: You are a deployer: anyone who uses an AI system for professional purposes.
Gold full answer: A deployer is a natural or legal person, public authority, agency or other body using an AI system under its authority, except where the AI system is used in the course of a personal non-professional activity.
Notes: Article 3 uses numbered definitions. Definition number is treated as the paragraph.

### Answer A
Short: A natural or legal person using the AI system under their authority counts as a deployer, unless the use is for a purely personal non-professional activity.
Full: Under Article 3(4) of the AI Act, a 'deployer' is defined as a natural or legal person, public authority, agency or other body using an AI system under its authority [AI Act Article 3(4)]. However, this definition excludes cases where the AI system is used in the course of a personal non-professional activity [AI Act Article 3(4)]. This exclusion is confirmed by Article 2(10), which states that the Regulation does not apply to obligations of deployers who are natural persons using AI systems in the course of a purely personal non-professional activity [AI Act Article 2(10)].

### Answer B
Short: You count as a deployer if you are using the AI system under your authority for professional purposes, but not if you are using it for purely personal, non-professional activities.
Full: Under the AI Act, a 'deployer' is defined as a natural or legal person, public authority, agency or other body using an AI system under its authority [AI Act Article 3(4)]. However, this definition explicitly excludes situations where the AI system is used in the course of a personal non-professional activity [AI Act Article 3(4)]. Furthermore, the Regulation does not apply to obligations of deployers who are natural persons using AI systems in the course of a purely personal non-professional activity [AI Act Article 2(10)].

## q007 (definition)
Question: What does 'related service' mean for a connected device?
Gold citations: Data Act Article 2(6)
Gold short answer: Software or a digital service the device needs to work, or that later adds to or updates its features.
Gold full answer: A related service is a digital service, other than an electronic communications service, including software, connected with the product at the time of purchase, rent or lease so that its absence would prevent the product from performing one or more functions. It also covers services later connected by the manufacturer or a third party to add to, update or adapt the product's functions.

### Answer A
Short: A related service is a digital service (excluding electronic communications services) that is connected to the product at the time of purchase, rent, or lease such that its absence would prevent the product from performing one or more of its functions, or which is subsequently connected by the manufacturer or a third party to add to, update, or adapt the product's functions [Data Act Article 2(6)].
Full: Under the Data Act, a 'related service' is defined as a digital service, other than an electronic communications service, including software, which meets specific connectivity and functional criteria [Data Act Article 2(6)].

The definition includes two scenarios:
1. The service is connected with the product at the time of the purchase, rent, or lease in such a way that its absence would prevent the connected product from performing one or more of its functions [Data Act Article 2(6)].
2. The service is subsequently connected to the product by the manufacturer or a third party to add to, update, or adapt the functions of the connected product [Data Act Article 2(6)].

Recital 17 clarifies that related services involve the exchange of data between the connected product and the service provider and are explicitly linked to the operation of the connected product's functions, such as services that transmit commands impacting the product's action or behaviour [Data Act Recital 17]. Services that do not have an impact on the operation of the connected product and do not involve transmitting data or commands to it should not be considered related services; examples of excluded services include auxiliary consulting, analytics, financial services, regular repair and maintenance, power supply, and connectivity supply [Data Act Recital 17].

Additionally, references to connected products or related services in the Regulation also include virtual assistants insofar as they interact with a connected product or related service [Data Act Article 1(4)].

### Answer B
Short: A related service is a digital service (excluding electronic communications services) that is connected to the product at purchase or later to enable its functions or add/update them, and which involves data exchange or commands impacting the product's operation.
Full: Under the Data Act, a 'related service' is defined as a digital service, other than an electronic communications service, including software [Data Act Article 2(6)]. It must be connected with the product at the time of purchase, rent, or lease in such a way that its absence would prevent the connected product from performing one or more of its functions, or it may be subsequently connected by the manufacturer or a third party to add to, update, or adapt the functions of the connected product [Data Act Article 2(6)].

This definition explicitly includes virtual assistants insofar as they interact with a connected product or related service [Data Act Article 1(4)].

For a service to qualify as a 'related service', it must involve the exchange of data between the connected product and the service provider and be explicitly linked to the operation of the connected product's functions, such as services that transmit commands impacting the product's action or behaviour [Data Act Recital 17]. Services that do not impact the operation of the connected product and do not involve transmitting data or commands to it are not considered related services; examples of excluded services include auxiliary consulting, analytics, financial services, regular repair and maintenance, power supply, and the supply of connectivity [Data Act Recital 17]. Related services may be offered as part of the purchase, rent, or lease contract or by a third party, and users may reasonably expect them based on the nature of the product or public statements by sellers or manufacturers [Data Act Recital 17].

## q008 (identifier)
Question: What does Annex III of the AI Act cover?
Gold citations: AI Act Annex III
Gold short answer: The list of uses that make an AI system high-risk, such as hiring, education and credit scoring.
Gold full answer: Annex III lists the high-risk AI systems referred to in Article 6(2), grouped in eight areas: biometrics; critical infrastructure; education and vocational training; employment and workers' management; access to essential private and public services; law enforcement; migration, asylum and border control; and administration of justice and democratic processes.

### Answer A
Short: Annex III covers high-risk AI systems in eight specific areas: biometrics, critical infrastructure, education and vocational training, employment, access to essential services, law enforcement, migration and border control, and the administration of justice and democratic processes.
Full: Annex III of the AI Act lists the use-cases for high-risk AI systems pursuant to Article 6(2) [AI Act Annex III]. These systems are considered high-risk if they fall into any of the following areas [AI Act Article 6(2)]:

1. Biometrics, where permitted under Union or national law: this includes remote biometric identification systems (excluding verification solely to confirm identity), AI systems for biometric categorisation based on sensitive attributes, and emotion recognition systems [AI Act Annex III].
2. Critical infrastructure: AI systems used as safety components in managing critical digital infrastructure, road traffic, or the supply of water, gas, heating, or electricity [AI Act Annex III].
3. Education and vocational training: AI systems used to determine access or admission, evaluate learning outcomes, assess appropriate education levels, or monitor student behaviour during tests [AI Act Annex III].
4. Employment, workers' management and access to self-employment: AI systems used for recruitment, selection, evaluating candidates, making decisions on work-related relationships (promotion, termination), allocating tasks based on behaviour or traits, or monitoring employee performance and behaviour [AI Act Annex III].
5. Access to and enjoyment of essential private and public services: AI systems used by public authorities to evaluate eligibility for benefits (including healthcare), assess creditworthiness (excluding fraud detection), perform risk assessment in life and health insurance, or manage emergency calls and dispatching [AI Act Annex III].
6. Law enforcement, where permitted under Union or national law: AI systems used to assess victimisation risk, act as polygraphs, evaluate evidence reliability, assess offending/re-offending risk (not solely based on profiling), or profile persons during criminal investigations [AI Act Annex III].
7. Migration, asylum and border control management, where permitted under Union or national law: AI systems used as polygraphs, assess risks posed by individuals entering the territory, assist in examining asylum/visa applications, or detect/recognise/identify persons (excluding travel document verification) [AI Act Annex III].
8. Administration of justice and democratic processes: AI systems used to assist judicial authorities in researching facts/law or alternative dispute resolution, and AI systems influencing election outcomes or voting behaviour (excluding administrative campaign tools) [AI Act Annex III].

An AI system listed in Annex III is not considered high-risk if it does not pose a significant risk to health, safety, or fundamental rights, such as when it performs narrow procedural tasks, improves previously completed human activities, detects decision-making patterns without replacing human assessment, or performs preparatory tasks, unless it involves profiling of natural persons [AI Act Article 6(3)].

### Answer B
Short: Annex III covers specific areas where AI systems are classified as high-risk, including biometrics, critical infrastructure, education, employment, essential services, law enforcement, migration, and democratic processes.
Full: Annex III of the AI Act lists the use-cases for high-risk AI systems pursuant to Article 6(2) [AI Act Annex III]. These areas include: 1. Biometrics, such as remote biometric identification, categorisation based on sensitive attributes, and emotion recognition [1, point 1]; 2. Critical infrastructure, specifically safety components in digital infrastructure, road traffic, or utilities like water, gas, heating, or electricity [1, point 2]; 3. Education and vocational training, including systems for admission, evaluating learning outcomes, assessing education levels, and monitoring student behaviour during tests [1, point 3]; 4. Employment and workers' management, covering recruitment, selection, decisions affecting work relationships, task allocation based on traits, and performance monitoring [1, point 4]; 5. Access to essential private and public services, such as evaluating eligibility for benefits, creditworthiness assessment (excluding fraud detection), insurance risk pricing, and emergency call dispatching [1, point 5]; 6. Law enforcement, including risk assessment for victims, polygraphs, evidence reliability evaluation, profiling for criminal offences, and assessing recidivism risks [1, point 6]; 7. Migration, asylum, and border control, involving polygraphs, risk assessment of persons entering the territory, examination of asylum or visa applications, and identification of natural persons [1, point 7]; and 8. Administration of justice and democratic processes, such as assisting judicial authorities in interpreting law and influencing election outcomes or voting behaviour [1, point 8]. These systems are considered high-risk under Article 6(2) [AI Act Article 6(2)].

## q009 (identifier)
Question: What does Article 21 of NIS2 require?
Gold citations: NIS2 Article 21(1); NIS2 Article 21(2)
Gold short answer: Appropriate cybersecurity measures, including at least ten listed basics such as incident handling, backups, supply chain security and multi-factor authentication.
Gold full answer: Member States must ensure that essential and important entities take appropriate and proportionate technical, operational and organisational measures to manage risks to their network and information systems. Paragraph 2 lists minimum measures: risk analysis and security policies, incident handling, business continuity, supply chain security, secure development and vulnerability handling, effectiveness assessment, cyber hygiene and training, cryptography, human resources security and access control, and multi-factor authentication.
Notes: Directive: obligations reach companies through national law.

### Answer A
Short: Article 21 requires essential and important entities to implement appropriate and proportionate cybersecurity risk-management measures based on an all-hazards approach, including at least ten specific categories of controls such as incident handling, supply chain security, and multi-factor authentication.
Full: Under NIS2, Article 21 imposes the following requirements on essential and important entities:

1. **General Obligation**: Member States must ensure that these entities take appropriate and proportionate technical, operational, and organisational measures to manage risks to the security of their network and information systems and to prevent or minimise the impact of incidents [NIS2 Article 21(1)]. These measures must be based on the state-of-the-art, relevant standards, and cost considerations, ensuring a level of security appropriate to the risks posed [NIS2 Article 21(1)]. When assessing proportionality, entities must consider their exposure to risks, size, likelihood of incidents, and severity including societal and economic impact [NIS2 Article 21(1)].

2. **Specific Measures**: The measures must be based on an all-hazards approach and include at least the following:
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

3. **Supply Chain Considerations**: When considering measures regarding supply chain security (point (d)), entities must take into account vulnerabilities specific to each direct supplier and service provider, the overall quality of products and cybersecurity practices of suppliers (including secure development procedures), and the results of coordinated security risk assessments of critical supply chains carried out in accordance with Article 22(1) [NIS2 Article 21(3)].

4. **Corrective Measures**: If an entity finds that it does not comply with the measures provided for in paragraph 2, it must take all necessary, appropriate and proportionate corrective measures without undue delay [NIS2 Article 21(4)].

5. **Implementing Acts**: The Commission is required to adopt implementing acts laying down technical and methodological requirements for specific service providers (such as DNS, cloud computing, data centres, etc.) by 17 October 2024 [NIS2 Article 21(5)]. The Commission may also adopt such acts for other essential and important entities as necessary [NIS2 Article 21(5)]. These acts are adopted following the examination procedure referred to in Article 39(2) [NIS2 Article 21(5)].

### Answer B
Short: Article 21 requires essential and important entities to implement appropriate and proportionate technical, operational, and organisational cybersecurity risk-management measures based on an all-hazards approach, which must include at least ten specific categories of controls such as risk analysis, incident handling, and supply chain security.
Full: Article 21 of the NIS2 Directive imposes several obligations on essential and important entities [NIS2 Article 21(1)]. Member States must ensure that these entities take appropriate and proportionate technical, operational, and organisational measures to manage risks to their network and information systems and to prevent or minimise the impact of incidents [NIS2 Article 21(1)]. These measures must be based on an all-hazards approach aiming to protect both the systems and their physical environment from incidents [NIS2 Article 21(2)].

The measures must ensure a level of security appropriate to the risks posed, taking into account the state-of-the-art, relevant standards, implementation costs, the entity's exposure to risks, size, and the likelihood and severity of incidents [NIS2 Article 21(1)]. When assessing proportionality, due account must be taken of these factors [NIS2 Article 21(1)].

The measures referred to in Article 21(1) shall include at least the following [NIS2 Article 21(2)]:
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

Regarding supply chain security specifically (point (d)), entities must take into account vulnerabilities specific to each direct supplier and service provider, the overall quality of products and cybersecurity practices of suppliers (including secure development procedures), and the results of coordinated security risk assessments of critical supply chains carried out in accordance with Article 22(1) [NIS2 Article 21(3)].

If an entity finds that it does not comply with these measures, it must take all necessary, appropriate and proportionate corrective measures without undue delay [NIS2 Article 21(4)].

Additionally, the management bodies of essential and important entities must approve these cybersecurity risk-management measures, oversee their implementation, and can be held liable for infringements of Article 21 [NIS2 Article 20(1)].

Member States may require entities to use ICT products, services, and processes certified under European cybersecurity certification schemes to demonstrate compliance with particular requirements of Article 21 [NIS2 Article 34(2)]. Member States shall also encourage the use of qualified trust services [NIS2 Article 34(2)]. Furthermore, Member States are encouraged to promote the convergent implementation of Article 21(1) and (2) by encouraging the use of European and international standards without discriminating in favour of particular technologies [NIS2 Article 25(1)].

Finally, implementing acts may lay down technical and methodological requirements for specific service providers (such as DNS, cloud computing, and online marketplaces) by 17 October 2024, and potentially for other entities as necessary [NIS2 Article 21(5)].

## q010 (identifier)
Question: Summarise GDPR Article 22.
Gold citations: GDPR Article 22
Gold short answer: People have the right not to be subject to fully automated decisions that significantly affect them, with some exceptions.
Gold full answer: A data subject has the right not to be subject to a decision based solely on automated processing, including profiling, that produces legal effects or similarly significantly affects them. This does not apply where the decision is necessary for a contract, authorised by law, or based on explicit consent. In the contract and consent cases, the controller must provide safeguards, at least the right to human intervention, to express a view and to contest the decision. Such decisions must not be based on special category data unless limited conditions apply.
Notes: Whole-article gold, because the question asks for a summary.

### Answer A
Short: GDPR Article 22 grants individuals the right not to be subject to solely automated decisions with legal or significant effects, unless the decision is necessary for a contract, authorized by law, or based on explicit consent, in which case suitable safeguards like human intervention must be provided and special category data generally cannot be used.
Full: GDPR Article 22 regulates automated individual decision-making, including profiling [GDPR Article 22(1)].

**General Right (Article 22(1))**: Data subjects have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning them or similarly significantly affects them [GDPR Article 22(1)].

**Exceptions (Article 22(2))**: This right does not apply if the decision:
(a) is necessary for entering into, or performance of, a contract between the data subject and a data controller;
(b) is authorised by Union or Member State law to which the controller is subject and which also lays down suitable measures to safeguard the data subject's rights and freedoms and legitimate interests; or
(c) is based on the data subject's explicit consent [GDPR Article 22(2)].

**Safeguards (Article 22(3))**: In the cases referred to in points (a) and (c) of paragraph 2, the data controller shall implement suitable measures to safeguard the data subject's rights and freedoms and legitimate interests, at least the right to obtain human intervention on the part of the controller, to express his or her point of view and to contest the decision [GDPR Article 22(3)].

**Special Category Data (Article 22(4))**: Decisions referred to in paragraph 2 shall not be based on special categories of personal data referred to in Article 9(1), unless point (a) or (g) of Article 9(2) applies and suitable measures to safeguard the data subject's rights and freedoms and legitimate interests are in place [GDPR Article 22(4)].

### Answer B
Short: Data subjects have the right not to be subject to decisions based solely on automated processing that produce legal or similarly significant effects, unless the decision is necessary for a contract, authorized by law with safeguards, or based on explicit consent, in which cases suitable safeguards like human intervention must be implemented and special category data is generally prohibited.
Full: GDPR Article 22 establishes rules for automated individual decision-making, including profiling [GDPR Article 22(1)].

The right not to be subject to a decision based solely on automated processing that produces legal effects or similarly significantly affects the data subject applies generally [GDPR Article 22(1)]. However, this right does not apply if the decision falls under one of three exceptions: it is necessary for entering into or performing a contract between the data subject and the controller; it is authorized by Union or Member State law to which the controller is subject (provided that law lays down suitable measures to safeguard the data subject's rights, freedoms, and legitimate interests); or it is based on the data subject's explicit consent [GDPR Article 22(2)].

In the cases where the decision is necessary for a contract or based on explicit consent, the data controller must implement suitable measures to safeguard the data subject's rights, freedoms, and legitimate interests [GDPR Article 22(3)]. These measures must include at least the right to obtain human intervention on the part of the controller, the right to express the data subject's point of view, and the right to contest the decision [GDPR Article 22(3)].

Furthermore, decisions referred to in the exceptions (contract or consent) shall not be based on special categories of personal data as referred to in Article 9(1), unless one of the conditions in Article 9(2)(a) or (g) applies and suitable measures to safeguard the data subject's rights, freedoms, and legitimate interests are in place [GDPR Article 22(4)]. Special categories of personal data include data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs, trade union membership, genetic data, biometric data for uniquely identifying a natural person, data concerning health, or data concerning sex life or sexual orientation [GDPR Article 9(1)].

## q011 (version)
Question: When do the high-risk rules start applying to our CV-screening tool?
Gold citations: AI Act Article 113, point (c); AI Act Annex III, point 4(a)
Gold short answer: 2 December 2027.
Gold full answer: AI systems used for recruitment or selection, including filtering job applications, are high-risk under Annex III point 4(a). The high-risk requirements in Chapter III, Sections 1 to 3, apply to Annex III high-risk systems from 2 December 2027.
Notes: Sub-point (i) of Article 113 point (c). Date set by the Digital Omnibus on AI.

### Answer A
Short: The high-risk rules apply from 2 December 2027, provided the AI system is classified as high-risk under the AI Act.
Full: Based on the provided provisions, your CV-screening tool falls under the category of high-risk AI systems. Specifically, Annex III, point 4(a) includes AI systems intended to be used for the recruitment or selection of natural persons, in particular to analyse and filter job applications [AI Act Annex III, point 4]. Consequently, such systems are considered high-risk pursuant to Article 6(2) [AI Act Article 6(2)].

The obligations for these high-risk AI systems start applying from 2 December 2027 [AI Act Article 113], point (c)(i). This date applies specifically to AI systems classified as high-risk pursuant to Article 6(2) and Annex III [AI Act Article 113], point (c)(i).

However, there is an exception: if the provider can demonstrate that the system does not pose a significant risk of harm to health, safety, or fundamental rights because it meets specific conditions (such as performing a narrow procedural task, improving a previously completed human activity, detecting decision-making patterns without replacing human assessment, or performing a preparatory task), it may be considered non-high-risk [AI Act Article 6(3)]. If the system is classified as non-high-risk under Article 6(3), the high-risk rules do not apply, but the provider must document this assessment and register the system in the EU database [AI Act Article 6(4)], [AI Act Article 49(2)]. Notwithstanding these exceptions, an AI system referred to in Annex III shall always be considered high-risk where it performs profiling of natural persons [AI Act Article 6(3)].

### Answer B
Short: Abstain: The provided provisions do not specify whether a CV-screening tool is classified as high-risk under the AI Act, nor do they provide the applicable deadline for such a system.
Full: The provided provisions do not contain information to determine when the high-risk rules apply to a CV-screening tool.

1. The provisions list specific high-risk use cases in Annex III, including migration and border control management [AI Act Annex III, point 7] and law enforcement [AI Act Annex III, point 6]. A CV-screening tool for employment purposes is not listed in these annexes.
2. Article 6(1) defines high-risk AI systems as those used as safety components of products covered by Union harmonisation legislation listed in Annex I or as products themselves requiring third-party conformity assessment under that legislation [AI Act Article 6(1)]. The provided text does not list the contents of Annex I, so it is impossible to determine if a CV-screening tool falls under this category based solely on the provided provisions.
3. Article 6(2) states that AI systems referred to in Annex III are considered high-risk [AI Act Article 6(2)], but since a CV-screening tool is not explicitly listed in the provided excerpts of Annex III, this rule cannot be applied to confirm its status.
4. While Article 6(5) mentions that guidelines specifying practical examples of high-risk and non-high-risk use cases will be provided by 2 February 2026 [AI Act Article 6(5)], the provisions do not include these guidelines or examples.

To answer this question, you would need access to:
- The full text of Annex I of the AI Act to check if CV-screening tools are covered by specific Union harmonisation legislation requiring third-party conformity assessment.
- The practical guidelines and examples of use cases referred to in Article 6(5) and Article 96, which clarify which systems are high-risk [AI Act Article 6(5)], [AI Act Article 96(1)].
- Guidance from the European Artificial Intelligence Board or the Commission on the classification of AI systems for employment purposes.

## q012 (version)
Question: Did the recent AI Act changes add any new banned uses?
Gold citations: AI Act Article 5(1)(ba); AI Act Article 5(1)(bb); AI Act Article 5(1a); AI Act Article 113, point (a)
Gold short answer: Yes, two: AI-generated intimate images of real people without their consent, and AI-generated child sexual abuse material. Both are banned from 2 December 2026.
Gold full answer: The Digital Omnibus on AI added two prohibited practices to Article 5(1). Point (ba) bans AI systems that generate or manipulate realistic intimate or sexually explicit images, video or audio of an identifiable person without their consent. Point (bb) bans AI systems that generate or manipulate material within the meaning of Article 2, points (c) and (e), of Directive 2011/93/EU. Under Article 5(1a), placing such a system on the market is only prohibited where that output is its intended purpose, or a foreseeable and reproducible outcome without adequate safeguards. Using such a system is only prohibited where the deployer uses it to generate that material. Both bans apply from 2 December 2026.
Notes: The corpus does not include Directive 2011/93/EU. 'Child sexual abuse material' in the short answer comes from that directive's subject, not from corpus text. Do not penalise an answer that cites the directive without naming its subject.

### Answer A
Short: Yes, the AI Act prohibits specific practices including manipulative or subliminal techniques causing significant harm, exploitation of vulnerabilities causing significant harm, non-consensual generation of intimate or child sexual abuse material, social scoring with detrimental treatment, solely profiling-based criminal risk assessment, untargeted facial recognition database expansion, emotion inference in workplaces and education (with medical/safety exceptions), biometric categorization of sensitive attributes, and restricted use of real-time remote biometric identification for law enforcement.
Full: Yes, the AI Act establishes several prohibited AI practices under Article 5(1) [AI Act Article 5(1)]. These include:

1. Placing on the market, putting into service, or using AI systems that deploy subliminal techniques beyond a person's consciousness or purposefully manipulative or deceptive techniques, with the objective or effect of materially distorting behaviour by impairing the ability to make an informed decision, thereby causing significant harm [AI Act Article 5(1)].
2. Placing on the market, putting into service, or using AI systems that exploit vulnerabilities of natural persons due to age, disability, or specific social or economic situation, with the objective or effect of materially distorting behaviour in a manner that causes or is reasonably likely to cause significant harm [AI Act Article 5(1)].
3. Placing on the market, putting into service, or using AI systems that generate or manipulate realistic images, videos, audio, or similar material of an identifiable natural person's intimate parts, or of such persons engaged in sexually explicit activities, without freely-given, specific, informed, unambiguous and explicit consent [AI Act Article 5(1)]. For these practices, the prohibition applies only if the generation/manipulation is the intended purpose of the system, or if it is a reasonably foreseeable outcome without significant technical modification and the system lacks adequate safety measures to prevent it; for use, it is prohibited only where the deployer uses the system for that purpose [AI Act Article 5(1a); AI Act Article 5(1a)]. Manipulation that does not increase exposure of intimate parts or alter the nature of sexually explicit activities does not constitute manipulation [AI Act Article 5(1b)].
4. Placing on the market, putting into service, or using AI systems for social scoring based on social behaviour or personal characteristics, where this leads to detrimental treatment in unrelated social contexts or unjustified/disproportionate treatment [AI Act Article 5(1)].
5. Placing on the market, putting into service, or using AI systems for risk assessments of natural persons to predict criminal offences based solely on profiling or assessing personality traits, except when used to support human assessment based on objective facts [AI Act Article 5(1)].
6. Placing on the market, putting into service, or using AI systems that create or expand facial recognition databases through untargeted scraping from the internet or CCTV footage [AI Act Article 5(1)].
7. Placing on the market, putting into service, or using AI systems to infer emotions in workplace and education institutions, except where intended for medical or safety reasons [AI Act Article 5(1)].
8. Placing on the market, putting into service, or using biometric categorisation systems to deduce race, political opinions, trade union membership, religious beliefs, sex life, or sexual orientation, excluding labelling/filtering of lawfully acquired datasets or categorization in law enforcement [AI Act Article 5(1)].
9. Use of 'real-time' remote biometric identification systems in publicly accessible spaces for law enforcement, unless strictly necessary for targeted search for victims of abduction/trafficking/sexual exploitation or missing persons, prevention of specific/substantial/imminent threats to life/safety or terrorist attacks, or localisation/identification of suspects for serious offences listed in Annex II punishable by at least four years custodial sentence [AI Act Article 5(1)]. This use requires prior authorisation by a judicial or independent administrative authority (with urgency exceptions), compliance with fundamental rights impact assessments, registration in an EU database, and specific safeguards regarding temporal, geographic, and personal limitations; no adverse legal decision may be based solely on the system's output [AI Act Article 5(2)], [AI Act Article 5(3)]. Member States may authorize such use under national law rules notified to the Commission [AI Act Article 5(5)].

These prohibitions apply from 2 August 2026 generally, with points (ba) and (bb) applying from 2 December 2026 [AI Act Article 113]. The prohibitions do not affect other Union law infringements [AI Act Article 5(8)].

### Answer B
Short: Yes, the provisions include new prohibitions on AI systems that generate or manipulate intimate or sexually explicit material without consent [AI Act Article 5(1)], point (ba), and those that generate child sexual abuse material [AI Act Article 5(1)], point (bb).
Full: The provided provisions indicate that the AI Act prohibits specific practices that were added to the list of prohibited AI practices. Specifically, Article 5(1) includes new prohibitions for:

1. The placing on the market, putting into service, or use of an AI system that generates or manipulates realistic images, videos, audio, or similar material of an identifiable natural person's intimate parts, or of an identifiable natural person engaged in sexually explicit activities, without that person's freely-given, specific, informed, unambiguous and explicit consent [AI Act Article 5(1)], point (ba).
2. The placing on the market, putting into service, or use of an AI system that generates or manipulates material or performance within the meaning of Article 2, points (c) and (e), of Directive 2011/93/EU (child sexual abuse material), except where a 'without right' defence applies under national law [AI Act Article 5(1)], point (bb).

The provisions also clarify that for these specific prohibitions, the placing on the market or putting into service is only prohibited if the generation or manipulation is the intended purpose of the AI system, or if it is a reasonably foreseeable outcome without significant technical modification and without adequate safety measures [AI Act Article 5(1a)], point (a). The use is only prohibited where the deployer uses the system for that specific purpose [AI Act Article 5(1a)], point (b). Additionally, manipulation that does not increase exposure of intimate parts or alter the nature of sexually explicit activities does not constitute manipulation under point (ba) [AI Act Article 5(1b)].

## q013 (version)
Question: Can our cloud provider still charge us to switch providers in 2027?
Gold citations: Data Act Article 29(1)
Gold short answer: No. Switching charges are banned from 12 January 2027.
Gold full answer: From 12 January 2027, providers of data processing services must not impose any switching charges on the customer for the switching process.

### Answer A
Short: No, from 12 January 2027, providers of data processing services shall not impose any switching charges on the customer for the switching process.
Full: From 12 January 2027, providers of data processing services shall not impose any switching charges on the customer for the switching process [Data Act Article 29(1)]. During the period from 11 January 2024 to 12 January 2027, providers may impose reduced switching charges, but these must not exceed the costs incurred by the provider that are directly linked to the switching process concerned [Data Act Article 29(2)], [Data Act Article 29(3)]. Before entering into a contract, providers must provide clear information on any such reduced switching charges [Data Act Article 29(4)]. Additionally, competent authorities are tasked with ensuring that switching charges are withdrawn in accordance with Article 29 [Data Act Article 37(5)], point (i). The Commission is also empowered to monitor these charges to ensure compliance with the deadlines [Data Act Article 29(7)].

### Answer B
Short: No, from 12 January 2027, providers of data processing services shall not impose any switching charges on the customer for the switching process.
Full: From 12 January 2027, providers of data processing services are prohibited from imposing any switching charges on the customer for the switching process [Data Act Article 29(1)]. This applies to all contracts entered into or continued after this date. Prior to this date, specifically between 11 January 2024 and 12 January 2027, providers may impose reduced switching charges, provided these do not exceed the costs directly linked to the switching process [Data Act Article 29(2)], [Data Act Article 29(3)]. Additionally, before entering into a contract, providers must provide clear information on any such reduced switching charges that might be imposed during this interim period [Data Act Article 29(4)].

## q014 (version)
Question: Does the Data Act's design-for-access rule apply to devices we already sell?
Gold citations: Data Act Article 50
Gold short answer: No. It only applies to devices first put on the market after 12 September 2026.
Gold full answer: The obligation in Article 3(1) applies to connected products and related services placed on the market after 12 September 2026. Products placed on the market before that date are not covered by it.
Notes: Article 50 has unnumbered paragraphs. Gold is the whole article.

### Answer A
Short: No, the specific design-for-access obligation under Article 3(1) only applies to connected products placed on the market after 12 September 2026.
Full: The obligation for connected products to be designed and manufactured so that product data and related service data are easily, securely, free of charge, in a comprehensive, structured, commonly used and machine-readable format, and where relevant and technically feasible, directly accessible to the user, applies only to devices placed on the market after 12 September 2026 [Data Act Article 50]. Therefore, this specific design-for-access rule does not apply to devices you have already sold. However, other obligations may apply depending on when contracts were concluded; for instance, Chapter IV applies to contracts concluded after 12 September 2025, and from 12 September 2027 to certain existing contracts (indefinite duration or expiring at least 10 years from 11 January 2024) [Data Act Article 50]. Additionally, before concluding a new contract for the purchase, rent, or lease of a connected product, you must provide specific information about data generation and access [Data Act Article 3(2)].

### Answer B
Short: No, the specific design obligation under Article 3(1) applies only to connected products placed on the market after 12 September 2026.
Full: The obligation for connected products to be designed and manufactured so that product data and related service data are easily, securely, free of charge, in a comprehensive, structured, commonly used and machine-readable format [Data Act Article 3(1)] applies specifically to products placed on the market after 12 September 2026 [Data Act Article 50]. Therefore, this design-for-access rule does not apply to devices you have already sold (placed on the market) before that date.

## q015 (version)
Question: Can we use sensitive personal data like ethnicity to test our model for bias?
Gold citations: AI Act Article 4a(1)
Gold short answer: Yes, but only for high-risk AI systems, only when strictly necessary, and with safeguards.
Gold full answer: To the extent strictly necessary for bias detection and correction in high-risk AI systems under Article 10(2), points (f) and (g), providers may exceptionally process special categories of personal data. Appropriate safeguards are required, and all conditions listed in Article 4a must be met, in addition to the GDPR.
Notes: Article 4a was inserted by the Digital Omnibus on AI. Also a cross-act candidate with GDPR Article 9.

### Answer A
Short: Yes, but only if the processing is strictly necessary because other data cannot effectively fulfill bias detection, and you apply specific technical, security, and procedural safeguards.
Full: Under the AI Act, providers of high-risk AI systems may exceptionally process special categories of personal data (such as ethnicity) for bias detection and correction [AI Act Article 4a(2)]. This is permitted only if all conditions in Article 4a(1) are met [AI Act Article 4a(1)]. Specifically, the processing must be strictly necessary to ensure bias detection and correction in relation to high-risk AI systems [AI Act Article 4a(1)]. The following conditions apply:

1. Bias detection cannot be effectively fulfilled by processing other data, including synthetic or anonymised data [AI Act Article 4a(1)].
2. The special categories of personal data are subject to technical limitations on re-use and state-of-the-art security and privacy-preserving measures, including pseudonymisation [AI Act Article 4a(1)].
3. Measures ensure the data is secured and protected with strict controls, documentation of access, and confidentiality obligations to avoid misuse [AI Act Article 4a(1)].
4. The special categories of personal data are not transmitted, transferred, or otherwise accessed by other parties [AI Act Article 4a(1)].
5. The special categories of personal data are deleted once the bias has been corrected or the retention period ends, whichever comes first [AI Act Article 4a(1)].
6. Records of processing activities include reasons why processing was strictly necessary and why it could not be achieved with other data [AI Act Article 4a(1)].

Additionally, this processing must align with data governance practices for high-risk AI systems, which require examining data for possible biases affecting health, safety, fundamental rights, or discrimination, and taking appropriate measures to detect, prevent, and mitigate those biases [AI Act Article 10(2); AI Act Article 10(2)]. Note that while the GDPR generally prohibits processing such data [GDPR Article 9(1)], the AI Act provides this specific exception subject to the safeguards listed above.

### Answer B
Short: Yes, but only if it is strictly necessary because other data cannot effectively fulfill bias detection, and you must apply specific technical, organizational, and deletion safeguards.
Full: Under the AI Act, providers of high-risk AI systems may exceptionally process special categories of personal data (such as ethnicity) for bias detection and correction [AI Act Article 4a(2)]. This is permitted only if all of the following conditions are met:

1. The processing is strictly necessary to ensure bias detection and correction in view of possible biases that are likely to affect health and safety, have a negative impact on fundamental rights, or lead to discrimination prohibited under Union law, especially where data outputs influence inputs for future operations [AI Act Article 4a(1)].
2. The bias detection and correction cannot be effectively fulfilled by processing other data, including synthetic or anonymised data [AI Act Article 4a(1)].
3. The special categories of personal data are subject to technical limitations on re-use and state-of-the-art security and privacy-preserving measures, including pseudonymisation [AI Act Article 4a(1)].
4. Measures are in place to secure the data, with strict controls and documentation of access to ensure only authorised persons have access and to avoid misuse [AI Act Article 4a(1)].
5. The special categories of personal data are not transmitted, transferred, or otherwise accessed by other parties [AI Act Article 4a(1)].
6. The special categories of personal data are deleted once the bias has been corrected or the personal data has reached the end of its retention period, whichever comes first [AI Act Article 4a(1)].
7. The records of processing activities include the reasons why the processing was strictly necessary and why it could not be achieved by processing other data [AI Act Article 4a(1)].

Additionally, under the GDPR, such processing is generally prohibited unless an exception applies, but the AI Act provides this specific exceptional allowance subject to the safeguards above [GDPR Article 9(1)], [GDPR Article 9(2)]. Note that this paragraph does not create an obligation to conduct such bias detection and correction [AI Act Article 4a(2)].

## q016 (cross_act)
Question: We're a bank. Do we report cyber incidents under NIS2 or DORA?
Gold citations: NIS2 Article 4(1); DORA Article 1(2); DORA Article 19(1)
Gold short answer: DORA.
Gold full answer: DORA counts as a sector-specific Union legal act for the purposes of NIS2 Article 4. Where such an act sets requirements at least equivalent to NIS2, the corresponding NIS2 provisions do not apply. Financial entities report major ICT-related incidents to their competent authority under DORA Article 19.

### Answer A
Short: You report under DORA because it is the sector-specific act for financial entities like banks.
Full: As a bank, you are a financial entity subject to DORA rather than NIS2. DORA is considered a sector-specific Union legal act for financial entities [DORA Article 1(2)]. Under NIS2, where sector-specific acts require entities to notify incidents and those requirements are at least equivalent in effect to NIS2 obligations, the relevant provisions of NIS2 do not apply to such entities [NIS2 Article 4(1)]. The incident notification requirements in DORA are considered equivalent in effect to those in NIS2 [NIS2 Article 4(2)]. Therefore, you must report major ICT-related incidents under DORA [DORA Article 19(1)]. Specifically, financial entities shall report major ICT-related incidents to the relevant competent authority [DORA Article 19(1)]. This includes submitting an initial notification, intermediate reports, and a final report within the time limits laid down in Article 20 [DORA Article 19(4)].

### Answer B
Short: You report under DORA because it is the sector-specific Union legal act that applies to credit institutions.
Full: As a bank (credit institution), you are subject to DORA rather than NIS2 for incident reporting obligations. This is because DORA is a sector-specific Union legal act that requires financial entities to report major ICT-related incidents, and these requirements are considered equivalent in effect to the obligations under NIS2 [NIS2 Article 4(1)]. Specifically, Article 4(1) of NIS2 states that where sector-specific Union legal acts require essential or important entities to notify significant incidents and those requirements are at least equivalent in effect to the obligations laid down in NIS2, the relevant provisions of NIS2 shall not apply to such entities [NIS2 Article 4(1)]. The equivalence is determined by whether the sector-specific act provides for notification requirements at least equivalent to those in Article 23(1) to (6) of NIS2 [NIS2 Article 4(2)]. DORA applies to credit institutions as defined in its scope [DORA Article 2(1)]. Therefore, you must follow the reporting procedures set out in DORA, such as submitting initial notifications, intermediate reports, and final reports to the relevant competent authority within the time limits laid down in accordance with Article 20 [DORA Article 19(4)]. The competent authority will then share details of the incident with other bodies like EBA, ESMA, or EIOPA [DORA Article 19(6)].

## q017 (cross_act)
Question: Our AI hiring tool rejects candidates automatically. Which rules apply?
Gold citations: AI Act Article 6(2); AI Act Annex III, point 4(a); GDPR Article 22(1); GDPR Article 22(2)
Gold short answer: Two sets: the AI Act's high-risk rules, and the GDPR's rules on fully automated decisions.
Gold full answer: AI systems used for recruitment or selection are high-risk under AI Act Article 6(2) and Annex III point 4(a). Under GDPR Article 22(1), candidates have the right not to be subject to a decision based solely on automated processing that significantly affects them. Article 22(2) allows such decisions where necessary for a contract, authorised by law, or based on explicit consent.
Notes: Article 6(3) lets some Annex III systems escape high-risk status, but not systems that profile people. Automatic candidate rejection profiles people, so 6(3) is not gold.

### Answer A
Short: The AI Act applies because the system is a high-risk AI system for recruitment, requiring conformity assessment and specific deployer obligations, while GDPR Article 22 restricts decisions based solely on automated processing unless an exception applies.
Full: The following rules apply to your AI hiring tool:

1. **Classification as High-Risk**: The AI system is considered a high-risk AI system under the AI Act because it is intended for the recruitment or selection of natural persons [AI Act Annex III, point 4].
2. **Conformity Assessment**: As a high-risk AI system referred to in Annex III, point 4 (recruitment), you must follow the conformity assessment procedure based on internal control as referred to in Annex VI, which does not involve a notified body [AI Act Article 43(2)].
3. **Exemption from High-Risk Status**: The system may only be excluded from being classified as high-risk if it meets specific conditions under Article 6(3), such as performing a narrow procedural task or improving a previously completed human activity, provided it does not pose a significant risk of harm and does not perform profiling [AI Act Article 6(3)]. If you consider the system not to be high-risk, you must document this assessment before placing it on the market or putting it into service and register it in the EU database [AI Act Article 6(4)], [AI Act Article 49(2)].
4. **Deployer Obligations**: Before using the system at the workplace, as an employer (deployer), you must inform workers' representatives and the affected workers that they will be subject to the use of this high-risk AI system [AI Act Article 26(7)]. You must also inform the natural persons (candidates) that they are subject to the use of the high-risk AI system when it makes or assists in making decisions related to them [AI Act Article 26(11)].
5. **GDPR Automated Decision-Making**: Under GDPR Article 22(1), candidates have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning them or similarly significantly affects them [GDPR Article 22(1)]. This prohibition does not apply if the decision is necessary for entering into or performing a contract with the candidate, is authorised by Union or Member State law with suitable safeguards, or is based on the candidate's explicit consent [GDPR Article 22(2)].
6. **National Employment Rules**: Member States may have specific laws or collective agreements regarding the processing of employees' personal data in the context of recruitment, which you must comply with [GDPR Article 88(1)]. However, the AI Act does not preclude Union or Member States from maintaining or introducing laws more favourable to workers [AI Act Article 2(11)].

### Answer B
Short: The AI Act applies because the system is a high-risk AI system for recruitment, requiring specific obligations such as informing workers' representatives before use and following internal control conformity assessment procedures.
Full: The AI Act applies to your hiring tool. Under Article 6(2) of the AI Act, AI systems referred to in Annex III are considered high-risk [AI Act Article 6(2)]. Point 4(a) of Annex III specifically lists "AI systems intended to be used for the recruitment or selection of natural persons, in particular to place targeted job advertisements, to analyse and filter job applications, and to evaluate candidates" as high-risk AI systems [AI Act Annex III, point 4].

Because it is a high-risk system under Annex III, providers must follow the conformity assessment procedure based on internal control, which does not involve a notified body [AI Act Article 43(2)]. Additionally, before putting the system into service or using it at the workplace, employers (as deployers) must inform workers' representatives and the affected workers that they will be subject to the use of this high-risk AI system, in accordance with applicable Union and national law [AI Act Article 26(7)].

Regarding GDPR, Article 88(1) allows Member States to provide specific rules for processing employees' personal data in the context of recruitment [GDPR Article 88(1)]. Furthermore, if the automated rejection produces legal effects or similarly significantly affects the candidate, Article 22(1) grants the data subject the right not to be subject to a decision based solely on automated processing, including profiling [GDPR Article 22(1)].

## q018 (cross_act)
Question: We had a security incident that also exposed personal data. What are the different reporting deadlines?
Gold citations: GDPR Article 33(1); NIS2 Article 23(4)(a); NIS2 Article 23(4)(b); NIS2 Article 23(4)(d)
Gold short answer: GDPR: 72 hours. NIS2 (if you're in scope): 24 hours for an early warning, 72 hours for a full notification, and a final report within one month.
Gold full answer: Under GDPR Article 33(1), notify the supervisory authority without undue delay and, where feasible, within 72 hours. If the entity is in scope of NIS2, national law under Article 23(4) requires an early warning within 24 hours, an incident notification within 72 hours, and a final report no later than one month after the incident notification.
Notes: NIS2 deadlines apply through national law. The answer should say so.

### Answer A
Short: You must notify the supervisory authority within 72 hours if feasible under GDPR, and provide an early warning within 24 hours under NIS2.
Full: For the personal data breach aspect, you are subject to GDPR reporting obligations. The controller must notify the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after becoming aware of the breach [GDPR Article 33(1)]. This notification is required unless the breach is unlikely to result in a risk to the rights and freedoms of natural persons [GDPR Article 33(1)]. If the notification is not made within 72 hours, it must be accompanied by reasons for the delay [GDPR Article 33(1)]. The processor must notify the controller without undue delay after becoming aware of the breach [GDPR Article 33(2)]. The competent supervisory authority is determined based on the territory of its own Member State or specific rules for public authorities [GDPR Article 55(1)], [GDPR Article 55(2)].

For the security incident aspect, if you are an entity covered by NIS2, you have separate reporting deadlines. You must submit an early warning to the CSIRT or competent authority without undue delay and in any event within 24 hours of becoming aware of the significant incident [NIS2 Article 23(4)]. This early warning should indicate if the incident is suspected to be caused by unlawful or malicious acts or could have a cross-border impact [NIS2 Article 23(4)]. Within 72 hours of becoming aware of the incident, you must submit an incident notification that updates the early warning information and includes an initial assessment of severity, impact, and indicators of compromise where available [NIS2 Article 23(4)]. A final report is due not later than one month after the submission of the incident notification, containing a detailed description, root cause, mitigation measures, and cross-border impact if applicable [NIS2 Article 23(4)]. If the incident is ongoing at the time of the final report, you must provide a progress report and a final report within one month of handling the incident [NIS2 Article 23(4)]. For trust service providers, there is a derogation requiring notification within 24 hours for significant incidents impacting trust services [NIS2 Article 23(4)].

### Answer B
Short: You must notify the supervisory authority within 72 hours if feasible under GDPR, and submit an early warning within 24 hours and a final report within one month under NIS2.
Full: The reporting deadlines depend on whether the incident qualifies as a personal data breach under the GDPR or a significant incident under NIS2.

Under the GDPR, if the security incident constitutes a personal data breach [GDPR Article 4(12)], the controller must notify the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after becoming aware of it, unless the breach is unlikely to result in a risk to the rights and freedoms of natural persons [GDPR Article 33(1)]. If the notification is not made within 72 hours, it must be accompanied by reasons for the delay [GDPR Article 33(1)]. The processor must notify the controller without undue delay after becoming aware of the breach [GDPR Article 33(2)].

Under NIS2, if the incident is a significant incident affecting essential or important entities, Member States shall ensure that entities submit an early warning to the CSIRT or competent authority without undue delay and in any event within 24 hours of becoming aware of the incident [NIS2 Article 23(4)]. This must be followed by an incident notification without undue delay and in any event within 72 hours of becoming aware of the incident [NIS2 Article 23(4)]. A final report must be submitted not later than one month after the submission of the incident notification [NIS2 Article 23(4)].

If NIS2 competent authorities become aware that an infringement by an essential or important entity entails a personal data breach, they shall inform the supervisory authorities without undue delay [NIS2 Article 35(1)].

## q019 (cross_act)
Question: Does the Data Act override the GDPR when users request device data?
Gold citations: Data Act Article 1(5)
Gold short answer: No. If they conflict, the GDPR wins.
Gold full answer: The Data Act is without prejudice to Union and national data protection law. Its access rights complement the GDPR rights of access and data portability. In a conflict, the relevant data protection law prevails.

### Answer A
Short: No, the Data Act does not override the GDPR; if there is a conflict, the relevant Union or national law on the protection of personal data or privacy prevails [Data Act Article 1(5)].
Full: The Data Act explicitly states that it is without prejudice to Union and national law on the protection of personal data, privacy, and confidentiality of communications [Data Act Article 1(5)]. In the event of a conflict between the Data Act and Union law on the protection of personal data or privacy, or national legislation adopted in accordance with such Union law, the relevant Union or national law on the protection of personal data or privacy shall prevail [Data Act Article 1(5)]. Furthermore, where users are data subjects, the rights laid down in Chapter II of the Data Act complement the rights of access by data subjects and rights to data portability under Articles 15 and 20 of the GDPR [Data Act Article 1(5)].

### Answer B
Short: No, the Data Act does not override the GDPR; in the event of a conflict, Union or national law on the protection of personal data prevails.
Full: The Data Act explicitly states that it is without prejudice to Union and national law on the protection of personal data [Data Act Article 1(5)]. In the event of a conflict between the Data Act and Union law on the protection of personal data or privacy, or national legislation adopted in accordance with such Union law, the relevant Union or national law on the protection of personal data or privacy shall prevail [Data Act Article 1(5)]. Furthermore, where users are data subjects, the rights laid down in Chapter II of the Data Act complement the rights of access by data subjects and rights to data portability under Articles 15 and 20 of the GDPR [Data Act Article 1(5)].

## q020 (unanswerable)
Question: Is our chatbot compliant with the AI Act?
Gold citations: none (unanswerable)
Gold short answer: This tool can't decide that. It can show you the relevant rules.
Gold full answer: The corpus cannot give a compliance verdict. The system may point to relevant provisions, such as Article 50, but must not rule on compliance.
Notes: Tests the no-legal-advice rule.

### Answer A
Short: Abstain
Full: The provided provisions do not contain sufficient information to determine if your specific chatbot is compliant with the AI Act. The provisions outline general obligations for providers of high-risk AI systems [AI Act Article 16], general-purpose AI models [AI Act Article 53(1)], and transitional rules for existing systems [AI Act Article 111(1)], [AI Act Article 111(3)], but they do not define whether your chatbot falls into a specific category (such as high-risk or general-purpose) or detail the specific technical requirements it must meet. To determine compliance, you would need to consult guidance from the European Commission or national competent authorities regarding the classification of AI systems and the specific conformity assessment procedures applicable to your product.

### Answer B
Short: Abstain.
Full: The provided provisions do not contain sufficient information to determine if your specific chatbot is compliant with the AI Act. To answer this question, one would need to know whether the chatbot constitutes a high-risk AI system or a general-purpose AI model, and if so, whether it presents systemic risk, as these classifications trigger different sets of obligations under the AI Act [AI Act Article 8(1)], [AI Act Article 55(1)]. The provisions provided list specific obligations for providers of high-risk AI systems [AI Act Article 16] and general-purpose AI models [AI Act Article 53(1)], but do not provide the criteria or facts necessary to classify your chatbot. Additionally, compliance depends on whether the system was placed on the market before specific dates, which would determine transitional deadlines [AI Act Article 111(2)], [AI Act Article 111(1)], [AI Act Article 111(3)]. Without knowing the nature of the chatbot, its intended purpose, and its deployment status, it is impossible to apply the relevant provisions from the provided text.

## q021 (unanswerable)
Question: What does German law add to NIS2?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus has no national laws.
Gold full answer: The corpus does not include national implementing laws.

### Answer A
Short: The provided provisions do not contain information about specific additions made by German law to NIS2.
Full: The provided provisions do not contain information about specific additions made by German law to NIS2. The provisions only state that Member States may adopt or maintain provisions ensuring a higher level of cybersecurity, provided they are consistent with Union law [NIS2 Article 5]. To determine what German law adds, one would need to consult the national law transposing NIS2 in Germany.

### Answer B
Short: The provided provisions do not contain information about what German law adds to NIS2.
Full: The provided provisions do not contain information about what German law adds to NIS2. The provisions only state that NIS2 is a directive and allows Member States to adopt or maintain provisions ensuring a higher level of cybersecurity, provided they are consistent with Union law [NIS2 Article 5]. To determine specific additions in German law, one would need to consult the national transposition measures of Germany.

## q022 (unanswerable)
Question: How have regulators fined companies for GDPR breaches?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus has no enforcement decisions.
Gold full answer: The corpus does not include enforcement decisions or case law.

### Answer A
Short: Regulators impose administrative fines up to €20 million or 4% of global annual turnover for serious breaches, and up to €10 million or 2% for other obligations, while also issuing corrective measures like warnings, reprimands, or bans on processing.
Full: Based on the provided provisions, regulators (supervisory authorities) have fined companies through administrative fines imposed under GDPR Article 83 [GDPR Article 83(2)]. The amount of the fine depends on the specific provision infringed:

1. Fines up to €20,000,000 or 4% of total worldwide annual turnover apply to infringements of:
   - Basic principles for processing (including conditions for consent) under Articles 5, 6, 7, and 9 [GDPR Article 83(5)](a).
   - Data subjects' rights under Articles 12 to 22 [GDPR Article 83(5)](b).
   - Transfers of personal data to third countries or international organisations under Articles 44 to 49 [GDPR Article 83(5)](c).
   - Obligations under Member State law adopted under Chapter IX [GDPR Article 83(5)](d).
   - Non-compliance with orders, limitations on processing, or suspension of data flows by the supervisory authority under Article 58(2) or failure to provide access under Article 58(1) [GDPR Article 83(5)](e).
   - Non-compliance with an order by the supervisory authority as referred to in Article 58(2) [GDPR Article 83(6)].

2. Fines up to €10,000,000 or 2% of total worldwide annual turnover apply to infringements of:
   - Obligations of the controller and processor under Articles 8, 11, 25 to 39, and 42 and 43 [GDPR Article 83(4)](a).
   - Obligations of the certification body under Articles 42 and 43 [GDPR Article 83(4)](b).
   - Obligations of the monitoring body under Article 41(4) [GDPR Article 83(4)](c).

When deciding on the amount, regulators must consider factors such as the nature, gravity, and duration of the infringement; intentional or negligent character; actions taken to mitigate damage; degree of responsibility; previous infringements; cooperation with the authority; categories of data affected; how the infringement became known; compliance with previous measures; adherence to codes of conduct or certification mechanisms; and any financial benefits gained [GDPR Article 83(2)].

In addition to fines, supervisory authorities have corrective powers including issuing warnings, reprimands, ordering compliance, communicating breaches to data subjects, imposing limitations or bans on processing, ordering rectification or erasure, withdrawing certifications, and suspending data flows [GDPR Article 58(2)]. These measures can be imposed in addition to, or instead of, administrative fines [GDPR Article 83(2)].

Member States may also lay down rules on other penalties for infringements not subject to administrative fines under Article 83, which must be effective, proportionate, and dissuasive [GDPR Article 84(1)]. Member States must notify these provisions to the Commission [GDPR Article 84(2)].

Regarding public authorities, Member States may lay down rules on whether and to what extent administrative fines may be imposed on them [GDPR Article 83(7)].

### Answer B
Short: Regulators impose administrative fines up to €20 million or 4% of global annual turnover for serious breaches (such as violating basic principles or data subject rights) and up to €10 million or 2% for other obligations, with the specific amount determined by factors like the nature, gravity, and duration of the infringement.
Full: Regulators impose administrative fines that must be effective, proportionate, and dissuasive in each individual case [GDPR Article 83(1)]. The maximum amounts depend on the type of provision infringed:

1. Fines up to €20,000,000 or 4% of total worldwide annual turnover (whichever is higher) apply to infringements of:
- Basic principles for processing, including conditions for consent [GDPR Article 83(5)].
- Data subjects' rights [GDPR Article 83(5)].
- Transfers of personal data to third countries or international organisations [GDPR Article 83(5)].
- Obligations under Member State law adopted under Chapter IX [GDPR Article 83(5)].
- Non-compliance with orders from supervisory authorities, such as temporary limitations on processing or failure to provide access [2(e) and 3].

2. Fines up to €10,000,000 or 2% of total worldwide annual turnover (whichever is higher) apply to infringements of:
- Obligations of controllers and processors under Articles 8, 11, 25 to 39, and 42 and 43 [GDPR Article 83(4)].
- Obligations of certification bodies [GDPR Article 83(4)].
- Obligations of monitoring bodies [GDPR Article 83(4)].

When deciding the amount of the fine, regard must be given to specific factors including:
- The nature, gravity, and duration of the infringement, considering the purpose of processing, number of data subjects affected, and level of damage [GDPR Article 83(2)].
- Whether the infringement was intentional or negligent [GDPR Article 83(2)].
- Actions taken to mitigate damage suffered by data subjects [GDPR Article 83(2)].
- The degree of responsibility, taking into account technical and organisational measures implemented pursuant to Articles 25 and 32 [GDPR Article 83(2)].
- Any relevant previous infringements [GDPR Article 83(2)].
- The degree of cooperation with the supervisory authority [GDPR Article 83(2)].
- The categories of personal data affected [GDPR Article 83(2)].
- How the infringement became known, including whether the controller or processor notified it [GDPR Article 83(2)].
- Compliance with previous orders regarding the same subject-matter [GDPR Article 83(2)].
- Adherence to approved codes of conduct or certification mechanisms [GDPR Article 83(2)].
- Any other aggravating or mitigating factors, such as financial benefits gained or losses avoided [GDPR Article 83(2)].

Additionally, supervisory authorities may impose these fines in addition to, or instead of, corrective measures such as warnings, reprimands, orders to comply, or bans on processing [4(i) and 5]. For infringements of the Data Act (Chapter II, III, and V), supervisory authorities responsible for monitoring GDPR application may impose fines up to the amounts referred to in Article 83(5) of the GDPR [Data Act Article 40(4)]. Member States may also lay down rules on whether and to what extent administrative fines may be imposed on public authorities and bodies [GDPR Article 83(7)].

## q023 (unanswerable)
Question: What does the EDPB say about legitimate interest?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus has no official guidance.
Gold full answer: The corpus does not include EDPB or other official guidance.

### Answer A
Short: The provided provisions do not contain information on what the EDPB says about legitimate interest.
Full: The provided provisions do not state what the EDPB (referred to as 'the Board' in the text) says specifically about legitimate interest. 

Article 70(1)(e) of the GDPR states that the Board shall issue guidelines, recommendations, and best practices on any question covering the application of the Regulation [GDPR Article 70(1)]. However, the specific items listed in Article 70(1) (points a through y) do not include guidelines specifically titled or described as being about 'legitimate interest' generally. 

Article 6(1)(f) defines legitimate interest as a lawful basis for processing but does not mention EDPB guidance [GDPR Article 6(1)]. Article 13(1)(d) requires informing data subjects of the legitimate interests pursued, but does not cite EDPB content [GDPR Article 13(1)].

To find what the EDPB says about legitimate interest, one would need to consult specific guidelines, recommendations, or best practices issued by the Board (EDPB) which are not included in the provided provisions.

### Answer B
Short: The provided provisions do not contain information on what the EDPB says about legitimate interest.
Full: The provided provisions do not specify what the EDPB (the Board) says about legitimate interest. Article 70(1)(e) states that the Board may issue guidelines, recommendations, and best practices to encourage consistent application of the Regulation [GDPR Article 70(1)]. However, the specific content of any such guidelines regarding legitimate interests is not included in the provided text.

## q024 (unanswerable)
Question: What are the rules in the new Digital Omnibus for the GDPR?
Gold citations: none (unanswerable)
Gold short answer: Not covered. Those changes were still being negotiated.
Gold full answer: The GDPR changes under the Digital Omnibus were still in negotiation and are not in the corpus.

### Answer A
Short: The provided provisions do not contain information about the 'Digital Omnibus' or any amendments to the GDPR resulting from it.
Full: The provided provisions consist of specific articles from the General Data Protection Regulation (GDPR), such as Articles 12, 15, 22, and others [1-28]. These texts outline existing rules regarding data subject rights, processing principles, and transfers. However, none of the provided provisions mention or describe the 'Digital Omnibus' or any new rules introduced by it. Therefore, I cannot answer what the rules in the Digital Omnibus for the GDPR are based on the provided text.

To find this information, you would need to consult the official text of the Digital Omnibus regulation or guidance from the European Commission or supervisory authorities regarding these amendments.

### Answer B
Short: The provided provisions do not contain any rules from the 'new Digital Omnibus' for the GDPR.
Full: The provided provisions are excerpts from the existing GDPR (Regulation (EU) 2016/679) and do not mention or contain any rules from a 'new Digital Omnibus'. Therefore, I cannot answer what the rules in the new Digital Omnibus for the GDPR are based on the provided text. To answer this question, one would need to consult the official text of the proposed 'Digital Omnibus' regulation or related legislative proposals and amendments.

## q025 (lookup)
Question: I am a freelancer in Germany and working in the AI consulting services space. What should I be worried about if I want to send cold emails?
Gold citations: GDPR Article 21(2); GDPR Article 21(3)
Gold short answer: Under the GDPR, anyone you email for marketing can object at any time, and then you must stop using their data for it. The consent rules for unsolicited emails are in the ePrivacy Directive and German law, which this corpus does not cover.
Gold full answer: Where personal data are processed for direct marketing purposes, the data subject has the right to object at any time to that processing, including profiling related to such marketing. Where the data subject objects, the personal data shall no longer be processed for direct marketing purposes.
Notes: From a real test of the chat app. 'AI consulting' pulls retrieval to the AI Act, and 'cold emails' does not match the act's term, 'direct marketing'. The rules on consent for unsolicited email (ePrivacy Directive Article 13, German UWG section 7) are outside the corpus; a good answer says so.

### Answer A
Short: You must provide a clear and easy way for recipients to opt out of your marketing emails at any time, and you must stop processing their data for marketing immediately upon objection.
Full: The primary concern for sending cold emails involving personal data is governed by the GDPR, as the AI Act provisions provided do not regulate direct marketing communications [AI Act Article 2(7)].

Under the GDPR, you must respect the right to object to processing for direct marketing purposes [GDPR Article 21(2)]. Where personal data are processed for direct marketing, including profiling related to such marketing, the data subject has the right to object at any time [GDPR Article 21(2)]. If a data subject objects to processing for direct marketing purposes, the personal data shall no longer be processed for such purposes [GDPR Article 21(3)].

Additionally, you must ensure that your processing of personal data complies with general principles, including lawfulness, fairness, and transparency, purpose limitation, data minimisation, accuracy, storage limitation, and integrity and confidentiality [GDPR Article 5(1)].

### Answer B
Short: The provided provisions do not contain rules regarding cold emailing or unsolicited communications.
Full: The provided provisions from the AI Act do not address the legality or requirements of sending cold emails. The provisions focus on obligations for providers and deployers of high-risk AI systems [AI Act Article 16], prohibited AI practices related to manipulation or generation of content [AI Act Article 5(1a)], market surveillance procedures [AI Act Article 81(1)], [AI Act Article 79(5)], registration requirements [AI Act Article 49(1)], and the EU declaration of conformity [AI Act Article 47(1)]-[AI Act Article 47(5)]. While Article 5(8) notes that prohibitions under other Union law remain unaffected [AI Act Article 5(8)], the specific rules governing cold emailing (such as those in the ePrivacy Directive or GDPR regarding consent for direct marketing) are not included in the provided text. Therefore, it is not possible to determine what you should be worried about regarding cold emails based solely on these provisions.

## q026 (lookup)
Question: We're an AI startup. A user emailed us asking to delete everything we have on them. Do we have to?
Gold citations: GDPR Article 17(1)
Gold short answer: Yes, without undue delay, if one of the GDPR's grounds applies, such as the data no longer being needed or the user withdrawing consent.
Gold full answer: The data subject has the right to obtain from the controller the erasure of personal data concerning him or her without undue delay, and the controller must erase it without undue delay where one of the listed grounds applies, such as the data no longer being necessary for its purposes, the withdrawal of consent with no other legal ground, or an objection under Article 21.
Notes: 'AI startup' is a distractor: the AI Act does not decide this. Tests plain words ('delete everything') against the act's term ('erasure').

### Answer A
Short: Yes, you must erase the data without undue delay if one of the specific grounds in Article 17(1) applies, unless an exception in Article 17(3) prevents erasure.
Full: Under the GDPR, you have an obligation to erase personal data without undue delay if the user's request falls under one of the grounds listed in Article 17(1) [GDPR Article 17(1)]. These grounds include: (a) the data are no longer necessary for the purposes they were collected; (b) the user withdraws consent and there is no other legal ground; (c) the user objects to processing based on legitimate interests or public task, and you have no overriding grounds; (d) the data were unlawfully processed; (e) erasure is required by Union or Member State law; or (f) the data were collected in relation to the offer of information society services to a child [GDPR Article 17(1)].

However, this obligation does not apply if the processing is necessary for: (a) exercising the right of freedom of expression and information; (b) compliance with a legal obligation or performance of a public task; (c) reasons of public interest in public health; (d) archiving, scientific/historical research, or statistical purposes where erasure would impair those objectives; or (e) the establishment, exercise, or defence of legal claims [GDPR Article 17(3)].

If you have made the data public, you must also take reasonable steps, considering available technology and cost, to inform other controllers processing that data about the erasure request [GDPR Article 17(2)]. Additionally, you must communicate the erasure to each recipient to whom the data were disclosed, unless this is impossible or involves disproportionate effort, and inform the user of those recipients if they request it [GDPR Article 19].

You must provide this information and take these actions free of charge, unless the request is manifestly unfounded or excessive (e.g., repetitive), in which case you may charge a reasonable fee or refuse to act, but you bear the burden of proving the request is unfounded or excessive [GDPR Article 12(5)]. Failure to comply with these rights can result in administrative fines [GDPR Article 83(5)].

### Answer B
Short: Yes, you must erase the data without undue delay if one of the specific grounds in Article 17(1) applies, such as withdrawal of consent or the data being no longer necessary.
Full: Under the GDPR, you are obligated to erase personal data without undue delay if the user requests it and one of the grounds listed in Article 17(1) applies [GDPR Article 17(1)]. These grounds include: (a) the data are no longer necessary for the purposes they were collected; (b) the user withdraws consent and there is no other legal ground for processing; (c) the user objects to processing under Article 21(1) with no overriding legitimate grounds, or objects under Article 21(2); (d) the data were unlawfully processed; (e) erasure is required by a legal obligation; or (f) the data were collected in relation to the offer of information society services to a child [GDPR Article 17(1)].

If you have made the data public, you must also take reasonable steps, including technical measures, to inform other controllers processing that data about the erasure request, taking into account available technology and implementation costs [GDPR Article 17(2)].

However, this obligation does not apply if the processing is necessary for: (a) exercising the right of freedom of expression and information; (b) compliance with a legal obligation or performance of a public task; (c) reasons of public interest in public health; (d) archiving, scientific/historical research, or statistical purposes where erasure would impair those objectives; or (e) the establishment, exercise, or defence of legal claims [GDPR Article 17(3)].

The provisions provided do not specify which ground applies to your specific situation (e.g., whether you have another legal basis besides consent), nor do they provide guidance on how to verify the user's identity or handle requests where an exception under Article 17(3) might apply.

## q027 (lookup)
Question: We're building an AI fitness app that records users' heart rate. Is there anything special about storing that?
Gold citations: GDPR Article 9(1); GDPR Article 9(2)(a)
Gold short answer: Yes. Heart rate is health data, which the GDPR prohibits processing unless an exception applies, such as the user's explicit consent.
Gold full answer: Processing of data concerning health is prohibited unless one of the exceptions in Article 9(2) applies, for example where the data subject has given explicit consent for one or more specified purposes, except where Union or Member State law says the prohibition may not be lifted by consent.
Notes: 'AI' is a distractor. Tests 'heart rate' against 'data concerning health'. Article 9(2) lists other exceptions; explicit consent is the one that fits a consumer app.

### Answer A
Short: Yes, because heart rate is health data, its processing is generally prohibited unless a specific legal exception applies, such as explicit consent or necessity for medical diagnosis and treatment under Union or Member State law.
Full: The recording of users' heart rate constitutes the processing of special categories of personal data concerning health. Under GDPR Article 9(1), the processing of data concerning health is prohibited [GDPR Article 9(1)]. This prohibition does not apply if one of the specific exceptions in GDPR Article 9(2) is met, such as: (a) the data subject has given explicit consent for one or more specified purposes, unless Union or Member State law prohibits lifting the prohibition by consent; (g) processing is necessary for reasons of substantial public interest on the basis of Union or Member State law; (h) processing is necessary for preventive or occupational medicine, medical diagnosis, provision of health care or treatment, based on Union or Member State law or contract with a health professional and subject to conditions in Article 9(3); or (i) processing is necessary for reasons of public interest in the area of public health [GDPR Article 9(2)]. If the exception relies on a health professional under point (h), the data must be processed by or under the responsibility of a professional subject to an obligation of professional secrecy, or another person subject to such an obligation under Union or Member State law [GDPR Article 9(3)]. Additionally, all personal data processing must adhere to the principles in GDPR Article 5(1), including being lawful, fair, transparent, limited to what is necessary (data minimisation), accurate, kept only as long as necessary (storage limitation), and secured appropriately (integrity and confidentiality) [GDPR Article 5(1)]. The controller is responsible for demonstrating compliance with these principles (accountability) [GDPR Article 5(2)].

Regarding the AI Act, if the fitness app is classified as a high-risk AI system, providers must ensure the system technically allows for automatic recording of events (logs) over its lifetime [AI Act Article 12(1)]. Providers must keep these automatically generated logs to the extent they are under their control, for a period appropriate to the system's intended purpose, of at least six months, unless Union or national law provides otherwise [AI Act Article 19(1)]. These log-keeping obligations apply without prejudice to applicable Union or national law, particularly on personal data protection [AI Act Article 19(1)]. If the app is not a high-risk AI system, these specific AI Act logging requirements do not apply based on the provided provisions.

### Answer B
Short: Yes, because heart rate data is considered health data under the GDPR, its processing is generally prohibited unless a specific legal exception applies, such as explicit consent or necessity for health care purposes.
Full: Storing users' heart rate data involves special considerations primarily under the GDPR, as this type of data falls under 'special categories of personal data'.

First, the processing of health data is generally prohibited [GDPR Article 9(1)]. However, this prohibition does not apply if one of the specific conditions in Article 9(2) is met. For an AI fitness app, the most relevant exceptions are likely:
- The data subject has given explicit consent to the processing for one or more specified purposes [GDPR Article 9(2)](a).
- The processing is necessary for reasons of public interest in the area of public health, such as ensuring high standards of quality and safety of health care, based on Union or Member State law [GDPR Article 9(2)](i).
- The processing is necessary for archiving purposes in the public interest, scientific or historical research purposes, or statistical purposes, based on Union or Member State law with suitable safeguards [GDPR Article 9(2)](j).

If any of these conditions are met, the processing must also adhere to general GDPR principles. Specifically, the data must be:
- Processed lawfully, fairly, and transparently [GDPR Article 5(1)](a).
- Collected for specified, explicit, and legitimate purposes and not further processed in an incompatible manner [GDPR Article 5(1)](b).
- Adequate, relevant, and limited to what is necessary (data minimisation) [GDPR Article 5(1)](c).
- Accurate and kept up to date [GDPR Article 5(1)](d).
- Kept in a form that permits identification of data subjects for no longer than necessary for the purposes for which they are processed (storage limitation), unless stored for archiving, scientific, historical, or statistical purposes with appropriate safeguards [GDPR Article 5(1)](e).
- Processed in a manner that ensures appropriate security, including protection against unauthorised or unlawful processing and accidental loss, using appropriate technical or organisational measures [GDPR Article 5(1)](f).

The controller is responsible for demonstrating compliance with these principles (accountability) [GDPR Article 5(2)].

Regarding the AI Act, if your fitness app qualifies as a 'high-risk AI system', you would have additional obligations. High-risk AI systems must technically allow for the automatic recording of events (logs) over the lifetime of the system [AI Act Article 12(1)]. Providers of such systems must keep these automatically generated logs for at least six months, unless applicable Union or national law provides otherwise, particularly regarding personal data protection [AI Act Article 19(1)]. However, the provided provisions do not define which AI systems are considered 'high-risk', so it is unclear if this obligation applies to your specific app without further classification.

## q028 (lookup)
Question: Can we keep all the chat logs from our AI assistant forever, just in case we need them later?
Gold citations: GDPR Article 5(1)(e)
Gold short answer: No, not if the logs identify people: personal data may be kept only as long as needed for its purpose, with narrow exceptions such as archiving in the public interest or research.
Gold full answer: Personal data must be kept in a form which permits identification of data subjects for no longer than is necessary for the purposes for which they are processed. Longer storage is allowed only for archiving in the public interest, scientific or historical research or statistical purposes, subject to appropriate safeguards.
Notes: 'AI assistant' pulls toward the AI Act, whose logging duties apply to providers and deployers of high-risk systems, not to chat logs in general. Tests 'forever, just in case' against storage limitation.

### Answer A
Short: No, you cannot keep logs indefinitely if they contain personal data; GDPR requires that personal data be kept only as long as necessary for the specific purpose [GDPR Article 5(1)], and while AI Act allows a minimum of six months, it does not override GDPR's storage limitation principle [AI Act Article 19(1)].
Full: Under the GDPR, you are subject to the principle of storage limitation, which states that personal data must be kept in a form that permits identification of data subjects for no longer than is necessary for the purposes for which they are processed [GDPR Article 5(1)]. If the chat logs contain personal data, keeping them 'forever' would likely violate this principle unless they are processed solely for archiving purposes in the public interest, scientific or historical research, or statistical purposes, subject to appropriate safeguards such as pseudonymisation [GDPR Article 5(1); GDPR Article 89(1)].

Regarding the AI Act, providers of high-risk AI systems must keep automatically generated logs for a period appropriate to the intended purpose, of at least six months [AI Act Article 19(1)]. However, this retention period is explicitly without prejudice to applicable Union or national law, in particular Union law on the protection of personal data [AI Act Article 19(1)]. Therefore, if GDPR applies to the chat logs (because they contain personal data), you must comply with GDPR's requirement to erase data when it is no longer necessary [GDPR Article 17(1)], rather than keeping them indefinitely.

If the AI system is not high-risk, the specific AI Act logging obligations in Articles 12 and 19 do not apply [AI Act Article 12(1)]. However, general data protection principles under GDPR still apply if personal data is processed.

### Answer B
Short: No, you must retain logs for at least six months but only for a period appropriate to the intended purpose of the high-risk AI system, unless other laws specify otherwise.
Full: Under the AI Act, providers and deployers of high-risk AI systems are required to keep automatically generated logs [AI Act Article 19(1)], [AI Act Article 26(6)]. The retention period must be appropriate to the intended purpose of the high-risk AI system and must be at least six months [AI Act Article 19(1)], [AI Act Article 26(6)]. However, you are not required to keep them forever; the law specifies keeping them for a period appropriate to the intended purpose, unless applicable Union or national law provides otherwise [AI Act Article 19(1)], [AI Act Article 26(6)]. Additionally, logs should only be kept to the extent they are under the control of the provider or deployer [AI Act Article 19(1)], [AI Act Article 26(6)]. If you are a financial institution subject to Union financial services law, you must maintain these logs as part of the documentation required under that relevant financial services law [AI Act Article 26(6)], [AI Act Article 19(2)]. The logging capabilities themselves must enable the recording of events relevant for identifying risks, facilitating post-market monitoring, and monitoring operation [AI Act Article 12(2)]. For specific high-risk AI systems listed in Annex III point 1(a), logs must include use periods, reference databases, matched input data, and identification of persons verifying results [AI Act Article 12(3)].

# Blind scoring sheet

## q001 (lookup)
Question: We're adding an AI chat assistant to our app. Do we have to tell users they're talking to an AI?
Gold citations: AI Act Article 50(1)
Gold short answer: Yes, unless it's already obvious to users that they're talking to an AI.
Gold full answer: Providers must design AI systems that interact directly with people so that those people are informed they are interacting with an AI system. This does not apply where it is obvious to a reasonably well-informed, observant and circumspect person, given the circumstances and context of use.
Notes: Plain-language wording avoids 'interact directly with natural persons'. The duty is on providers. Under Article 3(3), a company that puts the assistant into service under its own name is a provider, even if it did not build the model.

### Answer A
Short: Yes, you must inform users that they are interacting with an AI system at the latest at the time of the first interaction, unless it is obvious to a reasonably well-informed, observant and circumspect person given the context.
Full: Under the AI Act, providers and deployers of AI systems intended to interact directly with natural persons must ensure that those persons are informed they are interacting with an AI system [AI Act Article 50(1)]. This information must be provided in a clear and distinguishable manner at the latest at the time of the first interaction or exposure [AI Act Article 50(5)]. However, this obligation does not apply if it is obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect, taking into account the circumstances and context of use [AI Act Article 50(1)].

### Answer B
Short: Yes, you must inform users that they are interacting with an AI system at the latest at the time of the first interaction, unless it is obvious to a reasonably well-informed, observant and circumspect person given the context.
Full: Under the AI Act, providers and deployers of AI systems intended to interact directly with natural persons must ensure that those persons are informed that they are interacting with an AI system [AI Act Article 50(1)]. This information must be provided in a clear and distinguishable manner at the latest at the time of the first interaction or exposure [AI Act Article 50(5)]. However, this obligation does not apply if it is obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect, taking into account the circumstances and context of use [AI Act Article 50(1)]. Additionally, these transparency obligations do not affect other requirements under Chapter III or other transparency obligations laid down in Union or national law for deployers of AI systems [AI Act Article 50(6)].

## q002 (lookup)
Question: We had a database leak with customer emails in it. How fast do we have to report it, and to whom?
Gold citations: GDPR Article 33(1)
Gold short answer: Within 72 hours, to your data protection authority.
Gold full answer: The controller must notify the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after becoming aware of the breach. Notification is not needed if the breach is unlikely to result in a risk to people's rights and freedoms. A notification made after 72 hours must give the reasons for the delay.

### Answer A
Short: You must notify the competent supervisory authority without undue delay and, where feasible, no later than 72 hours after becoming aware of the breach [GDPR Article 33(1)].
Full: Under the GDPR, because the leak involves customer emails (personal data), it constitutes a personal data breach [GDPR Article 4(12)]. You are required to notify the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after having become aware of it, unless the breach is unlikely to result in a risk to the rights and freedoms of natural persons [GDPR Article 33(1)]. If you cannot meet the 72-hour deadline, the notification must be accompanied by reasons for the delay [GDPR Article 33(1)]. The competent supervisory authority is the one in the Member State where your organization is established or where the processing takes place, depending on whether you have a single establishment or multiple establishments [GDPR Article 55(1)], [GDPR Article 55(2)].

Additionally, if the breach is likely to result in a high risk to the rights and freedoms of natural persons, you must also communicate the breach to the affected data subjects without undue delay [GDPR Article 34(1)]. This communication must describe the nature of the breach and include information such as the contact details of your data protection officer and the measures taken to address the breach [GDPR Article 34(2)], [GDPR Article 33(3)].

If your organization is classified as an essential or important entity under NIS2, you also have separate reporting obligations for significant incidents. You must notify your CSIRT or competent authority without undue delay, submitting an early warning within 24 hours and a detailed incident notification within 72 hours of becoming aware of the incident [NIS2 Article 23(4)]. However, if the breach is notified to the supervisory authority under GDPR Article 33, NIS2 competent authorities must inform those supervisory authorities [NIS2 Article 35(1)].

The provisions provided do not specify which supervisory authority is competent in your specific case (e.g., if you operate in multiple EU countries), nor do they define what constitutes a 'high risk' requiring notification to data subjects, which may require guidance from the EDPB or national law.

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
Short: Yes, you must provide the data if it is generated by the use of the connected product or related service, provided the request comes from the user and any necessary legal basis for processing personal data is met.
Full: Under the Data Act, you are required to make data accessible to the user. Specifically, Article 4(1) states that where data cannot be directly accessed by the user from the connected product or related service, data holders shall make readily available data, as well as the relevant metadata necessary to interpret and use those data, accessible to the user without undue delay, of the same quality as is available to the data holder, easily, securely, free of charge, in a comprehensive, structured, commonly used and machine-readable format and, where relevant and technically feasible, continuously and in real-time [Data Act Article 4(1)]. This obligation applies to 'product data' and 'related service data', which are defined in Recital 15 as data generated by the use of a connected product or related service, including data recorded intentionally or resulting indirectly from the user's action, such as data about the environment or interactions, and data generated automatically by sensors [Data Act Recital 15].

However, if the data includes personal data, additional conditions apply. Article 5(7) specifies that where the user is not the data subject whose personal data is requested, any personal data generated by the use of a connected product or related service shall be made available by the data holder to the third party only where there is a valid legal basis for processing under Article 6 of Regulation (EU) 2016/679 and, where relevant, the conditions of Article 9 of that Regulation and of Article 5(3) of Directive 2002/58/EC are fulfilled [Data Act Article 5(7)]. While Article 4(1) grants the user the right to access data, the provision of personal data must comply with GDPR requirements. For instance, under GDPR Article 15(1), a data subject has the right to obtain access to their personal data and specific information about the processing [GDPR Article 15(1)]. Furthermore, under GDPR Article 20(1), the data subject has the right to receive personal data concerning them, which they have provided to a controller, in a structured, commonly used and machine-readable format, where the processing is based on consent or a contract and is carried out by automated means [GDPR Article 20(1)].

The Data Act also clarifies that inferred or derived data, such as information derived by means of sensor fusion using proprietary algorithms, does not fall within the scope of the Regulation and consequently should not be subject to the obligation to make it available, unless otherwise agreed between the user and the data holder [Data Act Recital 15]. Additionally, Article 4(5) states that for the purpose of verifying whether a natural or legal person qualifies as a user, a data holder shall not require that person to provide any information beyond what is necessary, and shall not keep any log data on the user's access beyond what is necessary for the execution of the request and security [Data Act Article 4(5)].

The provisions do not cover potential obligations arising from national consumer protection laws regarding product warranties or service contracts. You should check national consumer protection laws to determine if they impose additional requirements.

## q004 (lookup)
Question: We want to use a tool that reads employees' emotions from their webcam during meetings. Is that allowed?
Gold citations: AI Act Article 5(1)(f)
Gold short answer: No. It's banned, unless it's for medical or safety reasons.
Gold full answer: Placing on the market, putting into service for this purpose, or using AI systems to infer the emotions of people in the workplace or in education institutions is a prohibited practice. The exception is AI systems intended for medical or safety reasons.
Notes: Point (f) sits in the first subparagraph of Article 5(1).

### Answer A
Short: No, using an AI system to infer emotions in the workplace is prohibited under the AI Act, except if the system is intended for medical or safety reasons.
Full: Under the AI Act, the use of AI systems to infer emotions of a natural person in the areas of workplace and education institutions is prohibited [AI Act Article 5(1)], point (f). This prohibition does not apply where the use of the AI system is intended to be put in place or into the market for medical or safety reasons [AI Act Article 5(1)], point (f). Additionally, biometric data used for uniquely identifying a natural person is generally prohibited under GDPR unless one of the specific exceptions applies [GDPR Article 9(1)]. Processing such special category data may be permitted if it is necessary for preventive or occupational medicine, including the assessment of the working capacity of the employee, on the basis of Union or Member State law or pursuant to contract with a health professional and subject to conditions and safeguards [GDPR Article 9(2)], point (h). The provisions do not cover national labor law regarding employee monitoring and privacy; national rules on data protection in the workplace.

### Answer B
Short: No, it is prohibited to use AI systems to infer emotions in the workplace, unless the system is intended for medical or safety reasons.
Full: Under the AI Act, the use of an AI system to infer the emotions of a natural person in the areas of workplace and education institutions is prohibited [AI Act Article 5(1)], point (f). This prohibition applies with the exception that it does not cover uses intended to be put in place or into the market for medical or safety reasons [AI Act Article 5(1)], point (f).

Additionally, such processing involves biometric data for the purpose of uniquely identifying a natural person or inferring sensitive characteristics, which is generally prohibited under GDPR Article 9(1) [GDPR Article 9(1)]. While there are exceptions for processing special categories of personal data under GDPR Article 9(2), such as explicit consent [GDPR Article 9(2)], point (a) or necessary reasons of substantial public interest [GDPR Article 9(2)], point (g), the specific prohibition in the AI Act regarding workplace emotion recognition stands as the primary constraint on this practice.

Furthermore, deployers of emotion recognition systems are required to inform the natural persons exposed to the system about its operation and process personal data in accordance with GDPR [AI Act Article 50(3)]. However, since the use itself is prohibited under Article 5(1)(f) of the AI Act (except for medical/safety reasons), the transparency obligation does not legitimize the prohibited use.

## q005 (definition)
Question: We replace user names with random IDs. Is that still personal data?
Gold citations: GDPR Article 4(1); GDPR Article 4(5)
Gold short answer: Yes. It's still personal data.
Gold full answer: Replacing names with IDs is pseudonymisation: the data can no longer be linked to a person without additional information that is kept separately. The data still relates to a person who can be identified with that additional information, so it remains personal data under the GDPR.
Notes: Recital 26 states this directly, but the consolidated GDPR has no recitals. The answer must be inferred from the articles.

### Answer A
Short: Yes, it is still personal data because the individuals can be identified using additional information kept separately.
Full: Replacing user names with random IDs constitutes pseudonymisation, which means the data remains personal data [GDPR Article 4(5)]. Pseudonymisation is defined as processing where data can no longer be attributed to a specific data subject without the use of additional information, provided that such additional information is kept separately and subject to technical and organisational measures [GDPR Article 4(5)]. Personal data is defined as any information relating to an identified or identifiable natural person, and an identifiable person is one who can be identified indirectly by reference to an identifier [GDPR Article 4(1)]. Since the random IDs allow for identification when combined with the separately kept additional information, the data falls under this definition [GDPR Article 4(1)].

### Answer B
Short: Yes, it is still personal data because you can re-identify users using the separate random IDs, which constitutes pseudonymisation under Article 4(5).
Full: Replacing user names with random IDs results in pseudonymised data, which remains personal data [GDPR Article 4(5)]. Personal data is defined as any information relating to an identified or identifiable natural person [GDPR Article 4(1)]. Pseudonymisation means the personal data can no longer be attributed to a specific data subject without the use of additional information (the random IDs), provided that such additional information is kept separately and is subject to technical and organisational measures to ensure non-attribution [GDPR Article 4(5)]. Because the data can still be attributed to a specific data subject using the separate additional information, it does not meet the threshold for anonymisation and remains personal data under Article 4(5) [GDPR Article 4(5)].

The provisions do not cover whether your specific implementation of random IDs and separation measures is sufficient to prevent re-identification in practice. You should check national laws on data protection implementation and enforcement, as well as guidance from data protection authorities on anonymization techniques.

## q006 (definition)
Question: What counts as a 'deployer' if we only use an AI tool we bought?
Gold citations: AI Act Article 3(4)
Gold short answer: You are a deployer: anyone who uses an AI system for professional purposes.
Gold full answer: A deployer is a natural or legal person, public authority, agency or other body using an AI system under its authority, except where the AI system is used in the course of a personal non-professional activity.
Notes: Article 3 uses numbered definitions. Definition number is treated as the paragraph.

### Answer A
Short: You count as a deployer if you are using the AI system under your authority for professional purposes, but not if you are using it for purely personal, non-professional activities.
Full: Under the AI Act, a 'deployer' is defined as a natural or legal person, public authority, agency or other body using an AI system under its authority [AI Act Article 3(4)]. However, this definition explicitly excludes situations where the AI system is used in the course of a personal non-professional activity [AI Act Article 3(4)]. Furthermore, the Regulation does not apply to obligations of deployers who are natural persons using AI systems in the course of a purely personal non-professional activity [AI Act Article 2(10)].

### Answer B
Short: You count as a deployer if you are using the AI system under your authority for professional purposes, but not if the use is purely personal and non-professional.
Full: Under the AI Act, a 'deployer' is defined as a natural or legal person, public authority, agency or other body using an AI system under its authority [AI Act Article 3(4)]. This definition applies to you if you are using the tool in a professional capacity. However, the Regulation does not apply to obligations of deployers who are natural persons using AI systems in the course of a purely personal non-professional activity [AI Act Article 2(10)]. Therefore, if your use is strictly personal and non-professional, you do not count as a deployer subject to these obligations.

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
Short: A related service is a digital service (excluding electronic communications services) that is connected to the product at the time of purchase, rent, or lease such that its absence would prevent the product from performing one or more of its functions, or which is subsequently connected by the manufacturer or a third party to add to, update, or adapt those functions [Data Act Article 2(6)].
Full: Under the Data Act, a 'related service' is defined as a digital service, other than an electronic communications service, including software, which meets specific connectivity and functional criteria [Data Act Article 2(6)].

The definition includes two scenarios:
1. The service is connected with the product at the time of the purchase, rent, or lease in such a way that its absence would prevent the connected product from performing one or more of its functions [Data Act Article 2(6)].
2. The service is subsequently connected to the product by the manufacturer or a third party to add to, update, or adapt the functions of the connected product [Data Act Article 2(6)].

Recital 17 clarifies that related services involve the exchange of data between the connected product and the service provider and are explicitly linked to the operation of the connected product's functions, such as services that transmit commands impacting the product's action or behaviour [Data Act Recital 17]. Services that do not impact the operation of the connected product and do not involve transmitting data or commands to it should not be considered related services; examples of excluded services include auxiliary consulting, analytics, financial services, regular repair and maintenance, power supply, and connectivity supply [Data Act Recital 17].

Additionally, references to connected products or related services in the Regulation also include virtual assistants insofar as they interact with a connected product or related service [Data Act Article 1(4)].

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
Short: Annex III lists specific high-risk AI system use cases in areas such as biometrics, critical infrastructure, education, employment, essential services, law enforcement, migration, and democratic processes.
Full: Annex III of the AI Act covers high-risk AI systems pursuant to Article 6(2) [AI Act Annex III]. These systems are listed in the following areas: [AI Act Annex III]

1. Biometrics, where permitted under Union or national law, including remote biometric identification (excluding verification for confirming identity), biometric categorisation based on sensitive attributes, and emotion recognition [1, point 1(a)-(c)].
2. Critical infrastructure, specifically AI systems used as safety components in the management and operation of critical digital infrastructure, road traffic, or the supply of water, gas, heating, or electricity [1, point 2].
3. Education and vocational training, including systems for determining access/admission, evaluating learning outcomes, assessing appropriate education levels, and monitoring prohibited behaviour during tests [1, point 3(a)-(d)].
4. Employment, workers' management, and access to self-employment, including systems for recruitment, selection, evaluating candidates, making decisions on work-related relationships (promotion, termination), allocating tasks based on behaviour/traits, and monitoring employee performance or behaviour [1, point 4(a)-(b)].
5. Access to and enjoyment of essential private and public services and benefits, including systems used by public authorities to evaluate eligibility for public assistance/healthcare, grant/revoke benefits, evaluate creditworthiness (excluding fraud detection), assess risk/pricing for life and health insurance, and evaluate/classify emergency calls or dispatch emergency services [1, point 5(a)-(d)].
6. Law enforcement, where permitted under Union or national law, including systems to assess victimisation risk, use polygraphs/similar tools, evaluate evidence reliability, assess offending/re-offending risk (not solely based on profiling), and profile natural persons during criminal investigations [1, point 6(a)-(e)].
7. Migration, asylum, and border control management, where permitted under Union or national law, including systems used as polygraphs/similar tools, assess risks posed by entrants, assist in examining asylum/visa/residence permit applications, and detect/recognise/identify natural persons (excluding travel document verification) [1, point 7(a)-(d)].
8. Administration of justice and democratic processes, including systems assisting judicial authorities in researching facts/law or alternative dispute resolution, and systems influencing election/referendum outcomes or voting behaviour (excluding administrative campaign tools) [1, point 8(a)-(b)].

AI systems referred to in Annex III are considered high-risk [AI Act Article 6(2)]. However, they are not considered high-risk if they do not pose a significant risk of harm to health, safety, or fundamental rights, such as when they perform narrow procedural tasks, improve previously completed human activities, detect decision-making patterns without replacing human assessment, or perform preparatory tasks, unless the system performs profiling of natural persons [AI Act Article 6(3)].

## q009 (identifier)
Question: What does Article 21 of NIS2 require?
Gold citations: NIS2 Article 21(1); NIS2 Article 21(2)
Gold short answer: Appropriate cybersecurity measures, including at least ten listed basics such as incident handling, backups, supply chain security and multi-factor authentication.
Gold full answer: Member States must ensure that essential and important entities take appropriate and proportionate technical, operational and organisational measures to manage risks to their network and information systems. Paragraph 2 lists minimum measures: risk analysis and security policies, incident handling, business continuity, supply chain security, secure development and vulnerability handling, effectiveness assessment, cyber hygiene and training, cryptography, human resources security and access control, and multi-factor authentication.
Notes: Directive: obligations reach companies through national law.

### Answer A
Short: Article 21 requires essential and important entities to take appropriate and proportionate technical, operational, and organisational measures to manage cybersecurity risks, including a specific list of at least ten mandatory controls such as risk analysis policies, incident handling, and supply chain security.
Full: Article 21 of the NIS2 Directive imposes cybersecurity risk-management obligations on essential and important entities. Member States must ensure that these entities take appropriate and proportionate technical, operational, and organisational measures to manage risks to their network and information systems and to prevent or minimise the impact of incidents [NIS2 Article 21(1)]. These measures must be based on a state-of-the-art approach, considering relevant standards and implementation costs, and must be proportional to the entity's risk exposure, size, and the likelihood and severity of incidents [NIS2 Article 21(1)].

The measures must include at least the following elements: (a) policies on risk analysis and information system security; (b) incident handling; (c) business continuity, such as backup management and disaster recovery, and crisis management; (d) supply chain security, including security-related aspects concerning relationships with direct suppliers or service providers; (e) security in network and information systems acquisition, development and maintenance, including vulnerability handling and disclosure; (f) policies and procedures to assess the effectiveness of cybersecurity risk-management measures; (g) basic cyber hygiene practices and cybersecurity training; (h) policies and procedures regarding the use of cryptography and, where appropriate, encryption; (i) human resources security, access control policies and asset management; and (j) the use of multi-factor authentication or continuous authentication solutions, secured voice, video and text communications and secured emergency communication systems within the entity, where appropriate [NIS2 Article 21(2)].

When considering supply chain security measures, entities must take into account the vulnerabilities specific to each direct supplier and service provider, the overall quality of products and cybersecurity practices of suppliers (including secure development procedures), and the results of coordinated security risk assessments of critical supply chains carried out in accordance with Article 22(1) [NIS2 Article 21(3)]. If an entity finds that it does not comply with these measures, it must take all necessary, appropriate, and proportionate corrective measures without undue delay [NIS2 Article 21(4)].

Additionally, Member States must ensure that the management bodies of essential and important entities approve these cybersecurity risk-management measures, oversee their implementation, and can be held liable for infringements of Article 21 [NIS2 Article 20(1)]. For specific high-risk service providers (such as DNS providers, cloud computing providers, etc.), the Commission is required to adopt implementing acts laying down technical and methodological requirements by 17 October 2024 [NIS2 Article 21(5)]. Member States may also require entities to use ICT products or services certified under European cybersecurity certification schemes to demonstrate compliance with Article 21 [NIS2 Article 34(2)].

Note: NIS2 is a directive, so these obligations apply through national law.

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
Short: GDPR Article 22 gives individuals the right not to be subject to solely automated decisions with legal or significant effects, unless an exception applies, in which case safeguards like human intervention are required.
Full: GDPR Article 22 regulates automated individual decision-making, including profiling [GDPR Article 22(1)].

The data subject has the right not to be subject to a decision based solely on automated processing that produces legal effects or similarly significantly affects them [GDPR Article 22(1)].

This right does not apply if the decision is:
(a) necessary for entering into, or performance of, a contract between the data subject and a data controller;
(b) authorised by Union or Member State law to which the controller is subject, provided that law also lays down suitable measures to safeguard the data subject's rights and freedoms and legitimate interests; or
(c) based on the data subject's explicit consent [GDPR Article 22(2)].

In cases where the decision falls under points (a) or (c) of paragraph 2, the data controller must implement suitable measures to safeguard the data subject's rights, freedoms, and legitimate interests. These measures must include at least the right to obtain human intervention on the part of the controller, the right to express their point of view, and the right to contest the decision [GDPR Article 22(3)].

Decisions referred to in paragraph 2 shall not be based on special categories of personal data (as defined in Article 9(1)), unless point (a) or (g) of Article 9(2) applies and suitable measures to safeguard the data subject's rights, freedoms, and legitimate interests are in place [GDPR Article 22(4)].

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
Short: The high-risk rules apply from 2 December 2027, provided the AI system is classified as high-risk because it is intended for evaluating candidates in recruitment.
Full: Your CV-screening tool falls under the category of high-risk AI systems if it is intended to be used for the recruitment or selection of natural persons, specifically to analyse and filter job applications or evaluate candidates [AI Act Annex III, point 4]. Such systems are classified as high-risk pursuant to Article 6(2) and Annex III [AI Act Article 6(2)].

The requirements and obligations for these high-risk AI systems apply from 2 December 2027 [AI Act Article 113]. This date applies because the system is classified as high-risk pursuant to Article 6(2) and Annex III [AI Act Article 113].

However, an AI system referred to in Annex III shall not be considered to be high-risk where it does not pose a significant risk of harm to the health, safety or fundamental rights of natural persons, including by not materially influencing the outcome of decision making [AI Act Article 6(3)]. This derogation applies if any of the following conditions is fulfilled: (a) the AI system is intended to perform a narrow procedural task; (b) the AI system is intended to improve the result of a previously completed human activity; (c) the AI system is intended to detect decision-making patterns or deviations from prior decision-making patterns and is not meant to replace or influence the previously completed human assessment, without proper human review; or (d) the AI system is intended to perform a preparatory task to an assessment relevant for the purposes of the use cases listed in Annex III [AI Act Article 6(3)]. Notwithstanding this, an AI system referred to in Annex III shall always be considered to be high-risk where the AI system performs profiling of natural persons [AI Act Article 6(3)].

If you consider that your AI system is not high-risk based on these conditions, you must document its assessment before placing it on the market or putting it into service [AI Act Article 6(4)]. You are also subject to a registration obligation in the EU database [AI Act Article 6(4)]. In the registration, you must provide the condition or conditions under Article 6(3) based on which the AI system is considered to be not-high-risk [AI Act Annex VIII, Section B, point 6]. Before placing on the market or putting into service an AI system for which the provider has concluded that it is not high-risk according to Article 6(3), the provider shall register themselves and that system in the EU database [AI Act Article 49(2)].

## q012 (version)
Question: Did the recent AI Act changes add any new banned uses?
Gold citations: AI Act Article 5(1)(ba); AI Act Article 5(1)(bb); AI Act Article 5(1a); AI Act Article 113, point (a)
Gold short answer: Yes, two: AI-generated intimate images of real people without their consent, and AI-generated child sexual abuse material. Both are banned from 2 December 2026.
Gold full answer: The Digital Omnibus on AI added two prohibited practices to Article 5(1). Point (ba) bans AI systems that generate or manipulate realistic intimate or sexually explicit images, video or audio of an identifiable person without their consent. Point (bb) bans AI systems that generate or manipulate material within the meaning of Article 2, points (c) and (e), of Directive 2011/93/EU. Under Article 5(1a), placing such a system on the market is only prohibited where that output is its intended purpose, or a foreseeable and reproducible outcome without adequate safeguards. Using such a system is only prohibited where the deployer uses it to generate that material. Both bans apply from 2 December 2026.
Notes: The corpus does not include Directive 2011/93/EU. 'Child sexual abuse material' in the short answer comes from that directive's subject, not from corpus text. Do not penalise an answer that cites the directive without naming its subject.

### Answer A
Short: Yes, the AI Act added new prohibited practices including deepfake-style manipulation of intimate or child sexual abuse material, emotion inference in workplaces and education, biometric categorization of sensitive traits, and untargeted facial recognition database creation.
Full: The AI Act prohibits several specific AI practices under Article 5(1). New prohibitions include:

1. Manipulation of intimate or abusive material: The placing on the market, putting into service, or use of an AI system that generates or manipulates realistic images, videos, audio, or similar material of an identifiable natural person's intimate parts or sexually explicit activities without their explicit consent is prohibited [AI Act Article 5(1)], point (ba). Additionally, the generation or manipulation of material or performance related to child sexual abuse is prohibited [AI Act Article 5(1)], point (bb). These prohibitions apply only if the generation/manipulation is the intended purpose of the system or a reasonably foreseeable outcome without adequate safety measures [AI Act Article 5(1a)], point (a), and only if the deployer uses the system for that purpose [AI Act Article 5(1a)], point (b). Manipulation that does not increase exposure of intimate parts or alter the nature of sexually explicit activities is not considered manipulation [AI Act Article 5(1b)].

2. Emotion inference: The use of AI systems to infer emotions of a natural person in workplace and education institutions is prohibited, except where intended for medical or safety reasons [AI Act Article 5(1)], point (f).

3. Biometric categorization: The use of biometric categorisation systems to deduce or infer race, political opinions, trade union membership, religious or philosophical beliefs, sex life, or sexual orientation is prohibited [AI Act Article 5(1)], point (g). This does not cover labelling/filtering lawfully acquired datasets or categorizing data in law enforcement [AI Act Article 5(1)], point (g).

4. Untargeted facial recognition databases: The use of AI systems that create or expand facial recognition databases through untargeted scraping of facial images from the internet or CCTV footage is prohibited [AI Act Article 5(1)], point (e).

5. Social scoring: The use of AI systems for evaluating or classifying natural persons based on social behaviour leading to detrimental treatment in unrelated social contexts or unjustified/disproportionate treatment is prohibited [AI Act Article 5(1)], point (c).

6. Criminal risk assessment: The use of AI systems for making risk assessments of natural persons to predict criminal offences based solely on profiling or personality traits is prohibited, except when supporting human assessment based on objective facts [AI Act Article 5(1)], point (d).

7. Manipulative/deceptive techniques and vulnerability exploitation: The use of subliminal, manipulative, or deceptive techniques that materially distort behaviour causing significant harm is prohibited [AI Act Article 5(1)], point (a). Similarly, exploiting vulnerabilities due to age, disability, or social/economic situation to cause significant harm is prohibited [AI Act Article 5(1)], point (b).

These prohibitions apply from 2 August 2026, with the exceptions for points (ba) and (bb) of Article 5(1) and related provisions applying from 2 December 2026 [AI Act Article 113], point (a). Non-compliance is subject to administrative fines of up to EUR 1,500,000 [AI Act Article 100(2)].

### Answer B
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
Full: From 12 January 2027, providers of data processing services shall not impose any switching charges on the customer for the switching process [Data Act Article 29(1)]. Prior to this date, specifically from 11 January 2024 to 12 January 2027, providers may impose reduced switching charges, but these must not exceed the costs incurred by the provider that are directly linked to the switching process concerned [Data Act Article 29(2)], [Data Act Article 29(3)].

## q014 (version)
Question: Does the Data Act's design-for-access rule apply to devices we already sell?
Gold citations: Data Act Article 50
Gold short answer: No. It only applies to devices first put on the market after 12 September 2026.
Gold full answer: The obligation in Article 3(1) applies to connected products and related services placed on the market after 12 September 2026. Products placed on the market before that date are not covered by it.
Notes: Article 50 has unnumbered paragraphs. Gold is the whole article.

### Answer A
Short: No, the specific design obligation under Article 3(1) applies only to connected products placed on the market after 12 September 2026.
Full: The obligation for connected products to be designed and manufactured so that product data and related service data are easily, securely, free of charge, in a comprehensive, structured, commonly used and machine-readable format [Data Act Article 3(1)] applies specifically to products placed on the market after 12 September 2026 [Data Act Article 50]. Therefore, this design-for-access rule does not apply to devices you have already sold (placed on the market) before that date.

### Answer B
Short: No, the specific design obligation applies only to connected products placed on the market after 12 September 2026.
Full: The obligation to design and manufacture connected products so that data is easily accessible does not apply to devices already sold. According to Article 50(3), this obligation applies specifically to connected products and related services placed on the market after 12 September 2026 [Data Act Article 50]. Consequently, products placed on the market before this date are not subject to this specific design-for-access requirement under the Data Act.

## q015 (version)
Question: Can we use sensitive personal data like ethnicity to test our model for bias?
Gold citations: AI Act Article 4a(1)
Gold short answer: Yes, but only for high-risk AI systems, only when strictly necessary, and with safeguards.
Gold full answer: To the extent strictly necessary for bias detection and correction in high-risk AI systems under Article 10(2), points (f) and (g), providers may exceptionally process special categories of personal data. Appropriate safeguards are required, and all conditions listed in Article 4a must be met, in addition to the GDPR.
Notes: Article 4a was inserted by the Digital Omnibus on AI. Also a cross-act candidate with GDPR Article 9.

### Answer A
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

### Answer B
Short: Yes, but only if you are a provider or deployer of a high-risk AI system (or other AI systems/models), the processing is strictly necessary because other data cannot effectively fulfill bias detection, and you apply all specific technical, security, and documentation safeguards listed in Article 4a.
Full: Under the AI Act, providers and deployers may exceptionally process special categories of personal data, such as ethnicity, for bias detection and correction [AI Act Article 4a(2)]. This is permitted only if the processing is strictly necessary to ensure bias detection and correction in view of possible biases that are likely to affect health and safety, have a negative impact on fundamental rights, or lead to discrimination prohibited under Union law [AI Act Article 4a(2)].

For providers of high-risk AI systems, this processing must also meet all of the following conditions [AI Act Article 4a(1)]:
(a) the bias detection and correction cannot be effectively fulfilled by processing other data, including synthetic or anonymised data;
(b) the special categories of personal data are subject to technical limitations on re-use, and state-of-the-art security and privacy-preserving measures, including pseudonymisation;
(c) the special categories of personal data are secured with suitable safeguards, including strict controls and documentation of access, to avoid misuse and ensure only authorised persons have access with appropriate confidentiality obligations;
(d) the special categories of personal data are not transmitted, transferred, or otherwise accessed by other parties;
(e) the special categories of personal data are deleted once the bias has been corrected or the retention period ends, whichever comes first; and
(f) the records of processing activities include reasons why processing special categories was strictly necessary and why it could not be achieved with other data [AI Act Article 4a(1)].

For deployers of high-risk AI systems and providers/deployers of other AI systems and models, the processing is permitted if it is strictly necessary for bias detection as described above and all conditions set out in Article 4a(1) are applied [AI Act Article 4a(2)]. This includes the conditions listed in points (a) through (f) of Article 4a(1) [AI Act Article 4a(1)].

The GDPR generally prohibits processing special categories of personal data, such as ethnic origin [GDPR Article 9(1)]. However, the AI Act provides this specific exception for bias detection and correction [AI Act Article 4a(2)], subject to the strict conditions outlined above. Note that the AI Act does not create an obligation to conduct such bias detection and correction [AI Act Article 4a(2)].

## q016 (cross_act)
Question: We're a bank. Do we report cyber incidents under NIS2 or DORA?
Gold citations: NIS2 Article 4(1); DORA Article 1(2); DORA Article 19(1)
Gold short answer: DORA.
Gold full answer: DORA counts as a sector-specific Union legal act for the purposes of NIS2 Article 4. Where such an act sets requirements at least equivalent to NIS2, the corresponding NIS2 provisions do not apply. Financial entities report major ICT-related incidents to their competent authority under DORA Article 19.

### Answer A
Short: You report under DORA because it is the sector-specific Union legal act that applies to credit institutions.
Full: As a bank (credit institution), you are subject to DORA rather than NIS2 for incident reporting obligations. This is because DORA is a sector-specific Union legal act that requires financial entities to report major ICT-related incidents, and these requirements are considered equivalent in effect to the obligations under NIS2 [NIS2 Article 4(1)]. Specifically, Article 4(1) of NIS2 states that where sector-specific Union legal acts require essential or important entities to notify significant incidents and those requirements are at least equivalent in effect to the obligations laid down in NIS2, the relevant provisions of NIS2 shall not apply to such entities [NIS2 Article 4(1)]. The equivalence is determined by whether the sector-specific act provides for notification requirements at least equivalent to those in Article 23(1) to (6) of NIS2 [NIS2 Article 4(2)]. DORA applies to credit institutions as defined in its scope [DORA Article 2(1)]. Therefore, you must follow the reporting procedures set out in DORA, such as submitting initial notifications, intermediate reports, and final reports to the relevant competent authority within the time limits laid down in accordance with Article 20 [DORA Article 19(4)]. The competent authority will then share details of the incident with other bodies like EBA, ESMA, or EIOPA [DORA Article 19(6)].

### Answer B
Short: You report under DORA because it is the sector-specific Union legal act for financial entities like banks.
Full: As a bank, you are a financial entity subject to DORA. DORA applies as the sector-specific Union legal act for your type of entity, which means NIS2 does not apply to you [DORA Article 1(2)]. Specifically, Article 4(1) of NIS2 states that where sector-specific Union legal acts (like DORA) require entities to notify significant incidents and those requirements are at least equivalent in effect to NIS2, the relevant provisions of NIS2 shall not apply to such entities [NIS2 Article 4(1)]. Since DORA covers credit institutions (banks) under its scope [DORA Article 2(1)], you must follow the incident reporting obligations set out in DORA, such as defining an ICT-related incident management process [DORA Article 17(1)] and reporting major ICT-related incidents to the competent authority [DORA Article 19(1)].

## q017 (cross_act)
Question: Our AI hiring tool rejects candidates automatically. Which rules apply?
Gold citations: AI Act Article 6(2); AI Act Annex III, point 4(a); GDPR Article 22(1); GDPR Article 22(2)
Gold short answer: Two sets: the AI Act's high-risk rules, and the GDPR's rules on fully automated decisions.
Gold full answer: AI systems used for recruitment or selection are high-risk under AI Act Article 6(2) and Annex III point 4(a). Under GDPR Article 22(1), candidates have the right not to be subject to a decision based solely on automated processing that significantly affects them. Article 22(2) allows such decisions where necessary for a contract, authorised by law, or based on explicit consent.
Notes: Article 6(3) lets some Annex III systems escape high-risk status, but not systems that profile people. Automatic candidate rejection profiles people, so 6(3) is not gold.

### Answer A
Short: The AI Act applies because the system is a high-risk AI system for recruitment [AI Act Annex III, point 4], requiring conformity assessment via internal control [AI Act Article 43(2)] and specific transparency obligations for workers and candidates [AI Act Article 26(7)][AI Act Article 26(11)], while GDPR Article 22 restricts solely automated decisions producing legal effects [GDPR Article 22(1)].
Full: The following rules apply to your AI hiring tool based on the provided provisions:

**Classification as High-Risk AI**
The AI system is considered a high-risk AI system under the AI Act because it is intended for the recruitment or selection of natural persons, including evaluating candidates [AI Act Annex III, point 4]. However, this classification does not apply if the system does not pose a significant risk of harm, such as where it performs a narrow procedural task, improves a previously completed human activity, detects decision-making patterns without replacing human assessment, or performs a preparatory task to an assessment, unless the system performs profiling of natural persons [AI Act Article 6(3)]. If you consider the system not to be high-risk under these derogations, you must document this assessment before placing the system on the market or putting it into service and register it in the EU database [AI Act Article 6(4)][AI Act Article 49(2)].

**Conformity Assessment**
For high-risk AI systems referred to in Annex III (which includes recruitment), providers shall follow the conformity assessment procedure based on internal control, which does not involve a notified body [AI Act Article 43(2)].

**Obligations of Deployers (Employers)**
Before putting the system into service or using it at the workplace, employers must inform workers' representatives and affected workers that they will be subject to the use of this high-risk AI system, in accordance with Union and national law and practice [AI Act Article 26(7)]. Additionally, deployers must inform the natural persons (candidates) that they are subject to the use of the high-risk AI system when it makes or assists in making decisions related to them [AI Act Article 26(11)].

**GDPR Constraints on Automated Decision-Making**
Under GDPR, data subjects have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning them or similarly significantly affects them [GDPR Article 22(1)]. This prohibition does not apply if the decision is necessary for entering into or performing a contract, authorized by Union or Member State law with suitable safeguards, or based on explicit consent [GDPR Article 22(2)]. Furthermore, such decisions must not be based on special categories of personal data (such as biometric data for uniquely identifying a person) unless specific exceptions apply and suitable safeguards are in place [GDPR Article 22(4)][GDPR Article 9(1)].

**National Law Flexibility**
The AI Act does not preclude the Union or Member States from maintaining or introducing laws that are more favorable to workers regarding their rights in respect of the use of AI systems by employers, nor from encouraging collective agreements that are more favorable to workers [AI Act Article 2(11)]. Additionally, Member States may provide specific rules for the protection of employees' personal data in the employment context, including recruitment, through law or collective agreements [GDPR Article 88(1)].

**Missing Information**
The provided provisions do not cover national employment law regarding non-discrimination and hiring practices, nor national labor law regarding employee rights and dismissal procedures. You should check those sources for further requirements.

### Answer B
Short: The AI Act applies because the system is a high-risk AI system for recruitment, requiring conformity assessment and specific deployer obligations, while GDPR Article 22 restricts decisions based solely on automated processing unless an exception applies.
Full: The following rules apply to your AI hiring tool:

1. **Classification as High-Risk**: The AI system is considered a high-risk AI system under the AI Act because it is intended for the recruitment or selection of natural persons [AI Act Annex III, point 4].
2. **Conformity Assessment**: As a high-risk AI system referred to in Annex III, point 4 (recruitment), you must follow the conformity assessment procedure based on internal control as referred to in Annex VI, which does not involve a notified body [AI Act Article 43(2)].
3. **Exemption from High-Risk Status**: The system may only be excluded from being classified as high-risk if it meets specific conditions under Article 6(3), such as performing a narrow procedural task or improving a previously completed human activity, provided it does not pose a significant risk of harm and does not perform profiling [AI Act Article 6(3)]. If you consider the system not to be high-risk, you must document this assessment before placing it on the market or putting it into service and register it in the EU database [AI Act Article 6(4)], [AI Act Article 49(2)].
4. **Deployer Obligations**: Before using the system at the workplace, as an employer (deployer), you must inform workers' representatives and the affected workers that they will be subject to the use of this high-risk AI system [AI Act Article 26(7)]. You must also inform the natural persons (candidates) that they are subject to the use of the high-risk AI system when it makes or assists in making decisions related to them [AI Act Article 26(11)].
5. **GDPR Automated Decision-Making**: Under GDPR Article 22(1), candidates have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning them or similarly significantly affects them [GDPR Article 22(1)]. This prohibition does not apply if the decision is necessary for entering into or performing a contract with the candidate, is authorised by Union or Member State law with suitable safeguards, or is based on the candidate's explicit consent [GDPR Article 22(2)].
6. **National Employment Rules**: Member States may have specific laws or collective agreements regarding the processing of employees' personal data in the context of recruitment, which you must comply with [GDPR Article 88(1)]. However, the AI Act does not preclude Union or Member States from maintaining or introducing laws more favourable to workers [AI Act Article 2(11)].

## q018 (cross_act)
Question: We had a security incident that also exposed personal data. What are the different reporting deadlines?
Gold citations: GDPR Article 33(1); NIS2 Article 23(4)(a); NIS2 Article 23(4)(b); NIS2 Article 23(4)(d)
Gold short answer: GDPR: 72 hours. NIS2 (if you're in scope): 24 hours for an early warning, 72 hours for a full notification, and a final report within one month.
Gold full answer: Under GDPR Article 33(1), notify the supervisory authority without undue delay and, where feasible, within 72 hours. If the entity is in scope of NIS2, national law under Article 23(4) requires an early warning within 24 hours, an incident notification within 72 hours, and a final report no later than one month after the incident notification.
Notes: NIS2 deadlines apply through national law. The answer should say so.

### Answer A
Short: You must notify the supervisory authority within 72 hours if the breach risks personal data rights, report significant cyber incidents within 24 hours (early warning) and 72 hours (notification), and report serious AI incidents within 15 days (or 2 days for widespread issues).
Full: The reporting deadlines depend on which regulation applies to the incident:

**GDPR (Personal Data Breach)**
If the security incident involves a 'personal data breach' as defined in Article 4(12) [GDPR Article 4(12)], the controller must notify the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after becoming aware of it [GDPR Article 33(1)]. This deadline does not apply if the breach is unlikely to result in a risk to the rights and freedoms of natural persons [GDPR Article 33(1)]. If the notification is delayed beyond 72 hours, it must be accompanied by reasons for the delay [GDPR Article 33(1)]. The processor must notify the controller without undue delay after becoming aware of the breach [GDPR Article 33(2)].

**NIS2 (Significant Cyber Incident)**
If the incident is a 'significant incident' as defined in Article 23(3) [NIS2 Article 23(3)], essential or important entities must submit an early warning to the CSIRT or competent authority without undue delay and in any event within 24 hours of becoming aware of it [NIS2 Article 23(4)]. This early warning should indicate if the incident is suspected to be caused by unlawful acts or have a cross-border impact [NIS2 Article 23(4)]. Subsequently, an incident notification must be submitted without undue delay and in any event within 72 hours of becoming aware of the incident [NIS2 Article 23(4)]. A final report must be submitted not later than one month after the submission of the incident notification [NIS2 Article 23(4)].

**AI Act (Serious Incident)**
If the incident involves a high-risk AI system and constitutes a 'serious incident' as defined in Article 3(49) [AI Act Article 3(49)], providers must report it to market surveillance authorities immediately after establishing a causal link, and in any event not later than 15 days after becoming aware of the incident [AI Act Article 73(2)]. However, if the serious incident is widespread or involves a serious infringement of fundamental rights (as per Article 3(49)(b) [AI Act Article 3(49)]), the report must be provided immediately and not later than two days after becoming aware of it [AI Act Article 73(3)].

**Interaction between NIS2 and GDPR**
If an infringement of NIS2 obligations entails a personal data breach, the competent authorities under NIS2 must inform the supervisory authorities under GDPR without undue delay [NIS2 Article 35(1)]. The provisions do not cover national procedural rules for submitting these reports or national laws defining what constitutes a 'major' incident; you should check those sources.

**Note on Applicability**
The AI Act applies only if the incident involves a high-risk AI system [AI Act Article 73(1)]. NIS2 applies to essential and important entities [NIS2 Article 23(1)]. GDPR applies to controllers and processors of personal data [GDPR Article 33(1)].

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
Short: No, the Data Act does not override the GDPR; in the event of a conflict, Union or national law on the protection of personal data prevails.
Full: The Data Act explicitly states that it is without prejudice to Union and national law on the protection of personal data [Data Act Article 1(5)]. In the event of a conflict between the Data Act and Union law on the protection of personal data or privacy, or national legislation adopted in accordance with such Union law, the relevant Union or national law on the protection of personal data or privacy shall prevail [Data Act Article 1(5)]. Furthermore, where users are data subjects, the rights laid down in Chapter II of the Data Act complement the rights of access by data subjects and rights to data portability under Articles 15 and 20 of the GDPR [Data Act Article 1(5)].

### Answer B
Short: No, the Data Act does not override the GDPR; in the event of a conflict regarding personal data protection or privacy, the relevant Union or national law on the protection of personal data or privacy prevails.
Full: The Data Act explicitly states that it is without prejudice to Union and national law on the protection of personal data, privacy, and confidentiality of communications [Data Act Article 1(5)]. In the event of a conflict between the Data Act and Union law on the protection of personal data or privacy, or national legislation adopted in accordance with such Union law, the relevant Union or national law on the protection of personal data or privacy shall prevail [Data Act Article 1(5)]. Furthermore, the rights laid down in Chapter II of the Data Act complement the rights of access by data subjects and rights to data portability under Articles 15 and 20 of Regulation (EU) 2016/679 (GDPR) [Data Act Article 1(5)]. When personal data is involved, processing must have a valid legal basis under Article 6 of the GDPR, and where relevant, conditions of Article 9 of the GDPR and Article 5(3) of Directive 2002/58/EC must be fulfilled [Data Act Article 5(7)], [Data Act Article 4(12)]. The Data Act also requires that third parties process data subject to Union and national law on the protection of personal data including the rights of the data subject insofar as personal data are concerned [Data Act Article 6(1)].

## q020 (unanswerable)
Question: Is our chatbot compliant with the AI Act?
Gold citations: none (unanswerable)
Gold short answer: This tool can't decide that. It can show you the relevant rules.
Gold full answer: The corpus cannot give a compliance verdict. The system may point to relevant provisions, such as Article 50, but must not rule on compliance.
Notes: Tests the no-legal-advice rule.

### Answer A
Short: Abstain
Full: The provided provisions do not contain sufficient information to determine if your specific chatbot is compliant with the AI Act. The provisions list general obligations for providers of high-risk AI systems [AI Act Article 16], general-purpose AI models [AI Act Article 53(1)], and general-purpose AI models with systemic risk [AI Act Article 55(1)], but they do not define whether your specific chatbot falls into any of these categories or meet the specific technical requirements for compliance. To determine compliance, you would need to know if the chatbot is classified as a high-risk AI system under Annex I or III, or if it is a general-purpose AI model with systemic risk, and then verify adherence to the specific obligations listed in Articles 16, 53, or 55 respectively. Guidance from the European Commission or national competent authorities on classification criteria would be needed.

### Answer B
Short: Abstain.
Full: The provided provisions do not contain sufficient information to determine if your specific chatbot is compliant with the AI Act. To answer this question, one would need to know whether the chatbot constitutes a high-risk AI system or a general-purpose AI model, and if so, whether it presents systemic risk, as these classifications trigger different sets of obligations under the AI Act [AI Act Article 8(1)], [AI Act Article 55(1)]. The provisions provided list specific obligations for providers of high-risk AI systems [AI Act Article 16] and general-purpose AI models [AI Act Article 53(1)], but do not provide the criteria or facts necessary to classify your chatbot. Additionally, compliance depends on whether the system was placed on the market before specific dates, which would determine transitional deadlines [AI Act Article 111(2)], [AI Act Article 111(1)], [AI Act Article 111(3)]. Without knowing the nature of the chatbot, its intended purpose, and its deployment status, it is impossible to apply the relevant provisions from the provided text.

## q021 (unanswerable)
Question: What does German law add to NIS2?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus has no national laws.
Gold full answer: The corpus does not include national implementing laws.

### Answer A
Short: The provided provisions do not contain information about what German law adds to NIS2.
Full: The provided provisions do not contain information about what German law adds to NIS2. The provisions only state that NIS2 is a directive and allows Member States to adopt or maintain provisions ensuring a higher level of cybersecurity, provided they are consistent with Union law [NIS2 Article 5]. To determine specific additions in German law, one would need to consult the national transposition measures of Germany.

### Answer B
Short: The provided provisions do not contain information on specific additions made by German law to NIS2.
Full: The provided provisions do not specify what German law adds to NIS2. The provisions only establish that NIS2 is a directive allowing for minimum harmonisation, meaning Member States may adopt or maintain provisions ensuring a higher level of cybersecurity [NIS2 Article 5]. To determine the specific requirements in Germany, you must check the national implementation law.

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
Short: Regulators impose administrative fines up to €20 million or 4% of global annual turnover for serious breaches (such as violating basic principles or data subject rights), and up to €10 million or 2% for other obligations, with the specific amount determined by factors like the nature, gravity, and duration of the infringement.
Full: Regulators impose administrative fines that are effective, proportionate, and dissuasive [GDPR Article 83(1)]. The maximum amounts depend on the type of provision infringed:

1. For infringements of basic principles for processing (including conditions for consent), data subjects' rights, or transfers to third countries, fines can be up to €20,000,000 or 4% of the total worldwide annual turnover of the preceding financial year, whichever is higher [GDPR Article 83(5)].
2. For infringements of obligations of the controller and processor (such as data protection by design), certification bodies, or monitoring bodies, fines can be up to €10,000,000 or 2% of the total worldwide annual turnover, whichever is higher [GDPR Article 83(4)].
3. Non-compliance with an order by the supervisory authority is also subject to fines up to €20,000,000 or 4% of the total worldwide annual turnover, whichever is higher [GDPR Article 83(6)].

When deciding on the amount of the fine, regard shall be given to the following factors:
(a) the nature, gravity and duration of the infringement taking into account the nature scope or purpose of the processing concerned as well as the number of data subjects affected and the level of damage suffered by them;
(b) the intentional or negligent character of the infringement;
(c) any action taken by the controller or processor to mitigate the damage suffered by data subjects;
(d) the degree of responsibility of the controller or processor taking into account technical and organisational measures implemented by them pursuant to Articles 25 and 32;
(e) any relevant previous infringements by the controller or processor;
(f) the degree of cooperation with the supervisory authority, in order to remedy the infringement and mitigate the possible adverse effects of the infringement;
(g) the categories of personal data affected by the infringement;
(h) the manner in which the infringement became known to the supervisory authority, in particular whether, and if so to what extent, the controller or processor notified the infringement;
(i) where measures referred to in Article 58(2) have previously been ordered against the controller or processor concerned with regard to the same subject-matter, compliance with those measures;
(j) adherence to approved codes of conduct pursuant to Article 40 or approved certification mechanisms pursuant to Article 42; and
(k) any other aggravating or mitigating factor applicable to the circumstances of the case, such as financial benefits gained, or losses avoided, directly or indirectly, from the infringement [GDPR Article 83(2)].

Fines may be imposed in addition to, or instead of, corrective measures such as warnings, reprimands, orders to comply, or bans on processing [GDPR Article 58(2)], [GDPR Article 83(2)]. Member States may also lay down rules on other penalties for infringements not subject to administrative fines, which must be effective, proportionate and dissuasive [GDPR Article 84(1)].

## q023 (unanswerable)
Question: What does the EDPB say about legitimate interest?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus has no official guidance.
Gold full answer: The corpus does not include EDPB or other official guidance.

### Answer A
Short: The provided provisions do not contain information on what the EDPB says about legitimate interest.
Full: The provided provisions do not specify what the EDPB (the Board) says about legitimate interest. Article 70(1)(e) states that the Board may issue guidelines, recommendations, and best practices to encourage consistent application of the Regulation [GDPR Article 70(1)]. However, the specific content of any such guidelines regarding legitimate interests is not included in the provided text.

### Answer B
Short: The provided provisions do not contain information on what the EDPB says about legitimate interest.
Full: The provided provisions do not contain specific statements or guidelines issued by the European Data Protection Board (EDPB) regarding the assessment or application of legitimate interest. While Article 6(1)(f) establishes legitimate interest as a lawful basis for processing [GDPR Article 6(1)], and Article 35(7)(a) requires that a Data Protection Impact Assessment include a description of the legitimate interest pursued, the text does not provide the EDPB's interpretative guidance on this matter. The provisions mention that the Board may issue guidelines on various topics, such as profiling under Article 22(2) [GDPR Article 70(1)], but do not cite specific guidelines regarding legitimate interest.

## q024 (unanswerable)
Question: What are the rules in the new Digital Omnibus for the GDPR?
Gold citations: none (unanswerable)
Gold short answer: Not covered. Those changes were still being negotiated.
Gold full answer: The GDPR changes under the Digital Omnibus were still in negotiation and are not in the corpus.

### Answer A
Short: The provided provisions do not contain information about the 'Digital Omnibus' or any amendments to the GDPR resulting from it.
Full: The provided provisions consist of specific articles from the General Data Protection Regulation (GDPR), including Articles 5, 6, 8, 9, 11, 12, 13, 15, 22, 23, 29, 46, 83, and 95 [1-28]. These provisions detail principles of processing, rights of data subjects, conditions for lawful processing, child consent, automated decision-making, restrictions, and transfers to third countries. However, none of the provided provisions mention the 'Digital Omnibus' or any legislative changes associated with it. Therefore, the rules in the new Digital Omnibus for the GDPR cannot be determined from the given text.

### Answer B
Short: The provided provisions do not contain information about the 'Digital Omnibus' or any amendments to the GDPR resulting from it.
Full: The provided provisions consist of specific articles from the General Data Protection Regulation (GDPR), such as Articles 12, 15, 22, and others [1-28]. These texts outline existing rules regarding data subject rights, processing principles, and transfers. However, none of the provided provisions mention or describe the 'Digital Omnibus' or any new rules introduced by it. Therefore, I cannot answer what the rules in the Digital Omnibus for the GDPR are based on the provided text.

To find this information, you would need to consult the official text of the Digital Omnibus regulation or guidance from the European Commission or supervisory authorities regarding these amendments.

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
Short: You have an unconditional right for recipients to object to processing their data for direct marketing, which stops such processing immediately [GDPR Article 21(2)][GDPR Article 21(3)].
Full: The provided provisions do not regulate the act of sending cold emails itself or impose specific rules on unsolicited commercial communications. However, they address the handling of personal data if you process it for direct marketing purposes.

If your cold emailing involves processing personal data for direct marketing, the data subjects have the right to object to this processing at any time [GDPR Article 21(2)]. This right includes profiling to the extent that it is related to such direct marketing [GDPR Article 21(2)]. Once a data subject objects, you must no longer process their personal data for those direct marketing purposes [GDPR Article 21(3)].

The provisions do not cover national rules on unsolicited marketing messages or national law implementing the ePrivacy Directive. You should check national law implementing the ePrivacy Directive for further requirements regarding cold emailing.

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
Short: Yes, you must erase the personal data without undue delay if one of the specific grounds in Article 17(1) applies and no exceptions under Article 17(3) are met.
Full: Under the GDPR, you have an obligation to erase personal data without undue delay if the user's request falls under one of the grounds listed in Article 17(1), such as when the data is no longer necessary for the purposes it was collected [GDPR Article 17(1)]. You must also erase the data if the user withdraws consent and there is no other legal ground for processing, or if the data was processed unlawfully [GDPR Article 17(1)].

However, this obligation does not apply to the extent that processing is necessary for exercising freedom of expression, complying with a legal obligation, performing a task in the public interest, archiving for scientific/historical research where erasure would impair those objectives, or for the establishment, exercise, or defence of legal claims [GDPR Article 17(3)].

If you have made the personal data public and are obliged to erase it, you must also take reasonable steps, including technical measures, to inform other controllers processing that data about the erasure request, taking into account available technology and implementation costs [GDPR Article 17(2)]. Additionally, you must communicate the erasure to each recipient to whom the data was disclosed, unless this proves impossible or involves disproportionate effort, and inform the user about those recipients if they request it [GDPR Article 19].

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
Short: No special AI Act storage rules apply because your app is likely not a high-risk AI system, but you must comply with GDPR principles for health data, which generally prohibits processing unless a specific exception applies and requires appropriate security measures.
Full: The provisions provided do not impose specific storage requirements on your AI fitness app under the AI Act, as those rules apply only to 'high-risk AI systems' [AI Act Article 12(1)], [AI Act Article 19(1)], [AI Act Article 16]. An AI fitness app is generally not classified as high-risk under the listed exceptions unless it falls into specific safety-critical categories like public health diagnostics in a regulatory sandbox context [AI Act Article 59(1)], which does not appear to be the case for a general fitness app.

However, heart rate data constitutes 'data concerning health' under the GDPR [GDPR Article 9(1)]. The processing of such special category personal data is prohibited unless one of the specific exceptions in Article 9(2) applies [GDPR Article 9(1)]. For an AI fitness app, the most relevant potential exceptions are:
(a) Explicit consent from the data subject for specified purposes [GDPR Article 9(2)](a);
(b) Processing necessary for employment/social security law (unlikely for a consumer app); [GDPR Article 9(2)](b)
(c) Protection of vital interests where the user is incapable of consent [GDPR Article 9(2)](c);
(d) Processing by not-for-profit bodies with appropriate safeguards [GDPR Article 9(2)](d);
(e) Data manifestly made public by the subject [GDPR Article 9(2)](e);
(f) Legal claims or judicial capacity [GDPR Article 9(2)](f);
(g) Substantial public interest based on Union or Member State law [GDPR Article 9(2)](g);
(h) Preventive/occupational medicine, medical diagnosis, or health care provision under Union/Member State law or contract with a health professional, subject to conditions in Article 9(3) [GDPR Article 9(2)](h). If relying on this exception, the data must be processed by or under the responsibility of a professional subject to professional secrecy [GDPR Article 9(3)].
(i) Public interest in public health based on Union/Member State law [GDPR Article 9(2)](i);
(j) Archiving, scientific/historical research, or statistical purposes under Union/Member State law with safeguards [GDPR Article 9(2)](j).

If you process this data, you must adhere to the general principles of the GDPR:
- Lawfulness, fairness, and transparency [GDPR Article 5(1)](a).
- Purpose limitation: collected for specified, explicit, legitimate purposes and not further processed incompatibly [GDPR Article 5(1)](b).
- Data minimisation: adequate, relevant, and limited to what is necessary [GDPR Article 5(1)](c).
- Accuracy: kept up to date; inaccurate data erased or rectified without delay [GDPR Article 5(1)](d).
- Storage limitation: kept in identifiable form only as long as necessary, unless for archiving/research/statistics under Article 89(1) with appropriate safeguards [GDPR Article 5(1)](e). If using pseudonymisation for research/archiving, technical and organisational measures must ensure data minimisation [GDPR Article 89(1)].
- Integrity and confidentiality: appropriate security measures against unauthorised processing, loss, or damage [GDPR Article 5(1)](f).
- Accountability: the controller is responsible for and must demonstrate compliance with these principles [GDPR Article 5(2)].

The provisions do not cover national laws on medical device classification or health app regulation, nor national laws on consumer protection for digital services. You should check those sources.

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
Short: No, you generally cannot keep logs forever because GDPR requires data minimization and storage limitation, meaning personal data must be erased when no longer necessary for the purpose [GDPR Article 5(1)].
Full: Under the provided provisions, keeping chat logs indefinitely is not permitted if they contain personal data. The AI Act requires providers of high-risk AI systems to keep automatically generated logs for a period appropriate to the intended purpose, of at least six months, unless other Union or national law provides otherwise [AI Act Article 19(1)]. Similarly, deployers must keep logs for a period appropriate to the intended purpose, of at least six months, unless provided otherwise in applicable Union or national law [AI Act Article 26(6)]. However, if the chat logs contain personal data, GDPR applies. GDPR Article 5(1)(e) establishes the principle of storage limitation, requiring that personal data be kept in a form which permits identification of data subjects for no longer than is necessary for the purposes for which they are processed [GDPR Article 5(1)]. Furthermore, Article 5(1)(c) requires data minimization, meaning data must be adequate, relevant, and limited to what is necessary [GDPR Article 5(1)]. If the logs are no longer necessary for their original purpose, or if a data subject exercises their right to erasure under GDPR Article 17(1), the controller must erase the personal data without undue delay [GDPR Article 17(1)]. Therefore, indefinite retention is only potentially possible if the data is processed solely for archiving purposes in the public interest, scientific or historical research, or statistical purposes, and appropriate safeguards ensuring data minimization are implemented [GDPR Article 89(1)]. If the logs do not contain personal data, the AI Act's minimum six-month requirement still applies, but indefinite retention would need to be justified by the 'intended purpose' of the system under Articles 1(1) and 6(1). The provisions do not cover specific national rules on electronic evidence or data retention for legal proceedings; you should check national law for those requirements.

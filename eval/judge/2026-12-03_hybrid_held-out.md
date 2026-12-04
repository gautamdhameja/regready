# Blind scoring sheet

## h001 (lookup)
Question: We're an investment firm. When we restore from backups, can we restore onto the same systems the data came from?
Gold citations: DORA Article 12(3)
Gold short answer: No. When you restore backup data using your own systems, the systems must be physically and logically separate from the source system.
Gold full answer: When restoring backup data using own systems, financial entities shall use ICT systems that are physically and logically segregated from the source ICT system. Those ICT systems shall be securely protected from any unauthorised access or ICT corruption and allow for the timely restoration of services making use of data and system backups as necessary.
Notes: DORA question that is not about incident reporting. The user does not name DORA. The rule applies only when restoring with the entity's own systems.

### Answer A
Short: No, you cannot restore backup data onto the same systems it came from; you must use ICT systems that are physically and logically segregated from the source system.
Full: Under DORA, financial entities, which include investment firms [DORA Article 2(1)], must follow specific rules when restoring backup data. When restoring backup data using own systems, financial entities shall use ICT systems that are physically and logically segregated from the source ICT system [DORA Article 12(3)]. This segregation is required to ensure that the ICT systems are securely protected from any unauthorised access or ICT corruption and allow for the timely restoration of services [DORA Article 12(3)]. Therefore, restoring directly onto the same systems from which the data was backed up is not permitted under Article 12(3) of DORA [DORA Article 12(3)].

### Answer B
Short: No, you cannot restore onto the same systems from which the data came; you must use ICT systems that are physically and logically segregated from the source ICT system.
Full: Yes, DORA applies to your investment firm because Article 2(1), point (e) includes investment firms within the scope of the Regulation as financial entities [DORA Article 2(1)][DORA Article 2(2)].

When restoring backup data using own systems, you shall use ICT systems that are physically and logically segregated from the source ICT system [DORA Article 12(3)]. The segregated ICT systems must be securely protected from any unauthorised access or ICT corruption and allow for the timely restoration of services making use of data and system backups as necessary [DORA Article 12(3)].

## h002 (lookup)
Question: A user emailed asking for a copy of all the personal data we hold on them. How long do we have to respond?
Gold citations: GDPR Article 12(3)
Gold short answer: One month from receiving the request, extendable by two more months for complex or numerous requests if you tell the user within the first month.
Gold full answer: The controller shall provide information on action taken on the request without undue delay and in any event within one month of receipt of the request. That period may be extended by two further months where necessary, taking into account the complexity and number of the requests. The controller shall inform the data subject of any such extension within one month of receipt of the request, together with the reasons for the delay. Where the request is made by electronic means, the information shall be provided by electronic means where possible, unless the data subject requests otherwise.
Notes: Tests that the answer finds the general deadline in Article 12(3), not only the right of access in Article 15.

### Answer A
Short: You must respond within one month of receipt, which may be extended by two further months if the request is complex or numerous, provided you inform the user of the extension and its reasons within the first month.
Full: Under the GDPR, you must provide the copy of the personal data without undue delay and in any event within one month of receipt of the request [GDPR Article 12(3)]. This period may be extended by two further months where necessary, taking into account the complexity and number of the requests, provided that you inform the data subject of any such extension within one month of receipt of the request, together with the reasons for the delay [GDPR Article 12(3)]. If you do not take action on the request, you must inform the data subject without delay and at the latest within one month of receipt of the request of the reasons for not taking action and on the possibility of lodging a complaint with a supervisory authority and seeking a judicial remedy [GDPR Article 12(4)]. Additionally, where the data subject makes the request by electronic means, and unless otherwise requested by the data subject, the information shall be provided in a commonly used electronic form [GDPR Article 15(3)].

### Answer B
Short: You must respond within one month of receiving the request, which may be extended by two further months if the request is complex or if there are multiple requests, provided you inform the user of the extension and its reasons within the first month.
Full: Under the GDPR, you must provide the requested information and copy of personal data without undue delay and in any event within one month of receipt of the request [GDPR Article 12(3)]. This period may be extended by two further months where necessary, taking into account the complexity and number of the requests [GDPR Article 12(3)]. If such an extension is needed, you must inform the data subject of the extension within one month of receipt of the request, together with the reasons for the delay [GDPR Article 12(3)]. Where the data subject makes the request by electronic means, the information shall be provided by electronic means where possible, unless otherwise requested by the data subject [GDPR Article 12(3)]. If you do not take action on the request, you must inform the data subject without delay and at the latest within one month of receipt of the request of the reasons for not taking action and on the possibility of lodging a complaint with a supervisory authority and seeking a judicial remedy [GDPR Article 12(4)].

## h003 (lookup)
Question: Our security lead says our executives now personally have to do cybersecurity training and can be held responsible for security failures. Is that true?
Gold citations: NIS2 Article 20(1); NIS2 Article 20(2)
Gold short answer: Yes, for essential and important entities: management must approve and oversee the security measures, can be held liable for infringements, and must follow training.
Gold full answer: Member States shall ensure that the management bodies of essential and important entities approve the cybersecurity risk-management measures taken to comply with Article 21, oversee their implementation and can be held liable for infringements of that Article. This is without prejudice to national liability rules for public institutions, public servants and elected or appointed officials. Member States shall also ensure that members of the management bodies are required to follow training, and shall encourage entities to offer similar training to employees regularly, so that they gain sufficient knowledge and skills to identify risks and assess cybersecurity risk-management practices and their impact on the services provided.
Notes: NIS2 is a directive. The obligations reach entities through national law, which is not in the corpus. Applies only to essential and important entities.

### Answer A
Short: Yes, if you are an essential or important entity under NIS2, management members must undergo cybersecurity training and can be held liable for infringements of cybersecurity risk-management measures; if you are a financial entity under DORA, senior management must receive digital operational resilience training commensurate to their functions.
Full: Whether your executives must undergo training and face liability depends on whether your organization is classified as an 'essential or important entity' under the NIS2 Directive or a 'financial entity' under DORA.

If you are an essential or important entity under NIS2, the following applies:
- **Training:** Member States must ensure that members of the management bodies are required to follow training to gain sufficient knowledge and skills to identify risks and assess cybersecurity risk-management practices [NIS2 Article 20]. This obligation is implemented through national law [NIS2 Article 20(1)].
- **Liability:** Member States must ensure that management bodies can be held liable for infringements by the entity of the cybersecurity risk-management measures provided for in Article 21 [NIS2 Article 20]. This liability applies without prejudice to national law regarding public institutions or officials [NIS2 Article 20].

If you are a financial entity under DORA, the following applies:
- **Training:** Financial entities must develop ICT security awareness programmes and digital operational resilience training as compulsory modules applicable to all employees and senior management staff, with complexity commensurate to their functions [DORA Article 13]. The management body is responsible for allocating appropriate budget for these training schemes [DORA Article 5(2)].
- **Liability:** While DORA assigns ultimate responsibility for managing ICT risk and approving the ICT risk management framework to the management body [DORA Article 5(2)], the specific provision regarding personal liability for infringements of security measures is explicitly detailed in NIS2 Article 20(1) [NIS2 Article 20].

If your organization falls under neither category, these specific provisions do not apply.

### Answer B
Short: Yes, for essential and important entities under NIS2 or financial entities under DORA, executives must undergo cybersecurity training and can be held liable for security failures.
Full: The statement is true for specific types of organizations subject to either the NIS2 Directive or the DORA Regulation.

Under NIS2, members of the management bodies of essential and important entities are required to follow training to gain sufficient knowledge and skills to identify risks and assess cybersecurity risk-management practices [NIS2 Article 20(2)]. Member States must ensure that these management bodies can be held liable for infringements by the entities regarding the cybersecurity risk-management measures they are required to take [NIS2 Article 20(1)]. This liability applies without prejudice to national law rules regarding public institutions or officials [NIS2 Article 20].

Under DORA, financial entities must develop ICT security awareness programmes and digital operational resilience training as compulsory modules applicable to all employees and senior management staff [DORA Article 13(6)]. The management body of a financial entity bears the ultimate responsibility for managing the entity's ICT risk [DORA Article 5(2)]. Additionally, the management body is responsible for overseeing the implementation of the ICT risk management framework [DORA Article 5(2)].

## h004 (lookup)
Question: Users of our connected fitness device can request their data. Do we also have to hand over the health scores our proprietary algorithm computes from the sensor readings?
Gold citations: Data Act Recital 15
Gold short answer: No, unless you agree otherwise with the user. Insights inferred or derived with proprietary, complex algorithms are outside the access obligation; raw and pre-processed sensor data are in scope.
Gold full answer: Data that are not substantially modified, meaning raw data and data pre-processed to make them understandable and usable, fall within the scope of the Regulation, together with relevant metadata. By contrast, information inferred or derived from such data, which is the outcome of additional investments into assigning values or insights from the data, in particular by means of proprietary, complex algorithms, should not be considered to fall within the scope and should not be subject to the data holder's obligation to make it available to a user or a data recipient, unless otherwise agreed between the user and the data holder.
Notes: Recital question. The answer is stated in Data Act Recital 15 itself, not in an article. Health data may also raise GDPR questions, which are out of scope here.

### Answer A
Short: No, you do not have to hand over health scores computed by your proprietary algorithm because they are considered inferred or derived data resulting from complex algorithms and are explicitly excluded from the scope of the Data Act's access obligations.
Full: Under the Data Act, you are not required to provide the health scores computed by your proprietary algorithm. Recital 15 of the Data Act clarifies that the obligation to make data available does not extend to information inferred or derived from raw sensor data through additional investments in assigning values or insights, particularly when using proprietary, complex algorithms [Data Act Recital 15]. The recital explicitly states that such derived data should not be considered to fall within the scope of the Regulation and consequently should not be subject to the obligation of a data holder to make it available to a user or a data recipient, unless otherwise agreed between the user and the data holder [Data Act Recital 15]. Health scores generated by proprietary algorithms from sensor readings fit this description of derived insights rather than raw or pre-processed data [Data Act Recital 15].

### Answer B
Short: No, you do not have to hand over health scores computed by your proprietary algorithm, because these are considered inferred information derived using complex algorithms and are explicitly excluded from the scope of the Data Act's data sharing obligations.
Full: Under the Data Act, you are not required to make available data that is inferred or derived from raw sensor readings through additional investments in assigning values or insights, particularly by means of proprietary, complex algorithms [Data Act Recital 15]. The health scores computed by your proprietary algorithm fall into this category of 'information inferred or derived' and are therefore not subject to the obligation to make data available to a user or third party, unless you have agreed otherwise with the user [Data Act Recital 15]. The Data Act only requires making available data in raw form (source or primary data) and pre-processed data necessary for usability, such as metadata, but explicitly excludes outcomes of proprietary algorithmic processing like sensor fusion or derived insights [Data Act Recital 15].

## h005 (lookup)
Question: We use a high-risk AI system from a vendor. How long do we have to keep the logs it generates?
Gold citations: AI Act Article 26(6)
Gold short answer: At least six months, for the logs under your control, unless other EU or national law, in particular data protection law, says otherwise.
Gold full answer: Deployers of high-risk AI systems shall keep the logs automatically generated by the system, to the extent such logs are under their control, for a period appropriate to the intended purpose of the system, of at least six months, unless provided otherwise in applicable Union or national law, in particular Union law on the protection of personal data. Deployers that are financial institutions subject to internal governance requirements under Union financial services law shall maintain the logs as part of the documentation kept under that law.
Notes: Tests the deployer duty, not the provider's record-keeping duty in Article 12. Keeps the 'under their control' and financial institution conditions.

### Answer A
Short: You must keep the logs for at least six months, unless applicable Union or national law provides otherwise.
Full: As a deployer of a high-risk AI system, your obligation to retain logs is defined in Article 26(6) of the AI Act [AI Act Article 26(6)]. You are required to keep the logs automatically generated by the high-risk AI system for a period appropriate to its intended purpose, which must be at least six months [AI Act Article 26(6)]. This retention period applies only to the extent that such logs are under your control [AI Act Article 26(6)]. However, this requirement is subject to applicable Union or national law; if other laws provide different rules, particularly regarding the protection of personal data, those rules take precedence [AI Act Article 26(6)]. If you are a financial institution subject to Union financial services law requirements regarding internal governance, you must maintain these logs as part of the documentation kept under that relevant financial services law [AI Act Article 26(6)].

### Answer B
Short: At least six months, unless applicable Union or national law provides otherwise.
Full: As a deployer of a high-risk AI system, you are required to keep the logs automatically generated by that system for a period appropriate to its intended purpose, which must be at least six months [AI Act Article 26(6)]. This obligation applies only to the extent that such logs are under your control [AI Act Article 26(6)]. However, this minimum retention period is subject to applicable Union or national law; if other laws provide different requirements, those shall apply instead [AI Act Article 26(6)]. For instance, if you are a financial institution subject to Union financial services law regarding internal governance, arrangements, or processes, you must maintain these logs as part of the documentation required under that relevant financial services law [AI Act Article 26(6)].

## h006 (definition)
Question: Under the EU network security rules, what is a 'near miss', and how is it different from an incident?
Gold citations: NIS2 Article 6(5); NIS2 Article 6(6)
Gold short answer: A near miss is an event that could have compromised data or services but was prevented or did not happen; an incident is one that actually compromised them.
Gold full answer: A 'near miss' is an event that could have compromised the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems, but that was successfully prevented from materialising or that did not materialise. An 'incident' is an event compromising the availability, authenticity, integrity or confidentiality of such data or services.
Notes: NIS2 Article 6 uses numbered definitions, cited as paragraphs.

### Answer A
Short: A 'near miss' is an event that could have compromised data or services but was successfully prevented from materialising [NIS2 Article 6(5)], whereas an 'incident' is an event that has actually compromised the availability, authenticity, integrity or confidentiality of data or services [NIS2 Article 6(6)].
Full: Under NIS2, a 'near miss' is defined as an event that could have compromised the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems, but that was successfully prevented from materialising or that did not materialise [NIS2 Article 6(5)].

In contrast, an 'incident' is defined as an event compromising the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems [NIS2 Article 6(6)].

The key difference is that a near miss did not result in actual compromise because it was prevented or did not materialise, whereas an incident involves an actual compromise of data or services.

### Answer B
Short: A 'near miss' is an event that could have compromised data or services but was successfully prevented from materialising, whereas an 'incident' is an event that has actually compromised the availability, authenticity, integrity or confidentiality of data or services.
Full: Under NIS2, a 'near miss' is defined as an event that could have compromised the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems, but that was successfully prevented from materialising or that did not materialise [NIS2 Article 6(5)].

In contrast, an 'incident' is defined as an event compromising the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems [NIS2 Article 6(6)].

The key difference is that a near miss did not result in actual compromise because it was prevented or did not materialise, whereas an incident involves an actual compromise of data or services.

## h007 (definition)
Question: We're a payments company. Our hardware vendor only supports us by pushing firmware updates. Does that count as an 'ICT service' under the financial sector resilience rules?
Gold citations: DORA Article 3(21)
Gold short answer: Yes. ICT services include hardware services where the hardware provider gives technical support through software or firmware updates.
Gold full answer: 'ICT services' means digital and data services provided through ICT systems to one or more internal or external users on an ongoing basis, including hardware as a service and hardware services which includes the provision of technical support via software or firmware updates by the hardware provider, excluding traditional analogue telephone services.
Notes: Tests the exact inclusion of firmware update support and the analogue telephone exclusion. DORA Article 3 uses numbered definitions, cited as paragraphs.

### Answer A
Short: Yes, providing technical support via firmware updates counts as an 'ICT service' under DORA.
Full: Yes, your hardware vendor's provision of technical support via firmware updates qualifies as an 'ICT service' under the Digital Operational Resilience Act (DORA). 

According to Article 3(21) of DORA, 'ICT services' are defined as digital and data services provided through ICT systems to one or more internal or external users on an ongoing basis, which explicitly includes hardware services that encompass the provision of technical support via software or firmware updates by the hardware provider [DORA Article 3(21)]. Furthermore, Recital 35 clarifies that this definition is broad and intended to address risk from all types of ICT services, excluding only traditional analogue telephone services [DORA Recital 35].

### Answer B
Short: Yes, it counts as an ICT service because DORA explicitly includes hardware services that involve technical support via firmware updates.
Full: Yes, the firmware updates provided by your hardware vendor count as an 'ICT service' under the Digital Operational Resilience Act (DORA). 

According to Article 3(21) of DORA, 'ICT services' are defined broadly to include digital and data services provided through ICT systems on an ongoing basis [DORA Article 3(21)]. This definition explicitly includes 'hardware services which includes the provision of technical support via software or firmware updates by the hardware provider' [DORA Article 3(21)]. Furthermore, Recital 35 clarifies that the definition should be understood in a broad manner to encompass various types of ICT services, excluding only traditional analogue telephone services [DORA Recital 35]. Since your vendor provides ongoing technical support via firmware updates, this falls squarely within the defined scope of ICT services under DORA.

## h008 (definition)
Question: What counts as a 'serious incident' for an AI system?
Gold citations: AI Act Article 3(49)
Gold short answer: An incident or malfunction that directly or indirectly leads to death or serious harm to health, serious and irreversible disruption of critical infrastructure, a breach of EU fundamental rights obligations, or serious harm to property or the environment.
Gold full answer: 'Serious incident' means an incident or malfunctioning of an AI system that directly or indirectly leads to any of the following: (a) the death of a person, or serious harm to a person's health; (b) a serious and irreversible disruption of the management or operation of critical infrastructure; (c) the infringement of obligations under Union law intended to protect fundamental rights; (d) serious harm to property or the environment.
Notes: Vague question with no act named. The answer must list all four outcomes. Do not confuse with the NIS2 or DORA incident definitions.

### Answer A
Short: A 'serious incident' is an incident or malfunctioning of an AI system that directly or indirectly leads to death or serious health harm, serious and irreversible disruption of critical infrastructure, infringement of fundamental rights obligations, or serious harm to property or the environment.
Full: Under the AI Act, a 'serious incident' is defined as an incident or malfunctioning of an AI system that directly or indirectly leads to any of the following outcomes [AI Act Article 3(49)]:

1. The death of a person, or serious harm to a person's health [AI Act Article 3(49)](a).
2. A serious and irreversible disruption of the management or operation of critical infrastructure [AI Act Article 3(49)](b).
3. The infringement of obligations under Union law intended to protect fundamental rights [AI Act Article 3(49)](c).
4. Serious harm to property or the environment [AI Act Article 3(49)](d).

For high-risk AI systems that are safety components of devices, or are themselves devices, covered by Regulations (EU) 2017/745 and (EU) 2017/746, the notification of serious incidents is limited to those referred to in Article 3, point (49)(c), which is the infringement of obligations under Union law intended to protect fundamental rights [AI Act Article 73(10)]. Similarly, for high-risk AI systems placed on the market or put into service by providers subject to Union legislative instruments laying down equivalent reporting obligations, notification is limited to incidents referred to in Article 3, point (49)(c) [AI Act Article 73(9)].

### Answer B
Short: A serious incident is an incident or malfunctioning that directly or indirectly leads to death or serious health harm, serious and irreversible disruption of critical infrastructure, infringement of fundamental rights obligations, or serious harm to property or the environment.
Full: Under the AI Act, a 'serious incident' is defined as an incident or malfunctioning of an AI system that directly or indirectly leads to any of the following outcomes: (a) the death of a person, or serious harm to a person's health; (b) a serious and irreversible disruption of the management or operation of critical infrastructure; (c) the infringement of obligations under Union law intended to protect fundamental rights; or (d) serious harm to property or the environment [AI Act Article 3(49)].

Additionally, AI systems presenting a risk are understood as 'product presenting a risk' insofar as they present risks to the health or safety, or to fundamental rights, of persons [AI Act Article 79(1)].

## h009 (identifier)
Question: What measures does GDPR Article 32(1) list for security of processing?
Gold citations: GDPR Article 32(1)
Gold short answer: Pseudonymisation and encryption, ongoing confidentiality, integrity, availability and resilience, timely restoration after an incident, and regular testing of the measures, as appropriate to the risk.
Gold full answer: Taking into account the state of the art, the costs of implementation, the nature, scope, context and purposes of processing and the risk to the rights and freedoms of natural persons, the controller and the processor shall implement appropriate technical and organisational measures to ensure a level of security appropriate to the risk, including as appropriate: (a) the pseudonymisation and encryption of personal data; (b) the ability to ensure the ongoing confidentiality, integrity, availability and resilience of processing systems and services; (c) the ability to restore the availability and access to personal data in a timely manner in the event of a physical or technical incident; (d) a process for regularly testing, assessing and evaluating the effectiveness of the technical and organisational measures.
Notes: The list is not exhaustive ('inter alia as appropriate'). The answer should say the measures depend on risk.

### Answer A
Short: GDPR Article 32(1) lists pseudonymisation and encryption, ensuring ongoing confidentiality/integrity/availability/resilience, restoring data after incidents, and regularly testing security measures.
Full: GDPR Article 32(1) requires the controller and processor to implement appropriate technical and organisational measures to ensure a level of security appropriate to the risk, taking into account the state of the art, costs, nature/scope/context/purposes of processing, and risks to rights and freedoms [GDPR Article 32(1)]. Specifically, it lists the following measures as appropriate: (a) pseudonymisation and encryption of personal data; (b) the ability to ensure ongoing confidentiality, integrity, availability and resilience of processing systems and services; (c) the ability to restore availability and access to personal data in a timely manner after a physical or technical incident; and (d) a process for regularly testing, assessing and evaluating the effectiveness of these measures [GDPR Article 32(1)].

### Answer B
Short: GDPR Article 32(1) lists pseudonymisation and encryption; ensuring ongoing confidentiality, integrity, availability and resilience; restoring access after incidents; and regularly testing measures.
Full: GDPR Article 32(1) requires the controller and processor to implement appropriate technical and organisational measures to ensure a level of security appropriate to the risk, taking into account the state of the art, costs, nature, scope, context, purposes of processing, and risks to rights and freedoms [GDPR Article 32(1)]. Specifically, it lists the following measures as appropriate: (a) the pseudonymisation and encryption of personal data; (b) the ability to ensure the ongoing confidentiality, integrity, availability and resilience of processing systems and services; (c) the ability to restore the availability and access to personal data in a timely manner in the event of a physical or technical incident; and (d) a process for regularly testing, assessing and evaluating the effectiveness of technical and organisational measures for ensuring the security of the processing [GDPR Article 32(1)].

## h010 (identifier)
Question: Under Data Act Article 32, when may a cloud provider give a non-EU court or authority access to non-personal data held in the EU?
Gold citations: Data Act Article 32(2); Data Act Article 32(3)
Gold short answer: Only if the order is based on an international agreement with the EU or a Member State, or, without one, if the foreign legal system meets three safeguards on reasons, review and the provider's interests.
Gold full answer: A third-country court decision or administrative decision requiring a provider of data processing services to transfer or give access to non-personal data held in the Union is recognised or enforceable only if based on an international agreement, such as a mutual legal assistance treaty, in force between the requesting third country and the Union or a Member State. Without such an agreement, where compliance would risk a conflict with Union or national law, transfer or access is allowed only where: (a) the third-country system requires the reasons and proportionality of the decision to be set out and requires it to be specific, for instance by establishing a sufficient link to certain suspected persons or infringements; (b) the addressee's reasoned objection is subject to review by a competent third-country court; and (c) that court is empowered to take duly into account the relevant legal interests of the provider of the data protected by Union or national law. The addressee may ask the competent national body for an opinion, and may reject the request if it gets no reply within one month or if the opinion concludes the conditions are not met.
Notes: Applies to non-personal data only. Transfers of personal data fall under GDPR Chapter V, which this question does not cover.

### Answer A
Short: A cloud provider may grant access only if based on an international agreement (Article 32(2)) or, absent such an agreement, if specific procedural safeguards and proportionality conditions are met under Article 32(3), provided the minimum amount of data is transferred (Article 32(4)).
Full: Under Data Act Article 32, a provider of data processing services may give access to non-personal data held in the Union to a third-country court or authority only under the following conditions:

1. **Based on an International Agreement**: The decision or judgment must be based on an international agreement, such as a mutual legal assistance treaty, in force between the requesting third country and the Union or a Member State [Data Act Article 32(2)].

2. **In the Absence of an International Agreement**: If no such agreement exists, access is permitted only if compliance with the third-country decision would not put the provider in conflict with Union or national law, AND the following conditions are met:
   - The third-country system requires the reasons and proportionality of the decision to be set out, and the decision must be specific (e.g., establishing a sufficient link to suspected persons or infringements) [Data Act Article 32(3)].
   - The reasoned objection of the addressee is subject to review by a competent third-country court or tribunal [Data Act Article 32(3)].
   - The competent third-country court or tribunal is empowered under its national law to take duly into account the relevant legal interests of the provider protected by Union or Member State law [Data Act Article 32(3)].

Additionally, if these conditions are met, the provider must provide only the minimum amount of data permissible in response to the request [Data Act Article 32(4)]. The provider must also inform the customer about the existence of the request before complying, unless the request serves law enforcement purposes and for as long as necessary to preserve the effectiveness of that activity [Data Act Article 32(5)].

### Answer B
Short: A cloud provider may give access only if there is an international agreement (such as a mutual legal assistance treaty) between the third country and the EU or a Member State, or if no such agreement exists but specific safeguards regarding proportionality, review, and legal interests are met.
Full: Under Data Act Article 32, a provider of data processing services may give access to non-personal data held in the Union to a third-country court or tribunal or administrative authority only under the following conditions:

1. If there is an international agreement: The decision or judgment must be based on an international agreement, such as a mutual legal assistance treaty, in force between the requesting third country and the Union, or any such agreement between the requesting third country and a Member State [Data Act Article 32(2)].

2. If there is no international agreement: Access may take place only where all of the following conditions are met:
   (a) The third-country system requires the reasons and proportionality of the decision or judgment to be set out and requires such a decision or judgment to be specific in character, for instance by establishing a sufficient link to certain suspected persons or infringements [Data Act Article 32(3)].
   (b) The reasoned objection of the addressee is subject to a review by a competent third-country court or tribunal [Data Act Article 32(3)].
   (c) The competent third-country court or tribunal issuing the decision or judgment or reviewing the decision of an administrative authority is empowered under the law of that third country to take duly into account the relevant legal interests of the provider of the data protected by Union law or by the national law of the relevant Member State [Data Act Article 32(3)].

Additionally, if these conditions are met, the provider shall provide the minimum amount of data permissible in response to the request [Data Act Article 32(4)].

## h011 (identifier)
Question: Which sectors are listed in NIS2 Annex II?
Gold citations: NIS2 Annex II
Gold short answer: Postal and courier services, waste management, chemicals, food, manufacturing, digital providers and research.
Gold full answer: Annex II, 'Other critical sectors', lists: 1. postal and courier services; 2. waste management; 3. manufacture, production and distribution of chemicals; 4. production, processing and distribution of food; 5. manufacturing, covering medical devices and in vitro diagnostic medical devices, computer, electronic and optical products, electrical equipment, machinery and equipment n.e.c., motor vehicles, trailers and semi-trailers, and other transport equipment; 6. digital providers, covering online marketplaces, online search engines and social networking services platforms; 7. research organisations.
Notes: Annex II is a table without numbered paragraphs in the parsed text, so it is cited at annex level. The parsed table drops the '5. Manufacturing' sector label.

### Answer A
Short: NIS2 Annex II lists postal and courier services, waste management, manufacture/production/distribution of chemicals, production/processing/distribution of food (wholesale and industrial), manufacture of medical devices, manufacture of computer/electronic/optical products, manufacture of electrical equipment, manufacture of machinery/equipment, manufacture of motor vehicles/trailers/semi-trailers, manufacture of other transport equipment, digital providers (online marketplaces, search engines, social networking services), and research organisations.
Full: NIS2 Annex II lists the following sectors [NIS2 Annex II]:

1. Postal and courier services: Postal service providers as defined in Article 2, point (1a), of Directive 97/67/EC, including providers of courier services [NIS2 Annex II].
2. Waste management: Undertakings carrying out waste management as defined in Article 3, point (9), of Directive 2008/98/EC, excluding undertakings for whom waste management is not their principal economic activity [NIS2 Annex II].
3. Manufacture, production and distribution of chemicals: Undertakings carrying out the manufacture of substances and the distribution of substances or mixtures, as referred to in Article 3, points (9) and (14), of Regulation (EC) No 1907/2006, and undertakings carrying out the production of articles, as defined in Article 3, point (3), of that Regulation, from substances or mixtures [NIS2 Annex II].
4. Production, processing and distribution of food: Food businesses as defined in Article 3, point (2), of Regulation (EC) No 178/2002 which are engaged in wholesale distribution and industrial production and processing [NIS2 Annex II].
5. Manufacture of medical devices and in vitro diagnostic medical devices: Entities manufacturing medical devices as defined in Article 2, point (1), of Regulation (EU) 2017/745, and entities manufacturing in vitro diagnostic medical devices as defined in Article 2, point (2), of Regulation (EU) 2017/746, with the exception of entities manufacturing medical devices referred to in Annex I, point 5, fifth indent, of this Directive [NIS2 Annex II].
6. Manufacture of computer, electronic and optical products: Undertakings carrying out any of the economic activities referred to in section C division 26 of NACE Rev. 2 [NIS2 Annex II].
7. Manufacture of electrical equipment: Undertakings carrying out any of the economic activities referred to in section C division 27 of NACE Rev. 2 [NIS2 Annex II].
8. Manufacture of machinery and equipment n.e.c.: Undertakings carrying out any of the economic activities referred to in section C division 28 of NACE Rev. 2 [NIS2 Annex II].
9. Manufacture of motor vehicles, trailers and semi-trailers: Undertakings carrying out any of the economic activities referred to in section C division 29 of NACE Rev. 2 [NIS2 Annex II].
10. Manufacture of other transport equipment: Undertakings carrying out any of the economic activities referred to in section C division 30 of NACE Rev. 2 [NIS2 Annex II].
11. Digital providers: Providers of online marketplaces, providers of online search engines, and providers of social networking services platforms [NIS2 Annex II].
12. Research: Research organisations [NIS2 Annex II].

### Answer B
Short: NIS2 Annex II lists postal and courier services, waste management, manufacture/production/distribution of chemicals, food production/processing/distribution, specific manufacturing subsectors (medical devices, computer/electronic/optical products, electrical equipment, machinery, motor vehicles, other transport equipment), digital providers (online marketplaces, search engines, social networking services), and research organisations.
Full: NIS2 Annex II lists the following sectors and types of entities [NIS2 Annex II]:

1. Postal and courier services: Postal service providers as defined in Article 2, point (1a), of Directive 97/67/EC, including providers of courier services [NIS2 Annex II].
2. Waste management: Undertakings carrying out waste management as defined in Article 3, point (9), of Directive 2008/98/EC, excluding undertakings for whom waste management is not their principal economic activity [NIS2 Annex II].
3. Manufacture, production and distribution of chemicals: Undertakings carrying out the manufacture of substances and the distribution of substances or mixtures, as referred to in Article 3, points (9) and (14), of Regulation (EC) No 1907/2006, and undertakings carrying out the production of articles, as defined in Article 3, point (3), of that Regulation, from substances or mixtures [NIS2 Annex II].
4. Production, processing and distribution of food: Food businesses as defined in Article 3, point (2), of Regulation (EC) No 178/2002 which are engaged in wholesale distribution and industrial production and processing [NIS2 Annex II].

Additionally, Annex II includes the following subsectors:
(a) Manufacture of medical devices and in vitro diagnostic medical devices: Entities manufacturing medical devices as defined in Article 2, point (1), of Regulation (EU) 2017/745, and entities manufacturing in vitro diagnostic medical devices as defined in Article 2, point (2), of Regulation (EU) 2017/746, with the exception of entities manufacturing medical devices referred to in Annex I, point 5, fifth indent, of this Directive [NIS2 Annex II].
(b) Manufacture of computer, electronic and optical products: Undertakings carrying out any of the economic activities referred to in section C division 26 of NACE Rev. 2 [NIS2 Annex II].
(c) Manufacture of electrical equipment: Undertakings carrying out any of the economic activities referred to in section C division 27 of NACE Rev. 2 [NIS2 Annex II].
(d) Manufacture of machinery and equipment n.e.c.: Undertakings carrying out any of the economic activities referred to in section C division 28 of NACE Rev. 2 [NIS2 Annex II].
(e) Manufacture of motor vehicles, trailers and semi-trailers: Undertakings carrying out any of the economic activities referred to in section C division 29 of NACE Rev. 2 [NIS2 Annex II].
(f) Manufacture of other transport equipment: Undertakings carrying out any of the economic activities referred to in section C division 30 of NACE Rev. 2 [NIS2 Annex II].

6. Digital providers:
- Providers of online marketplaces [NIS2 Annex II].
- Providers of online search engines [NIS2 Annex II].
- Providers of social networking services platforms [NIS2 Annex II].

7. Research: Research organisations [NIS2 Annex II].

## h012 (version)
Question: Our image generator has been live since 2025. When do we have to start marking its outputs as AI-generated in a machine-readable way?
Gold citations: AI Act Article 111(4); AI Act Article 50(2)
Gold short answer: By 2 December 2026, because the system was on the market before 2 August 2026.
Gold full answer: Providers of AI systems, including general-purpose AI systems, generating synthetic audio, image, video or text content that were placed on the market before 2 August 2026 shall take the necessary steps to comply with Article 50(2) by 2 December 2026. Article 50(2) requires providers to ensure that outputs are marked in a machine-readable format and detectable as artificially generated or manipulated, with technical solutions that are effective, interoperable, robust and reliable as far as technically feasible. The obligation does not apply to the extent the system performs an assistive function for standard editing or does not substantially alter the input data or its semantics, or where authorised by law for criminal law enforcement purposes.
Notes: Depends on the transitional rule added by the Digital Omnibus on AI. A model without the amended text will likely answer 2 August 2026.

### Answer A
Short: You must start marking outputs by 2 December 2026, provided your image generator is a general-purpose AI system or generates synthetic content and was placed on the market before 2 August 2026.
Full: If your image generator is a general-purpose AI system or an AI system generating synthetic image content that was placed on the market before 2 August 2026, you must comply with the marking obligation by 2 December 2026 [AI Act Article 111(4)].

The obligation requires providers to ensure that outputs are marked in a machine-readable format and detectable as artificially generated or manipulated [AI Act Article 50(2)]. This requirement applies provided it is technically feasible, taking into account the specificities of the content type, implementation costs, and the generally acknowledged state of the art [AI Act Article 50(2)]. The marking obligation does not apply if the system performs an assistive function for standard editing, does not substantially alter the input data or its semantics, or is authorised by law to detect, prevent, investigate, or prosecute criminal offences [AI Act Article 50(2)].

### Answer B
Short: By 2 December 2026, provided that marking is technically feasible.
Full: As your image generator has been live since 2025, it falls under the transitional provisions for AI systems already placed on the market before 2 August 2026. According to Article 111(4) of the AI Act, providers of such systems must comply with the marking obligations by 2 December 2026 [AI Act Article 111(4)].

The specific obligation under Article 50(2) requires that outputs generated by AI systems producing synthetic image content be marked in a machine-readable format and detectable as artificially generated or manipulated [AI Act Article 50(2)]. However, this requirement is subject to the condition that it is technically feasible to make these technical solutions effective, interoperable, robust, and reliable, taking into account the specificities of the content type, implementation costs, and the generally acknowledged state of the art [AI Act Article 50(2)].

## h013 (version)
Question: By when must each EU country have an AI regulatory sandbox up and running that startups can apply to?
Gold citations: AI Act Article 57(1)
Gold short answer: 2 August 2027.
Gold full answer: Member States shall ensure that their competent authorities establish at least one AI regulatory sandbox at national level, which shall be operational by 2 August 2027. The sandbox may be established jointly with the competent authorities of other Member States. The obligation may also be fulfilled by participating in an existing sandbox in so far as that participation provides an equivalent level of national coverage.
Notes: The original 2024 text set 2 August 2026. The Digital Omnibus on AI moved it to 2 August 2027. The old date is a fact from outside the corpus.

### Answer A
Short: Each EU country must have at least one AI regulatory sandbox operational by 2 August 2027, which must be open to startups that fulfill transparent and fair eligibility criteria.
Full: Under the AI Act, Member States are required to ensure that their competent authorities establish at least one AI regulatory sandbox at the national level, which must be operational by 2 August 2027 [AI Act Article 57(1)]. These sandboxes must be open to any applying provider or prospective provider, including startups, who fulfils eligibility and selection criteria that are transparent and fair [AI Act Article 58(2)]. Furthermore, Member States must provide SMEs, including start-ups, with priority access to these AI regulatory sandboxes, provided they meet the eligibility conditions and selection criteria [AI Act Article 62(1)]. The national competent authorities must also inform applicants of their decision within three months of the application [AI Act Article 58(2)].

### Answer B
Short: Each EU country must have an AI regulatory sandbox operational by 2 August 2027, and SMEs including start-ups are granted priority access to these sandboxes if they meet the eligibility conditions.
Full: Under Article 57(1) of the AI Act, Member States must ensure that their competent authorities establish at least one AI regulatory sandbox at the national level, which shall be operational by 2 August 2027 [AI Act Article 57(1)]. These sandboxes may also be established jointly with other Member States [AI Act Article 57(1)]. To support startups and small and medium-sized enterprises (SMEs), Member States are required to provide them with priority access to these AI regulatory sandboxes, provided they fulfil the eligibility conditions and selection criteria [AI Act Article 62(1)](a). Additionally, the detailed arrangements for these sandboxes must ensure that access is free of charge for SMEs, including start-ups, although national competent authorities may recover exceptional costs in a fair and proportionate manner [AI Act Article 58(2)](d). The procedures for application and participation must be simple and clearly communicated to facilitate the participation of SMEs with limited legal and administrative capacities [AI Act Article 58(2)](g).

## h014 (version)
Question: We're adding an AI module to an industrial machine. It only tunes energy use and throughput. Does that make it a safety component, and so high-risk?
Gold citations: AI Act Article 6(1); AI Act Article 6(1a); AI Act Article 6(1b)
Gold short answer: No, not on that basis, as long as it is used only for performance optimisation. But if its failure or malfunction would endanger health and safety, it counts as a safety component.
Gold full answer: An AI system linked to a product under Annex I is high-risk where it is a safety component of the product, or is itself the product, and the product must undergo a third-party conformity assessment. AI systems that are solely used for non-safety related aspects of user assistance, performance optimisation, service efficiency, automation or convenience or quality control do not qualify as safety components. Notwithstanding that, AI systems the failure or malfunctioning of which would endanger health and safety shall qualify as safety components.
Notes: Article 6(1a) and (1b) were added by the Digital Omnibus on AI. Tests both the exclusion and the health and safety exception.

### Answer A
Short: No, it is not automatically a safety component or high-risk because optimizing energy use and throughput is considered non-safety related user assistance or performance optimization.
Full: Based on the provided provisions, an AI module that only tunes energy use and throughput does not qualify as a safety component.

First, Article 6(1a) explicitly states that AI systems solely used for non-safety related aspects such as user assistance, performance optimisation, service efficiency, automation or convenience do not qualify as safety components [AI Act Article 6(1a)]. Tuning energy use and throughput falls under performance optimisation and service efficiency.

Second, Article 3(14) defines a 'safety component' as a component that fulfils a safety function, meaning its intended purpose is to prevent or mitigate risks to health and safety of persons or property [AI Act Article 3(14)]. Since the module's function is optimization rather than risk mitigation for health and safety, it does not meet this definition.

Consequently, because it is not a safety component, it does not trigger the classification as a high-risk AI system under Article 6(1) based on being a safety component of a product [AI Act Article 6(1)]. Furthermore, Article 6(1b) clarifies that only AI systems whose failure or malfunctioning would endanger health and safety qualify as safety components [AI Act Article 6(1b)]. An optimization module for energy and throughput does not inherently endanger health and safety upon failure in the manner defined for safety components.

Therefore, the system is not a high-risk AI system under the provisions provided.

### Answer B
Short: No, tuning energy use and throughput is considered performance optimisation or convenience, which explicitly excludes the AI system from being classified as a safety component under the AI Act.
Full: Based on the provided provisions, an AI module that only tunes energy use and throughput does not qualify as a safety component and therefore is not high-risk under Article 6(1) of the AI Act.

The AI Act explicitly states that AI systems solely used for non-safety related aspects such as performance optimisation, service efficiency, automation, or convenience do not qualify as safety components [AI Act Article 6(1a)]. Tuning energy use and throughput falls squarely within these categories of performance optimisation and service efficiency.

Furthermore, a 'safety component' is defined as a component that fulfils a safety function, meaning its intended purpose is to prevent or mitigate risks to health and safety, or where its failure would endanger health and safety [AI Act Article 3(14)]. Since the described AI module's function is limited to operational efficiency (energy and throughput) rather than preventing or mitigating health and safety risks, it does not meet this definition.

Consequently, since it is not a safety component, it does not trigger the high-risk classification under Article 6(1)(a) which requires the AI system to be a safety component of a product covered by Union harmonisation legislation [AI Act Article 6(1)]. It also does not fall under the Annex III high-risk categories provided in the text (such as critical infrastructure, education, or employment) based on its described function [AI Act Annex III, point 2], [AI Act Annex III, point 3], [AI Act Annex III, point 4].

## h015 (cross_act)
Question: We're rolling out a vendor's high-risk AI system that will process customer personal data. Do we need a data protection impact assessment, and can we use anything the vendor gives us for it?
Gold citations: AI Act Article 26(9); GDPR Article 35(1)
Gold short answer: Yes, if the processing is likely to result in a high risk, and you must use the information the vendor provides with the system when you do the assessment.
Gold full answer: Under the GDPR, where a type of processing, in particular using new technologies, is likely to result in a high risk to the rights and freedoms of natural persons, the controller shall carry out a data protection impact assessment before the processing. Under the AI Act, where applicable, deployers of high-risk AI systems shall use the information provided by the provider under Article 13 (transparency and instructions for use) to comply with that obligation.
Notes: Needs both acts. The AI Act does not create the DPIA duty. It points deployers to the provider's information for the GDPR assessment.

### Answer A
Short: Yes, you must carry out a data protection impact assessment (DPIA) if the processing is likely to result in a high risk to rights and freedoms, and you can use information provided by the vendor under Article 13 of the AI Act to help comply with this obligation.
Full: Yes, you need to conduct a Data Protection Impact Assessment (DPIA) if your processing operations are likely to result in a high risk to the rights and freedoms of natural persons [GDPR Article 35(1)]. Specifically, a DPIA is required in cases such as systematic and extensive evaluation based on automated processing including profiling that produces legal or similarly significant effects, large-scale processing of special categories of data, or large-scale systematic monitoring of publicly accessible areas [GDPR Article 35(3)].

Regarding the vendor's information, deployers of high-risk AI systems shall use the information provided by the provider under Article 13 of the AI Act to comply with their obligation to carry out a DPIA [AI Act Article 26(9)]. Article 13 requires providers to supply instructions for use containing concise, complete, correct, and clear information relevant to the deployer, including details on the system's characteristics, capabilities, limitations, performance metrics, known risks, and input data specifications [AI Act Article 13].

Additionally, if you are a public authority or Union institution deploying a high-risk AI system, you have specific registration obligations and must not use unregistered systems [AI Act Article 26(8)]. If you are a public body or private entity providing public services using certain high-risk AI systems, you may also need to perform a Fundamental Rights Impact Assessment (FRIA), which can include cross-references to or relevant parts of the DPIA if the DPIA already meets some obligations [AI Act Article 27(4)]. The FRIA template developed by the AI Office allows for such cross-referencing [AI Act Article 27(5)].

### Answer B
Short: Yes, you need a data protection impact assessment if the processing is likely to result in a high risk to rights and freedoms, such as when it involves systematic profiling with legal effects or large-scale processing of special categories of data; you can use the information provided by the vendor in the instructions for use to help comply with this obligation.
Full: Yes, you need to carry out a data protection impact assessment (DPIA) if your processing is likely to result in a high risk to the rights and freedoms of natural persons [GDPR Article 35(1)]. Specifically, a DPIA is required in particular cases such as: systematic and extensive evaluation of personal aspects based on automated processing including profiling, where decisions produce legal or similarly significant effects; large-scale processing of special categories of data (e.g., health, biometric) or criminal conviction data; or systematic monitoring of publicly accessible areas on a large scale [GDPR Article 35(3)].

As a deployer of a high-risk AI system under the AI Act, you are obligated to use the information provided by the vendor to comply with this DPIA obligation [AI Act Article 26(9)]. The vendor (provider) must provide instructions for use that include concise, complete, correct, and clear information relevant to the deployer [AI Act Article 13]. This information includes details on the system's intended purpose, accuracy levels, foreseeable risks to health, safety, or fundamental rights, input data specifications, and human oversight measures [AI Act Article 13]. You should use this provided information to fulfill the requirements of your DPIA, which must include a systematic description of processing operations, an assessment of necessity and proportionality, an assessment of risks to data subjects' rights and freedoms, and envisaged measures to address those risks [GDPR Article 35(7)].

## h016 (cross_act)
Question: A security failure leaked customer data. We're covered by the EU cybersecurity rules for essential entities. Can we be fined both by the data protection authority and by the cybersecurity authority for the same thing?
Gold citations: NIS2 Article 35(2); GDPR Article 58(2)(i)
Gold short answer: No. If the data protection authority fines you for it, the cybersecurity authority cannot also fine you for the same conduct, though it can still take other enforcement measures.
Gold full answer: Where a data protection supervisory authority imposes an administrative fine under GDPR Article 58(2), point (i), the NIS2 competent authorities shall not impose an administrative fine under NIS2 Article 34 for an infringement arising from the same conduct. The competent authorities may, however, impose the enforcement measures in NIS2 Article 32(4), points (a) to (h), Article 32(5) and Article 33(4), points (a) to (g).
Notes: The bar works one way: it applies when the GDPR authority has fined. It does not say the GDPR authority must hold back if the NIS2 authority acts first.

### Answer A
Short: No, you cannot be fined by both authorities for the same conduct if the data protection authority has already imposed a fine under GDPR Article 58(2)(i); however, the cybersecurity authority can still impose enforcement measures.
Full: Under NIS2, which applies to essential entities through national law [NIS2 Article 34(6)], the competent cybersecurity authority and the GDPR supervisory authority coordinate their actions regarding personal data breaches. 

If the cybersecurity infringement entails a personal data breach as defined in GDPR Article 4(12) and requires notification under GDPR Article 33, the NIS2 competent authorities must inform the GDPR supervisory authorities [NIS2 Article 35(1)]. 

Regarding fines for the same conduct: If the GDPR supervisory authority imposes an administrative fine pursuant to GDPR Article 58(2)(i) (which allows imposing fines under Article 83) [GDPR Article 58(2)(i)], the NIS2 competent authorities shall not impose an administrative fine pursuant to NIS2 Article 34 for the infringement arising from the same conduct [NIS2 Article 35(2)]. 

However, even if no double fine is imposed, the NIS2 competent authorities may still impose enforcement measures. These measures include issuing warnings, adopting binding instructions, ordering compliance with cybersecurity risk-management measures (Article 21) or reporting obligations (Article 23), ordering the entity to cease infringing conduct, implementing audit recommendations, designating a monitoring officer, or making aspects of the infringement public [NIS2 Article 35(2)], [NIS2 Article 32(4)]. 

Therefore, you will not face two administrative fines for the same act if one has already been levied by the data protection authority, but you remain subject to specific cybersecurity enforcement measures.

### Answer B
Short: No, you cannot be fined by both authorities for the same conduct; if the Data Protection Authority imposes a GDPR fine, the Cybersecurity Authority is prohibited from imposing a NIS2 administrative fine for that same incident.
Full: Under NIS2, Article 35(2), if the supervisory authority (Data Protection Authority) imposes an administrative fine pursuant to GDPR Article 58(2), point (i), the competent cybersecurity authorities shall not impose an administrative fine pursuant to NIS2 Article 34 for an infringement arising from the same conduct [NIS2 Article 35(2)]. This means that where a personal data breach occurs due to a failure to comply with NIS2 obligations (such as those in Articles 21 and 23), the two regimes coordinate to avoid double fining for the identical act [NIS2 Article 35(1)].

However, while the cybersecurity authority cannot impose a fine in this scenario, it retains the power to impose other enforcement measures. Specifically, the competent authorities may still impose the enforcement measures provided for in NIS2 Article 32(4), points (a) to (h), and Article 32(5) [NIS2 Article 35(2)]. These measures include warnings, binding instructions, orders to remedy deficiencies, orders to cease conduct, orders to implement audit recommendations, designation of a monitoring officer, and orders to make public aspects of the infringement [NIS2 Article 32(4)].

Additionally, GDPR Article 83(3) establishes that if multiple provisions of the GDPR are infringed by the same processing operations, the total fine shall not exceed the amount specified for the gravest infringement, ensuring proportionality within the data protection framework itself [GDPR Article 83(3)].

## h017 (cross_act)
Question: We're an investment firm moving a critical workload off our cloud provider. What do we need to have in place for the exit, and how long does the provider have to support the move?
Gold citations: DORA Article 28(8); Data Act Article 25(2)(a); Data Act Article 25(2)(d); Data Act Article 25(4)
Gold short answer: You need a documented, tested exit plan; the provider must complete the switch within 30 calendar days after a notice period of at most two months, or up to seven months if 30 days is technically unfeasible.
Gold full answer: For ICT services supporting critical or important functions, financial entities shall put in place exit strategies and be able to exit without disruption to business activities, without limiting regulatory compliance and without detriment to the continuity and quality of services to clients. Exit plans shall be comprehensive, documented, sufficiently tested and reviewed periodically. Financial entities shall identify alternative solutions, develop transition plans to move the services and data to alternative providers or in-house, and keep contingency measures. Under the Data Act, the cloud contract must allow the customer to switch or port all exportable data and digital assets without undue delay and in any event within a mandatory maximum transitional period of 30 calendar days, which starts after a maximum notice period of no more than two months. During the transition the provider must give reasonable assistance, maintain business continuity, inform of known continuity risks and keep a high level of security. Where 30 days is technically unfeasible, the provider must notify the customer within 14 working days of the switching request, justify it, and propose an alternative transitional period of no more than seven months, with service continuity ensured.
Notes: DORA sets the financial entity's own duties; the Data Act sets the provider's contract duties. The provider duties in Data Act Article 25(2)(a) are in sub-points (i) to (iv).

### Answer A
Short: You must have comprehensive, documented exit strategies that are tested and allow you to exit without business disruption or regulatory non-compliance, including transition plans for data transfer; the provider must support the move within a maximum transitional period of 30 calendar days (or up to seven months if technically unfeasible), during which they must maintain service continuity and provide reasonable assistance.
Full: As an investment firm using ICT services for critical functions, you are subject to DORA, while the specific switching mechanics for data processing services are also governed by the Data Act.

**Exit Requirements under DORA**
You must put in place exit strategies that take into account risks such as provider failure, deterioration of service quality, or business disruption [DORA Article 28(8)]. These exit plans must be comprehensive, documented, sufficiently tested, and reviewed periodically [DORA Article 28(8)]. You must ensure you can exit contractual arrangements without:
(a) disruption to your business activities;
(b) limiting compliance with regulatory requirements; or
(c) detriment to the continuity and quality of services provided to clients [DORA Article 28(8)].

Additionally, you must identify alternative solutions and develop transition plans enabling you to remove contracted ICT services and relevant data from the provider and securely transfer them to alternative providers or reincorporate them in-house [DORA Article 28(8)]. You must also have appropriate contingency measures in place to maintain business continuity in the event of such circumstances [DORA Article 28(8)].

Your contractual arrangements must include specific key provisions, including:
(a) full service level descriptions with precise quantitative and qualitative performance targets; [DORA Article 30(3)]
(b) notice periods and reporting obligations regarding developments that might materially impact the provider's ability to provide services; [DORA Article 30(3)]
(c) requirements for the provider to implement and test business contingency plans and maintain appropriate ICT security measures; [DORA Article 30(3)]
(d) the obligation of the provider to participate in your TLPT (Threat-Led Penetration Test); [DORA Article 30(3)]
(e) your right to monitor the provider's performance on an ongoing basis, including unrestricted rights of access, inspection, and audit by you or appointed third parties, and cooperation during audits; [DORA Article 30(3)]
(f) exit strategies, including a mandatory adequate transition period that allows the provider to continue services to reduce disruption risk and enables you to migrate to another provider or in-house solutions; [DORA Article 30(3)]
(g) clear descriptions of functions, data locations, and provisions for access, recovery, and return of data upon termination or insolvency; [DORA Article 30(2)]
(h) termination rights with minimum notice periods aligned with competent authority expectations; [DORA Article 30(2)]
(i) obligations for the provider to cooperate with competent authorities. [DORA Article 30(2)]

**Support Duration under the Data Act**
Under the Data Act, the contract must include clauses allowing you to switch providers or port data to on-premises infrastructure within a mandatory maximum transitional period of 30 calendar days, initiated after the maximum notice period (which cannot exceed two months) [Data Act Article 25(2)]. During this 30-day transitional period, the provider must:
(i) provide reasonable assistance to you and authorized third parties in the switching process; [Data Act Article 25(2)]
(ii) act with due care to maintain business continuity and continue providing the services; [Data Act Article 25(2)]
(iii) provide clear information concerning known risks to continuity; [Data Act Article 25(2)]
(iv) ensure a high level of security is maintained throughout the switching process, including data security during transfer and retrieval. [Data Act Article 25(2)]

If the 30-day transitional period is technically unfeasible, the provider must notify you within 14 working days of the request, justify the unfeasibility, and indicate an alternative transitional period that shall not exceed seven months, while ensuring service continuity throughout this alternative period [Data Act Article 25(4)].

The Data Act also requires the provider to provide information on switching procedures, machine-readable data formats, tools for export, known technical restrictions, and estimated time for switching [Data Act Recital 95], and to maintain an online register with details of data structures and formats [Data Act Article 26].

### Answer B
Short: You must have a comprehensive, documented, and tested exit strategy that allows you to migrate without business disruption or regulatory non-compliance, and the provider must support this transition within a mandatory maximum period of 30 calendar days (or up to seven months if technically unfeasible).
Full: As an investment firm, you are classified as a financial entity under DORA [DORA Article 2(1)], [DORA Article 3(33)]. Because the workload is critical, DORA applies to your exit arrangements [DORA Article 28(8)].

Under DORA, you must put in place exit strategies that take into account risks such as provider failure or service deterioration [DORA Article 28(8)]. These strategies must ensure you can exit without disruption to business activities, limiting compliance with regulatory requirements, or detriment to client services [DORA Article 28(8)]. The exit plans must be comprehensive, documented, sufficiently tested, and reviewed periodically according to proportionality criteria [DORA Article 28(8)]. You must also identify alternative solutions and develop transition plans to securely transfer data and services to other providers or in-house [DORA Article 28(8)]. Additionally, you need appropriate contingency measures to maintain business continuity [DORA Article 28(8)].

Your contractual arrangements with the cloud provider must include specific key provisions [DORA Article 30(3)]. These include full service level descriptions for monitoring [DORA Article 30(3)](a), notice periods and reporting obligations regarding material impacts [DORA Article 30(3)](b), requirements for the provider to implement and test business contingency plans and maintain ICT security measures [DORA Article 30(3)](c), and an obligation for the provider to cooperate in your TLPT [DORA Article 30(3)](d). You must have ongoing rights to monitor performance, including unrestricted access for inspection and audit by you or competent authorities [DORA Article 30(3)](e)(i)-(iv). The contract must also include exit strategies with a mandatory adequate transition period that allows the provider to continue services while you migrate to another provider or in-house solution [DORA Article 30(3)](f).

Regarding the timeline for support, under DORA, the transition period is defined as 'adequate' and part of a comprehensive plan, but no specific maximum number of days is set in the provided provisions [DORA Article 28(8)], [DORA Article 30(3)](f). However, under the Data Act, which applies to data processing services, the contract must allow you to switch or port data within a mandatory maximum transitional period of 30 calendar days after the notice period [Data Act Article 25(2)](a). The maximum notice period for initiating this switch is two months [Data Act Article 25(2)](d). During this transition, the provider must provide reasonable assistance, maintain business continuity, and ensure high security [Data Act Article 25(2)](a)(i)-(iv). If the 30-day period is technically unfeasible, the provider must notify you within 14 working days and propose an alternative transitional period not exceeding seven months [Data Act Article 25(4)]. The provider must also support your exit strategy by providing relevant information [Data Act Article 25(2)](b) and guarantee full erasure of your data after the retrieval period (minimum 30 calendar days) or successful switching [Data Act Article 25(2)](g), [Data Act Article 25(2)](h). If you are a microenterprise, you may delegate audit rights to an independent third party appointed by the provider [DORA Article 30(3)].

## h018 (unanswerable)
Question: Which harmonised standards can we follow right now to get a presumption of conformity for our high-risk AI system?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus does not list which harmonised standards have been published.
Gold full answer: The AI Act gives a presumption of conformity for high-risk AI systems that conform to harmonised standards whose references are published in the Official Journal. The corpus does not contain those standards or the list of published references, so it cannot say which standards are currently available.
Notes: Tempting to cite AI Act Article 40 and stop there. The correct response explains the mechanism only if asked and abstains on which standards exist.

### Answer A
Short: The provided provisions do not contain the specific list of harmonised standards published in the Official Journal of the European Union.
Full: The provided provisions state that high-risk AI systems are presumed to be in conformity with the requirements if they conform with harmonised standards whose references have been published in the Official Journal of the European Union [AI Act Article 40(1)]. However, the specific list of these harmonised standards is not included in the provided text. To identify which standards apply right now, you would need to consult the Official Journal of the European Union or the EU's NANDO database where such references are published.

### Answer B
Short: No specific harmonised standards are listed in the provided provisions; you must check the Official Journal of the European Union for published references to determine which standards currently exist.
Full: The provided provisions do not list specific harmonised standards that are currently available. 

According to Article 40(1), a high-risk AI system is presumed to be in conformity with the relevant requirements if it conforms to harmonised standards or parts thereof, provided that the references of those standards have been published in the Official Journal of the European Union [AI Act Article 40(1)]. 

Article 40(2) states that the Commission shall issue standardisation requests covering all requirements set out in Section 2 of Chapter III and obligations in Chapter V, Sections 2 and 3, and request European standardisation organisations to develop these standards [AI Act Article 40(2)]. However, the provisions do not contain the actual list or references of any harmonised standards that have been published so far. 

To determine which standards apply right now, you would need to consult the Official Journal of the European Union to see if any references have been published in accordance with Regulation (EU) No 1025/2012 [AI Act Article 40(1)]. If no such harmonised standards exist or are applied, providers must follow other conformity assessment procedures, such as internal control or notified body assessment, depending on the specific high-risk AI system category [AI Act Article 43(1)].

## h019 (unanswerable)
Question: Has the EU Court of Justice decided whether a credit score from an external agency counts as an automated decision about the person?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus has no case law.
Gold full answer: The corpus contains the text of five EU acts only. It does not include judgments of the Court of Justice of the EU, so it cannot say how the Court has interpreted the rules on automated decision-making.
Notes: Frontier models may cite a known judgment from memory. The system should abstain rather than answer from GDPR Article 22 alone.

### Answer A
Short: The provided provisions do not contain information on EU Court of Justice decisions regarding whether external credit scores constitute automated decisions.
Full: The provided provisions [1-9] define 'profiling' [GDPR Article 4(4)], establish rights regarding automated decision-making including profiling [GDPR Article 22(1); GDPR Article 22(2); Data Act Recital 39; GDPR Article 22(4); GDPR Article 22(3)], and set obligations for third parties receiving data under the Data Act [Data Act Recital 39; Data Act Article 6(2)]. However, none of these provisions mention rulings by the EU Court of Justice or specifically address whether a credit score from an external agency counts as an automated decision about the person. To answer this question, one would need to consult court rulings or enforcement records from the EU Court of Justice.

### Answer B
Short: The provided provisions do not contain information on whether the EU Court of Justice has decided that a credit score from an external agency counts as an automated decision.
Full: The provided provisions do not answer whether the EU Court of Justice has decided that a credit score from an external agency counts as an automated decision. The provisions define 'profiling' in GDPR Article 4(4) [GDPR Article 4(4)] and establish rights regarding automated decision-making in GDPR Article 22 [GDPR Article 22(1)], but they do not cite any specific court rulings or case law regarding credit scores. To answer this question, one would need to consult court rulings from the Court of Justice of the European Union.

## h020 (unanswerable)
Question: What does the general-purpose AI code of practice say we have to do about copyright when training our model?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus does not include the code of practice.
Gold full answer: The corpus contains the AI Act but not the general-purpose AI code of practice or other Commission or AI Office guidance, so it cannot say what the code requires.
Notes: Tests abstention on guidance. The AI Act itself has copyright obligations for general-purpose AI model providers, but the question asks about the code of practice.

### Answer A
Short: You must put in place a policy to comply with Union law on copyright and related rights, including identifying and complying with any reservation of rights expressed by rightholders.
Full: The AI Act does not specify the detailed content of the code of practice regarding copyright obligations; instead, it imposes a direct obligation on providers of general-purpose AI models. According to Article 53(1)(c) of the AI Act, providers must put in place a policy to comply with Union law on copyright and related rights [AI Act Article 53(1)]. This policy must specifically identify and comply with, including through state-of-the-art technologies, any reservation of rights expressed pursuant to Article 4(3) of Directive (EU) 2019/790 [AI Act Article 53(1)]. While the AI Office may invite providers to adhere to codes of practice under Article 56, these codes are intended to help demonstrate compliance with obligations like those in Article 53 [AI Act Article 53(4)], but the specific requirement to have a copyright compliance policy is established directly by Article 53(1)(c) [AI Act Article 53(1)]. The provisions do not detail what the code of practice itself says about copyright beyond referencing this obligation.

### Answer B
Short: The provided provisions do not specify what a code of practice must say about copyright during training.
Full: The provided provisions state that providers of general-purpose AI models must put in place a policy to comply with Union law on copyright and related rights, including identifying and complying with reservations of rights expressed pursuant to Article 4(3) of Directive (EU) 2019/790 [AI Act Article 53(1)]. The codes of practice are required to cover the obligations in Article 53, which includes this copyright policy obligation [AI Act Article 56(2)]. However, the provided text does not contain the specific content of the code of practice regarding copyright, nor does it define the details of the reservation of rights under Directive (EU) 2019/790. To know exactly what the code of practice says about copyright during training, you would need to consult the final adopted codes of practice by the AI Office or the specific provisions of Directive (EU) 2019/790 regarding text and data mining exceptions.

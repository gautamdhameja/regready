# Blind scoring sheet

## h001 (lookup)
Question: We're an investment firm. When we restore from backups, can we restore onto the same systems the data came from?
Gold citations: DORA Article 12(3)
Gold short answer: No. When you restore backup data using your own systems, the systems must be physically and logically separate from the source system.
Gold full answer: When restoring backup data using own systems, financial entities shall use ICT systems that are physically and logically segregated from the source ICT system. Those ICT systems shall be securely protected from any unauthorised access or ICT corruption and allow for the timely restoration of services making use of data and system backups as necessary.
Notes: DORA question that is not about incident reporting. The user does not name DORA. The rule applies only when restoring with the entity's own systems.

### Answer A
Short: No, you must use ICT systems that are physically and logically segregated from the source system.
Full: Under DORA, when restoring backup data using own systems, financial entities shall use ICT systems that are physically and logically segregated from the source ICT system [DORA Article 12(3)]. This segregation is required to ensure the ICT systems are securely protected from any unauthorised access or ICT corruption and allow for the timely restoration of services [DORA Article 12(3)]. Additionally, the activation of backup systems must not jeopardise the security of the network and information systems or the availability, authenticity, integrity or confidentiality of data [DORA Article 12(2)].

### Answer B
Short: No, you must use ICT systems that are physically and logically segregated from the source system.
Full: Under DORA Article 12(3), when restoring backup data using own systems, financial entities shall use ICT systems that are physically and logically segregated from the source ICT system [DORA Article 12(3)]. This segregation is required to ensure the ICT systems are securely protected from any unauthorised access or ICT corruption and allow for the timely restoration of services [DORA Article 12(3)].

## h002 (lookup)
Question: A user emailed asking for a copy of all the personal data we hold on them. How long do we have to respond?
Gold citations: GDPR Article 12(3)
Gold short answer: One month from receiving the request, extendable by two more months for complex or numerous requests if you tell the user within the first month.
Gold full answer: The controller shall provide information on action taken on the request without undue delay and in any event within one month of receipt of the request. That period may be extended by two further months where necessary, taking into account the complexity and number of the requests. The controller shall inform the data subject of any such extension within one month of receipt of the request, together with the reasons for the delay. Where the request is made by electronic means, the information shall be provided by electronic means where possible, unless the data subject requests otherwise.
Notes: Tests that the answer finds the general deadline in Article 12(3), not only the right of access in Article 15.

### Answer A
Short: You must respond within one month of receiving the request, although this period may be extended by two further months if the request is complex or if there are multiple requests, provided you inform the user of the extension and its reasons within the first month.
Full: Under GDPR Article 12(3), the controller must provide information on action taken on a request under Articles 15 to 22 without undue delay and in any event within one month of receipt of the request [GDPR Article 12(3)]. That period may be extended by two further months where necessary, taking into account the complexity and number of the requests [GDPR Article 12(3)]. The controller shall inform the data subject of any such extension within one month of receipt of the request, together with the reasons for the delay [GDPR Article 12(3)].

### Answer B
Short: You must respond within one month of receiving the request, although this period may be extended by two further months if the request is complex or if there are multiple requests.
Full: Under the GDPR, you must provide information on action taken on a request under Articles 15 to 22 without undue delay and in any event within one month of receipt of the request [GDPR Article 12(3)]. This period may be extended by two further months where necessary, taking into account the complexity and number of the requests [GDPR Article 12(3)]. If an extension is needed, you must inform the data subject of the extension within one month of receipt of the request, together with the reasons for the delay [GDPR Article 12(3)].

## h003 (lookup)
Question: Our security lead says our executives now personally have to do cybersecurity training and can be held responsible for security failures. Is that true?
Gold citations: NIS2 Article 20(1); NIS2 Article 20(2)
Gold short answer: Yes, for essential and important entities: management must approve and oversee the security measures, can be held liable for infringements, and must follow training.
Gold full answer: Member States shall ensure that the management bodies of essential and important entities approve the cybersecurity risk-management measures taken to comply with Article 21, oversee their implementation and can be held liable for infringements of that Article. This is without prejudice to national liability rules for public institutions, public servants and elected or appointed officials. Member States shall also ensure that members of the management bodies are required to follow training, and shall encourage entities to offer similar training to employees regularly, so that they gain sufficient knowledge and skills to identify risks and assess cybersecurity risk-management practices and their impact on the services provided.
Notes: NIS2 is a directive. The obligations reach entities through national law, which is not in the corpus. Applies only to essential and important entities.

### Answer A
Short: Yes, under NIS2, management bodies must approve cybersecurity measures and can be held liable for infringements, and they are required to undergo specific training to identify risks [NIS2 Article 20(1)][NIS2 Article 20(2)].
Full: Under the NIS2 Directive, which applies through national law, the management bodies of essential and important entities are subject to two key obligations regarding executives:

1. **Liability**: Member States must ensure that management bodies can be held liable for infringements by the entity of the cybersecurity risk-management measures [NIS2 Article 20(1)].
2. **Training**: Member States must ensure that members of the management bodies are required to follow training to gain sufficient knowledge and skills to identify risks and assess cybersecurity risk-management practices [NIS2 Article 20(2)].

The provisions do not cover potential liabilities or duties under national corporate law regarding director duties, nor do they cover mandatory employee training requirements under national labor law. You should check those sources for further details on liability and broader staff training mandates.

### Answer B
Short: Yes, under NIS2, management bodies must approve and oversee cybersecurity measures and can be held liable for infringements, and they are required to undergo specific training on cybersecurity risks [NIS2 Article 20(1)], [NIS2 Article 20(2)].
Full: Under the NIS2 Directive, which applies through national law, the management bodies of essential and important entities are subject to strict governance rules regarding cybersecurity. The management body must approve the cybersecurity risk-management measures taken by the entity, oversee their implementation, and can be held liable for infringements of those requirements [NIS2 Article 20(1)]. Additionally, Member States must ensure that members of these management bodies are required to follow training to gain sufficient knowledge and skills to identify risks and assess cybersecurity risk-management practices [NIS2 Article 20(2)].

While DORA also imposes responsibilities on the management body of financial entities, such as bearing ultimate responsibility for ICT risk and approving the digital operational resilience strategy [DORA Article 5(2)], it specifically mandates that the financial entity develop ICT security awareness programmes and training applicable to all employees and senior management staff [DORA Article 13(6)]. However, the specific requirement for executives to be held liable for security failures and to undergo mandatory governance-focused training is explicitly stated in NIS2 Articles 20(1) and 20(2) [NIS2 Article 20(1)], [NIS2 Article 20(2)].

## h004 (lookup)
Question: Users of our connected fitness device can request their data. Do we also have to hand over the health scores our proprietary algorithm computes from the sensor readings?
Gold citations: Data Act Recital 15
Gold short answer: No, unless you agree otherwise with the user. Insights inferred or derived with proprietary, complex algorithms are outside the access obligation; raw and pre-processed sensor data are in scope.
Gold full answer: Data that are not substantially modified, meaning raw data and data pre-processed to make them understandable and usable, fall within the scope of the Regulation, together with relevant metadata. By contrast, information inferred or derived from such data, which is the outcome of additional investments into assigning values or insights from the data, in particular by means of proprietary, complex algorithms, should not be considered to fall within the scope and should not be subject to the data holder's obligation to make it available to a user or a data recipient, unless otherwise agreed between the user and the data holder.
Notes: Recital question. The answer is stated in Data Act Recital 15 itself, not in an article. Health data may also raise GDPR questions, which are out of scope here.

### Answer A
Short: No, you are not required to provide the health scores because they are derived insights from proprietary algorithms, which are explicitly excluded from the data that must be made available under the Data Act.
Full: Under the Data Act, you are not required to make the health scores available to users. Recital 34 clarifies that information inferred or derived from data, particularly through the use of proprietary, complex algorithms, does not fall within the scope of the Regulation's obligation to make data available [Data Act Recital 15]. The text explicitly states that such derived data 'should not be considered to fall within the scope of this Regulation and consequently should not be subject to the obligation of a data holder to make it available to a user or a data recipient' [Data Act Recital 15]. Health scores computed by your proprietary algorithm from sensor readings fit this description of inferred information derived using proprietary algorithms [Data Act Recital 15]. Therefore, you only need to provide the raw or pre-processed data and relevant metadata, but not the insights derived from them [Data Act Recital 15].

### Answer B
Short: No, you are not required to hand over health scores computed by proprietary algorithms, as these are considered inferred information outside the scope of the Data Act's data sharing obligations.
Full: Under the Data Act, you are not required to make available data that is inferred or derived from raw sensor data through proprietary, complex algorithms [Data Act Recital 15]. The regulation explicitly states that information derived by means of sensor fusion or other proprietary algorithms, which involves additional investments into assigning values or insights, should not be considered to fall within the scope of the Regulation and consequently should not be subject to the obligation to make it available to a user or a data recipient [Data Act Recital 15]. This exclusion applies unless you have otherwise agreed with the user to provide such derived data [Data Act Recital 15]. The Data Act only requires making available product data and related service data, which includes raw source data and pre-processed data necessary for interpretation, but excludes insights derived via proprietary software [Data Act Recital 15].

## h005 (lookup)
Question: We use a high-risk AI system from a vendor. How long do we have to keep the logs it generates?
Gold citations: AI Act Article 26(6)
Gold short answer: At least six months, for the logs under your control, unless other EU or national law, in particular data protection law, says otherwise.
Gold full answer: Deployers of high-risk AI systems shall keep the logs automatically generated by the system, to the extent such logs are under their control, for a period appropriate to the intended purpose of the system, of at least six months, unless provided otherwise in applicable Union or national law, in particular Union law on the protection of personal data. Deployers that are financial institutions subject to internal governance requirements under Union financial services law shall maintain the logs as part of the documentation kept under that law.
Notes: Tests the deployer duty, not the provider's record-keeping duty in Article 12. Keeps the 'under their control' and financial institution conditions.

### Answer A
Short: You must keep the logs for at least six months, unless applicable Union or national law provides otherwise.
Full: As a deployer of a high-risk AI system, you are obligated to keep the automatically generated logs that are under your control [AI Act Article 26(6)]. The retention period must be appropriate to the intended purpose of the system and is set for at least six months [AI Act Article 26(6)]. This requirement applies unless provided otherwise in applicable Union or national law, particularly in Union law on the protection of personal data [AI Act Article 26(6)]. If you are a financial institution subject to Union financial services law regarding internal governance, you must maintain these logs as part of the documentation kept under that relevant law [AI Act Article 26(6)].

### Answer B
Short: You must keep the logs for at least six months, unless applicable Union or national law provides otherwise.
Full: As a deployer of a high-risk AI system, you are required to keep the automatically generated logs for a period appropriate to the intended purpose of the system, which must be at least six months [AI Act Article 26(6)]. This obligation applies only to the extent that such logs are under your control [AI Act Article 26(6)]. However, this minimum retention period is subject to applicable Union or national law, particularly Union law on the protection of personal data, which may provide otherwise [AI Act Article 26(6)].

## h006 (definition)
Question: Under the EU network security rules, what is a 'near miss', and how is it different from an incident?
Gold citations: NIS2 Article 6(5); NIS2 Article 6(6)
Gold short answer: A near miss is an event that could have compromised data or services but was prevented or did not happen; an incident is one that actually compromised them.
Gold full answer: A 'near miss' is an event that could have compromised the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems, but that was successfully prevented from materialising or that did not materialise. An 'incident' is an event compromising the availability, authenticity, integrity or confidentiality of such data or services.
Notes: NIS2 Article 6 uses numbered definitions, cited as paragraphs.

### Answer A
Short: A near miss is an event that could have compromised data or services but was successfully prevented from materialising [NIS2 Article 6(5)], whereas an incident is an event that actually compromises the availability, authenticity, integrity or confidentiality of data or services [NIS2 Article 6(6)].
Full: Under NIS2, a 'near miss' is defined as an event that could have compromised the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems, but that was successfully prevented from materialising or that did not materialise [NIS2 Article 6(5)].

In contrast, an 'incident' is defined as an event compromising the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems [NIS2 Article 6(6)].

The key difference is that a near miss did not result in actual compromise because it was prevented, while an incident involves an actual compromise of data or services.

### Answer B
Short: A near miss is an event that could have compromised data or services but was successfully prevented from materialising, whereas an incident is an event that has actually compromised the availability, authenticity, integrity or confidentiality of data or services.
Full: Under NIS2, a 'near miss' is defined as an event that could have compromised the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems, but that was successfully prevented from materialising or that did not materialise [NIS2 Article 6(5)]. In contrast, an 'incident' means an event compromising the availability, authenticity, integrity or confidentiality of stored, transmitted or processed data or of the services offered by, or accessible via, network and information systems [NIS2 Article 6(6)]. The key difference is that a near miss does not result in actual compromise because it was prevented or did not materialise, while an incident involves an actual compromise.

## h007 (definition)
Question: We're a payments company. Our hardware vendor only supports us by pushing firmware updates. Does that count as an 'ICT service' under the financial sector resilience rules?
Gold citations: DORA Article 3(21)
Gold short answer: Yes. ICT services include hardware services where the hardware provider gives technical support through software or firmware updates.
Gold full answer: 'ICT services' means digital and data services provided through ICT systems to one or more internal or external users on an ongoing basis, including hardware as a service and hardware services which includes the provision of technical support via software or firmware updates by the hardware provider, excluding traditional analogue telephone services.
Notes: Tests the exact inclusion of firmware update support and the analogue telephone exclusion. DORA Article 3 uses numbered definitions, cited as paragraphs.

### Answer A
Short: Yes, it counts as an ICT service because DORA explicitly includes hardware services involving technical support via software or firmware updates.
Full: Yes, this arrangement counts as an 'ICT service' under the Digital Operational Resilience Act (DORA). According to Article 3(21), the definition of 'ICT services' includes 'hardware services which includes the provision of technical support via software or firmware updates by the hardware provider' [DORA Article 3(21)]. Recital 35 further clarifies that this definition is broad and encompasses digital and data services provided through ICT systems on an ongoing basis, excluding only traditional analogue telephone services [DORA Recital 35].

### Answer B
Short: Yes, it counts as an ICT service because DORA explicitly includes hardware services involving technical support via firmware updates in its definition.
Full: Yes, this arrangement counts as an 'ICT service' under the Digital Operational Resilience Act (DORA). According to Article 3(21), 'ICT services' include hardware services which encompass the provision of technical support via software or firmware updates by the hardware provider [DORA Article 3(21)]. This broad interpretation is supported by Recital 35, which states that the definition should be understood broadly to encompass digital and data services provided on an ongoing basis, excluding only traditional analogue telephone services [DORA Recital 35]. Since your vendor provides ongoing support through firmware updates, it falls within this definition.

## h008 (definition)
Question: What counts as a 'serious incident' for an AI system?
Gold citations: AI Act Article 3(49)
Gold short answer: An incident or malfunction that directly or indirectly leads to death or serious harm to health, serious and irreversible disruption of critical infrastructure, a breach of EU fundamental rights obligations, or serious harm to property or the environment.
Gold full answer: 'Serious incident' means an incident or malfunctioning of an AI system that directly or indirectly leads to any of the following: (a) the death of a person, or serious harm to a person's health; (b) a serious and irreversible disruption of the management or operation of critical infrastructure; (c) the infringement of obligations under Union law intended to protect fundamental rights; (d) serious harm to property or the environment.
Notes: Vague question with no act named. The answer must list all four outcomes. Do not confuse with the NIS2 or DORA incident definitions.

### Answer A
Short: A serious incident is defined as an incident or malfunctioning of an AI system that directly or indirectly leads to death or serious health harm, serious and irreversible disruption of critical infrastructure, infringement of fundamental rights obligations, or serious harm to property or the environment.
Full: According to Article 3, point (49), a 'serious incident' means an incident or malfunctioning of an AI system that directly or indirectly leads to any of the following: (a) the death of a person, or serious harm to a person's health; (b) a serious and irreversible disruption of the management or operation of critical infrastructure; (c) the infringement of obligations under Union law intended to protect fundamental rights; (d) serious harm to property or the environment [AI Act Article 3(49)]. For high-risk AI systems that are safety components of devices or are themselves devices covered by Regulations (EU) 2017/745 and (EU) 2017/746, the notification of serious incidents is limited to those referred to in Article 3, point (49)(c) [AI Act Article 73(10)]. Similarly, for high-risk AI systems referred to in Annex III that are placed on the market or put into service by providers subject to equivalent Union legislative reporting obligations, the notification is limited to those referred to in Article 3, point (49)(c) [AI Act Article 73(9)].

### Answer B
Short: A serious incident is defined as an incident or malfunctioning of an AI system that directly or indirectly leads to death or serious health harm, serious and irreversible disruption of critical infrastructure, infringement of fundamental rights obligations, or serious harm to property or the environment.
Full: According to Article 3(49) of the AI Act, a 'serious incident' means an incident or malfunctioning of an AI system that directly or indirectly leads to any of the following outcomes [AI Act Article 3(49)]:

(a) the death of a person, or serious harm to a person's health [AI Act Article 3(49)];
(b) a serious and irreversible disruption of the management or operation of critical infrastructure [AI Act Article 3(49)];
(c) the infringement of obligations under Union law intended to protect fundamental rights [AI Act Article 3(49)];
(d) serious harm to property or the environment [AI Act Article 3(49)].

## h009 (identifier)
Question: What measures does GDPR Article 32(1) list for security of processing?
Gold citations: GDPR Article 32(1)
Gold short answer: Pseudonymisation and encryption, ongoing confidentiality, integrity, availability and resilience, timely restoration after an incident, and regular testing of the measures, as appropriate to the risk.
Gold full answer: Taking into account the state of the art, the costs of implementation, the nature, scope, context and purposes of processing and the risk to the rights and freedoms of natural persons, the controller and the processor shall implement appropriate technical and organisational measures to ensure a level of security appropriate to the risk, including as appropriate: (a) the pseudonymisation and encryption of personal data; (b) the ability to ensure the ongoing confidentiality, integrity, availability and resilience of processing systems and services; (c) the ability to restore the availability and access to personal data in a timely manner in the event of a physical or technical incident; (d) a process for regularly testing, assessing and evaluating the effectiveness of the technical and organisational measures.
Notes: The list is not exhaustive ('inter alia as appropriate'). The answer should say the measures depend on risk.

### Answer A
Short: GDPR Article 32(1) lists pseudonymisation and encryption, ensuring ongoing confidentiality, integrity, availability and resilience, the ability to restore data after an incident, and a process for regularly testing security measures.
Full: According to GDPR Article 32(1), controllers and processors must implement appropriate technical and organisational measures to ensure a level of security appropriate to the risk, taking into account the state of the art, implementation costs, and the nature, scope, context, and purposes of processing [GDPR Article 32(1)]. These measures include, as appropriate: (a) the pseudonymisation and encryption of personal data; (b) the ability to ensure the ongoing confidentiality, integrity, availability and resilience of processing systems and services; (c) the ability to restore the availability and access to personal data in a timely manner in the event of a physical or technical incident; and (d) a process for regularly testing, assessing and evaluating the effectiveness of technical and organisational measures for ensuring the security of the processing [GDPR Article 32(1)].

### Answer B
Short: GDPR Article 32(1) lists four specific measures: pseudonymisation and encryption; ensuring ongoing confidentiality, integrity, availability and resilience; restoring access after incidents; and regularly testing security measures.
Full: GDPR Article 32(1) requires controllers and processors to implement appropriate technical and organisational measures to ensure a level of security appropriate to the risk, taking into account the state of the art, costs, nature, scope, context, purposes of processing, and risks to rights and freedoms [GDPR Article 32(1)]. The provision lists the following measures as appropriate examples:

(a) the pseudonymisation and encryption of personal data [GDPR Article 32(1)]; 
(b) the ability to ensure the ongoing confidentiality, integrity, availability and resilience of processing systems and services [GDPR Article 32(1)]; 
(c) the ability to restore the availability and access to personal data in a timely manner in the event of a physical or technical incident [GDPR Article 32(1)]; 
(d) a process for regularly testing, assessing and evaluating the effectiveness of technical and organisational measures for ensuring the security of the processing [GDPR Article 32(1)].

## h010 (identifier)
Question: Under Data Act Article 32, when may a cloud provider give a non-EU court or authority access to non-personal data held in the EU?
Gold citations: Data Act Article 32(2); Data Act Article 32(3)
Gold short answer: Only if the order is based on an international agreement with the EU or a Member State, or, without one, if the foreign legal system meets three safeguards on reasons, review and the provider's interests.
Gold full answer: A third-country court decision or administrative decision requiring a provider of data processing services to transfer or give access to non-personal data held in the Union is recognised or enforceable only if based on an international agreement, such as a mutual legal assistance treaty, in force between the requesting third country and the Union or a Member State. Without such an agreement, where compliance would risk a conflict with Union or national law, transfer or access is allowed only where: (a) the third-country system requires the reasons and proportionality of the decision to be set out and requires it to be specific, for instance by establishing a sufficient link to certain suspected persons or infringements; (b) the addressee's reasoned objection is subject to review by a competent third-country court; and (c) that court is empowered to take duly into account the relevant legal interests of the provider of the data protected by Union or national law. The addressee may ask the competent national body for an opinion, and may reject the request if it gets no reply within one month or if the opinion concludes the conditions are not met.
Notes: Applies to non-personal data only. Transfers of personal data fall under GDPR Chapter V, which this question does not cover.

### Answer A
Short: A cloud provider may grant access only if there is an international agreement (such as a mutual legal assistance treaty) between the third country and the EU or a Member State, or, in the absence of such an agreement, if specific procedural safeguards regarding proportionality, review, and legal interests are met.
Full: Under Data Act Article 32, a provider of data processing services may allow access to or transfer of non-personal data held in the Union to a third-country authority under two distinct scenarios:

1. **Based on an International Agreement**: Access is permissible if the decision or judgment is based on an international agreement, such as a mutual legal assistance treaty, in force between the requesting third country and the Union, or any such agreement between the requesting third country and a Member State [Data Act Article 32(2)].

2. **In the Absence of an International Agreement**: If no such agreement exists, access may take place only if all of the following conditions are met:
   - The third-country system requires the reasons and proportionality of the decision or judgment to be set out and requires the decision to be specific in character (e.g., establishing a sufficient link to certain suspected persons or infringements) [Data Act Article 32(3)].
   - The reasoned objection of the addressee is subject to a review by a competent third-country court or tribunal [Data Act Article 32(3)].
   - The competent third-country court or tribunal issuing the decision or reviewing the administrative authority's decision is empowered under that third country's law to take duly into account the relevant legal interests of the provider protected by Union law or the national law of the relevant Member State [Data Act Article 32(3)].

Additionally, if these conditions are met, the provider must provide only the minimum amount of data permissible in response to the request [Data Act Article 32(4)]. The provider must also inform the customer about the existence of the request before complying, unless the request serves law enforcement purposes and for as long as necessary to preserve the effectiveness of that activity [Data Act Article 32(5)].

### Answer B
Short: A cloud provider may only grant access if there is an international agreement (such as a mutual legal assistance treaty) between the third country and the EU or a Member State, or, in the absence of such an agreement, if strict procedural safeguards regarding proportionality, specificity, and judicial review are met.
Full: Under Data Act Article 32, a provider of data processing services may give access to non-personal data held in the Union to a third-country court, tribunal, or administrative authority only under the following conditions:

1. **Based on an International Agreement**: The decision or judgment must be based on an international agreement, such as a mutual legal assistance treaty, in force between the requesting third country and the Union, or between the requesting third country and a Member State [Data Act Article 32(2)].

2. **In the Absence of an International Agreement**: If no such agreement exists, access is permitted only if compliance with the third-country decision would not put the provider in conflict with Union law or the national law of the relevant Member State, AND the following three conditions are met:
   (a) The third-country system requires the reasons and proportionality of the decision to be set out, and the decision must be specific in character (e.g., establishing a sufficient link to certain suspected persons or infringements) [Data Act Article 32(3)].
   (b) The reasoned objection of the addressee is subject to review by a competent third-country court or tribunal [Data Act Article 32(3)].
   (c) The competent third-country court or tribunal issuing or reviewing the decision is empowered under that country's law to take duly into account the relevant legal interests of the provider protected by Union law or the national law of the relevant Member State [Data Act Article 32(3)].

Additionally, if these conditions are met, the provider must provide only the minimum amount of data permissible in response to the request [Data Act Article 32(4)]. The provider must also inform the customer about the existence of the request before complying, unless the request serves law enforcement purposes and for as long as necessary to preserve the effectiveness of that activity [Data Act Article 32(5)].

## h011 (identifier)
Question: Which sectors are listed in NIS2 Annex II?
Gold citations: NIS2 Annex II
Gold short answer: Postal and courier services, waste management, chemicals, food, manufacturing, digital providers and research.
Gold full answer: Annex II, 'Other critical sectors', lists: 1. postal and courier services; 2. waste management; 3. manufacture, production and distribution of chemicals; 4. production, processing and distribution of food; 5. manufacturing, covering medical devices and in vitro diagnostic medical devices, computer, electronic and optical products, electrical equipment, machinery and equipment n.e.c., motor vehicles, trailers and semi-trailers, and other transport equipment; 6. digital providers, covering online marketplaces, online search engines and social networking services platforms; 7. research organisations.
Notes: Annex II is a table without numbered paragraphs in the parsed text, so it is cited at annex level. The parsed table drops the '5. Manufacturing' sector label.

### Answer A
Short: NIS2 Annex II lists postal and courier services, waste management, the manufacture/production/distribution of chemicals, food production/processing/distribution, specific manufacturing subsectors (medical devices, computer/electronic/optical products, electrical equipment, machinery, motor vehicles, other transport equipment), digital providers, and research organisations.
Full: NIS2 Annex II lists the following sectors and types of entities [NIS2 Annex II]:

1. Postal and courier services: Postal service providers as defined in Article 2, point (1a), of Directive 97/67/EC, including providers of courier services [NIS2 Annex II].
2. Waste management: Undertakings carrying out waste management as defined in Article 3, point (9), of Directive 2008/98/EC, excluding undertakings for whom waste management is not their principal economic activity [NIS2 Annex II].
3. Manufacture, production and distribution of chemicals: Undertakings carrying out the manufacture of substances and the distribution of substances or mixtures, as referred to in Article 3, points (9) and (14), of Regulation (EC) No 1907/2006, and undertakings carrying out the production of articles, as defined in Article 3, point (3), of that Regulation, from substances or mixtures [NIS2 Annex II].
4. Production, processing and distribution of food: Food businesses as defined in Article 3, point (2), of Regulation (EC) No 178/2002 which are engaged in wholesale distribution and industrial production and processing [NIS2 Annex II].
5. Manufacturing subsectors:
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

### Answer B
Short: NIS2 Annex II lists postal and courier services, waste management, manufacture/production/distribution of chemicals, food production/processing/distribution, specific manufacturing subsectors (medical devices, computer/electronic/optical products, electrical equipment, machinery, motor vehicles, other transport equipment), digital providers, and research organisations.
Full: NIS2 Annex II lists the following sectors and types of entities:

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

## h012 (version)
Question: Our image generator has been live since 2025. When do we have to start marking its outputs as AI-generated in a machine-readable way?
Gold citations: AI Act Article 111(4); AI Act Article 50(2)
Gold short answer: By 2 December 2026, because the system was on the market before 2 August 2026.
Gold full answer: Providers of AI systems, including general-purpose AI systems, generating synthetic audio, image, video or text content that were placed on the market before 2 August 2026 shall take the necessary steps to comply with Article 50(2) by 2 December 2026. Article 50(2) requires providers to ensure that outputs are marked in a machine-readable format and detectable as artificially generated or manipulated, with technical solutions that are effective, interoperable, robust and reliable as far as technically feasible. The obligation does not apply to the extent the system performs an assistive function for standard editing or does not substantially alter the input data or its semantics, or where authorised by law for criminal law enforcement purposes.
Notes: Depends on the transitional rule added by the Digital Omnibus on AI. A model without the amended text will likely answer 2 August 2026.

### Answer A
Short: You must comply by 2 December 2026.
Full: Under the AI Act, providers of AI systems generating synthetic image content that were placed on the market before 2 August 2026 must take necessary steps to comply with Article 50(2) by 2 December 2026 [AI Act Article 111(4)]. Article 50(2) requires these providers to ensure that outputs are marked in a machine-readable format and detectable as artificially generated or manipulated, provided this is technically feasible [AI Act Article 50(2)].

### Answer B
Short: You must comply by 2 December 2026.
Full: Under the AI Act, providers of AI systems generating synthetic image content that were placed on the market before 2 August 2026 must take necessary steps to comply with Article 50(2) by 2 December 2026 [AI Act Article 111(4)]. Article 50(2) requires these providers to ensure that outputs are marked in a machine-readable format and detectable as artificially generated or manipulated, provided this is technically feasible [AI Act Article 50(2)].

## h013 (version)
Question: By when must each EU country have an AI regulatory sandbox up and running that startups can apply to?
Gold citations: AI Act Article 57(1)
Gold short answer: 2 August 2027.
Gold full answer: Member States shall ensure that their competent authorities establish at least one AI regulatory sandbox at national level, which shall be operational by 2 August 2027. The sandbox may be established jointly with the competent authorities of other Member States. The obligation may also be fulfilled by participating in an existing sandbox in so far as that participation provides an equivalent level of national coverage.
Notes: The original 2024 text set 2 August 2026. The Digital Omnibus on AI moved it to 2 August 2027. The old date is a fact from outside the corpus.

### Answer A
Short: Each EU country must have at least one AI regulatory sandbox operational by 2 August 2027 [AI Act Article 57(1)], with SMEs including start-ups having priority access if they meet eligibility conditions [AI Act Article 62(1)].
Full: Member States are required to ensure that their competent authorities establish at least one AI regulatory sandbox at the national level, which must be operational by 2 August 2027 [AI Act Article 57(1)]. These sandboxes must provide SMEs, including start-ups, with priority access, provided they fulfil the eligibility conditions and selection criteria [AI Act Article 62(1)]. Additionally, the detailed arrangements for these sandboxes must ensure that access is free of charge for SMEs, including start-ups [AI Act Article 58(2)], and that procedures are simple and easily intelligible to facilitate their participation [AI Act Article 58(2)].

### Answer B
Short: Each EU country must have at least one AI regulatory sandbox operational by 2 August 2027.
Full: Member States shall ensure that their competent authorities establish at least one AI regulatory sandbox at national level, which shall be operational by 2 August 2027 [AI Act Article 57(1)]. These sandboxes are open to any applying provider or prospective provider of an AI system who fulfils eligibility and selection criteria, which shall be transparent and fair [AI Act Article 58(2)]. Furthermore, Member States must provide SMEs, including start-ups, with priority access to the AI regulatory sandboxes, to the extent that they fulfil the eligibility conditions and selection criteria [AI Act Article 62(1)].

## h014 (version)
Question: We're adding an AI module to an industrial machine. It only tunes energy use and throughput. Does that make it a safety component, and so high-risk?
Gold citations: AI Act Article 6(1); AI Act Article 6(1a); AI Act Article 6(1b)
Gold short answer: No, not on that basis, as long as it is used only for performance optimisation. But if its failure or malfunction would endanger health and safety, it counts as a safety component.
Gold full answer: An AI system linked to a product under Annex I is high-risk where it is a safety component of the product, or is itself the product, and the product must undergo a third-party conformity assessment. AI systems that are solely used for non-safety related aspects of user assistance, performance optimisation, service efficiency, automation or convenience or quality control do not qualify as safety components. Notwithstanding that, AI systems the failure or malfunctioning of which would endanger health and safety shall qualify as safety components.
Notes: Article 6(1a) and (1b) were added by the Digital Omnibus on AI. Tests both the exclusion and the health and safety exception.

### Answer A
Short: No, the AI system is not considered a safety component because it is used solely for performance optimisation and service efficiency.
Full: Based on the provided provisions, the AI module is not classified as a safety component. Article 6(1a) explicitly states that AI systems that are solely used for non-safety related aspects of user assistance, performance optimisation, service efficiency, automation or convenience or quality control shall not qualify as safety components [AI Act Article 6(1a)]. Since your module only tunes energy use and throughput, it falls under performance optimisation and service efficiency. Consequently, it does not meet the criteria to be considered a high-risk AI system based on being a safety component under Article 6(1) [AI Act Article 6(1)] or Annex III point 2 [AI Act Annex III, point 2].

### Answer B
Short: No, the AI system is not considered a safety component because it is used solely for performance optimisation and service efficiency, which explicitly excludes it from being classified as a safety component under the AI Act.
Full: Based on the provided provisions, the AI module is **not** considered a safety component and therefore does not qualify as high-risk under the specific rules for safety components.

Article 6(1a) of the AI Act explicitly states that AI systems that are solely used for non-safety related aspects such as "performance optimisation, service efficiency, automation or convenience" shall **not** qualify as safety components [AI Act Article 6(1a)]. Since your module only tunes energy use and throughput, it falls under these exclusions.

Consequently, the system would not be classified as high-risk based on being a safety component. However, to fully determine if it is high-risk under other criteria (such as Article 6(1)(a) and (b) regarding Union harmonisation legislation or Annex III categories), one would need to know if the industrial machine itself is covered by specific EU product safety laws requiring third-party conformity assessment [AI Act Article 6(1)], or if it falls into other high-risk categories listed in Annex III (e.g., critical infrastructure under point 2, which requires the AI to be a safety component for management/operation of that infrastructure [AI Act Annex III, point 2]). The provided provisions do not confirm if the machine meets those other criteria.

## h015 (cross_act)
Question: We're rolling out a vendor's high-risk AI system that will process customer personal data. Do we need a data protection impact assessment, and can we use anything the vendor gives us for it?
Gold citations: AI Act Article 26(9); GDPR Article 35(1)
Gold short answer: Yes, if the processing is likely to result in a high risk, and you must use the information the vendor provides with the system when you do the assessment.
Gold full answer: Under the GDPR, where a type of processing, in particular using new technologies, is likely to result in a high risk to the rights and freedoms of natural persons, the controller shall carry out a data protection impact assessment before the processing. Under the AI Act, where applicable, deployers of high-risk AI systems shall use the information provided by the provider under Article 13 (transparency and instructions for use) to comply with that obligation.
Notes: Needs both acts. The AI Act does not create the DPIA duty. It points deployers to the provider's information for the GDPR assessment.

### Answer A
Short: Yes, you likely need to carry out a data protection impact assessment if the processing is likely to result in a high risk to rights and freedoms, and you can use information provided by the vendor under Article 13 of the AI Act to help comply with this obligation.
Full: Under the GDPR, you are required to carry out a data protection impact assessment prior to processing if the type of processing is likely to result in a high risk to the rights and freedoms of natural persons [GDPR Article 35(1)]. This requirement applies in particular where there is systematic and extensive evaluation based on automated processing producing legal or similarly significant effects, large-scale processing of special categories of data or criminal conviction data, or systematic monitoring of publicly accessible areas on a large scale [GDPR Article 35(3)].

As a deployer of a high-risk AI system under the AI Act, you must use the information provided by the provider under Article 13 of that Regulation to comply with your obligation to carry out this data protection impact assessment [AI Act Article 26(9)]. Additionally, if you are conducting a fundamental rights impact assessment as required for certain high-risk AI systems, you may include cross-references to or relevant parts of the data protection impact assessment in that assessment [AI Act Article 27(4)], and the AI Office template may facilitate including these cross-references [AI Act Article 27(5)].

### Answer B
Short: Yes, you likely need a data protection impact assessment if the processing involves automated decision-making with legal effects, large-scale special category data, or systematic public monitoring [GDPR Article 35(3)], and you can use information provided by the vendor to help comply with this obligation [AI Act Article 26(9)].
Full: Under the AI Act, deployers of high-risk AI systems must use the information provided under Article 13 of that Regulation to comply with their obligation to carry out a data protection impact assessment (DPIA) under GDPR Article 35 or Directive 2016/680 Article 27 [AI Act Article 26(9)]. This means you can and should use the information supplied by the vendor (the provider) to fulfill this requirement.

Whether you actually need to conduct a DPIA depends on the specific nature of your processing under GDPR Article 35(1). You must carry out a DPIA prior to processing if it is likely to result in a high risk to the rights and freedoms of natural persons [GDPR Article 35(1)]. Specifically, a DPIA is required in particular for:
(a) systematic and extensive evaluation based on automated processing (including profiling) that produces legal effects or similarly significantly affects the person; [GDPR Article 35(3)](a)
(b) large-scale processing of special categories of data (Article 9(1)) or criminal conviction data (Article 10); [GDPR Article 35(3)](b)
(c) systematic monitoring of a publicly accessible area on a large scale. [GDPR Article 35(3)](c)

If your vendor provides the necessary information under Article 13, you use that to perform this assessment [AI Act Article 26(9)]. If any obligations for the fundamental rights impact assessment under the AI Act are already met by the DPIA, you may include cross-references or relevant parts of the DPIA in the fundamental rights assessment [AI Act Article 27(4)], and the AI Office template may facilitate including these cross-references [AI Act Article 27(5)].

The provisions do not cover national law on liability for damages caused by AI or data breaches, nor national procedural rules for submitting or conducting impact assessments. You should check that national law.

## h016 (cross_act)
Question: A security failure leaked customer data. We're covered by the EU cybersecurity rules for essential entities. Can we be fined both by the data protection authority and by the cybersecurity authority for the same thing?
Gold citations: NIS2 Article 35(2); GDPR Article 58(2)(i)
Gold short answer: No. If the data protection authority fines you for it, the cybersecurity authority cannot also fine you for the same conduct, though it can still take other enforcement measures.
Gold full answer: Where a data protection supervisory authority imposes an administrative fine under GDPR Article 58(2), point (i), the NIS2 competent authorities shall not impose an administrative fine under NIS2 Article 34 for an infringement arising from the same conduct. The competent authorities may, however, impose the enforcement measures in NIS2 Article 32(4), points (a) to (h), Article 32(5) and Article 33(4), points (a) to (g).
Notes: The bar works one way: it applies when the GDPR authority has fined. It does not say the GDPR authority must hold back if the NIS2 authority acts first.

### Answer A
Short: No, you cannot be fined by both authorities for the same conduct; if the Data Protection Authority imposes a fine under GDPR, the NIS2 competent authority is prohibited from imposing an administrative fine for the same incident.
Full: Under NIS2, Article 35(2), where supervisory authorities (as referred to in GDPR Article 55 or 56) impose an administrative fine pursuant to GDPR Article 58(2), point (i), the competent authorities under NIS2 shall not impose an administrative fine pursuant to NIS2 Article 34 for an infringement arising from the same conduct [NIS2 Article 35(2)]. However, the NIS2 competent authorities may still impose enforcement measures provided for in NIS2 Article 32(4), points (a) to (h), NIS2 Article 32(5), and NIS2 Article 33(4), points (a) to (g) [NIS2 Article 35(2)]. These measures include warnings, binding instructions, orders to cease conduct, orders to comply with cybersecurity risk-management measures or reporting obligations, orders to inform affected persons, orders to implement audit recommendations, designation of a monitoring officer, and public disclosure of infringements [NIS2 Article 32(4)]. Additionally, Member States may provide for the power to impose periodic penalty payments to compel an entity to cease an infringement in accordance with a prior decision of the competent authority [NIS2 Article 34(6)]. NIS2 is a directive, so these obligations apply through national law.

### Answer B
Short: No, you cannot be fined by both authorities for the same conduct, because if a data protection authority imposes a fine under GDPR Article 83, the cybersecurity competent authority is prohibited from imposing an administrative fine under NIS2 Article 34 for the same infringement.
Full: Under the provided provisions, you cannot be fined by both the data protection authority and the cybersecurity authority for the same conduct. 

If the security failure constitutes a personal data breach, the competent authorities (cybersecurity) must inform the supervisory authorities (data protection) [NIS2 Article 35(1)]. If the supervisory authorities impose an administrative fine pursuant to GDPR Article 58(2), point (i), the competent authorities shall not impose an administrative fine pursuant to NIS2 Article 34 for an infringement arising from the same conduct [NIS2 Article 35(2)]. 

However, even if no fine is imposed by the cybersecurity authority due to this rule, the competent authorities may still impose enforcement measures provided for in NIS2 Article 32(4), points (a) to (h), and Article 32(5) [NIS2 Article 35(2)]. These measures include warnings, binding instructions, orders to remedy deficiencies, orders to cease conduct, orders to implement audit recommendations, designation of a monitoring officer, orders to make public aspects of infringements, and temporary suspension of certifications or authorizations [NIS2 Article 32(4)], [NIS2 Article 32(5)].

The provisions do not cover national procedural law regarding the coordination of administrative penalties or national law on the principle of ne bis in idem (double jeopardy) in administrative matters.

## h017 (cross_act)
Question: We're an investment firm moving a critical workload off our cloud provider. What do we need to have in place for the exit, and how long does the provider have to support the move?
Gold citations: DORA Article 28(8); Data Act Article 25(2)(a); Data Act Article 25(2)(d); Data Act Article 25(4)
Gold short answer: You need a documented, tested exit plan; the provider must complete the switch within 30 calendar days after a notice period of at most two months, or up to seven months if 30 days is technically unfeasible.
Gold full answer: For ICT services supporting critical or important functions, financial entities shall put in place exit strategies and be able to exit without disruption to business activities, without limiting regulatory compliance and without detriment to the continuity and quality of services to clients. Exit plans shall be comprehensive, documented, sufficiently tested and reviewed periodically. Financial entities shall identify alternative solutions, develop transition plans to move the services and data to alternative providers or in-house, and keep contingency measures. Under the Data Act, the cloud contract must allow the customer to switch or port all exportable data and digital assets without undue delay and in any event within a mandatory maximum transitional period of 30 calendar days, which starts after a maximum notice period of no more than two months. During the transition the provider must give reasonable assistance, maintain business continuity, inform of known continuity risks and keep a high level of security. Where 30 days is technically unfeasible, the provider must notify the customer within 14 working days of the switching request, justify it, and propose an alternative transitional period of no more than seven months, with service continuity ensured.
Notes: DORA sets the financial entity's own duties; the Data Act sets the provider's contract duties. The provider duties in Data Act Article 25(2)(a) are in sub-points (i) to (iv).

### Answer A
Short: As an investment firm, you must have a comprehensive, tested exit strategy that ensures business continuity and regulatory compliance [DORA Article 28(8)]. The cloud provider must support the switching process within a maximum transitional period of 30 calendar days, or up to seven months if technically unfeasible [Data Act Article 25(2)], [Data Act Article 25(4)].
Full: As an investment firm, you are subject to the Digital Operational Resilience Act (DORA) because you are a financial entity using ICT services for critical functions. The Data Act also applies to your contractual relationship with the data processing service provider.

**Exit Strategy Requirements (DORA)**
You must put in place an exit strategy that takes into account risks such as provider failure, deterioration of service quality, or business disruption [DORA Article 28(8)]. This strategy must ensure you can exit without:
(a) disruption to your business activities;
(b) limiting compliance with regulatory requirements; or
(c) detriment to the continuity and quality of services provided to clients [DORA Article 28(8)].

Your exit plan must be comprehensive, documented, sufficiently tested, and reviewed periodically [DORA Article 28(8)]. You must identify alternative solutions and develop transition plans to securely and integrally transfer contracted ICT services and relevant data to alternative providers or in-house solutions [DORA Article 28(8)]. Additionally, you must have appropriate contingency measures in place to maintain business continuity [DORA Article 28(8)].

**Contractual Provisions (DORA)**
Your contractual arrangements must include specific provisions to support this exit, including:
(a) full service level descriptions with precise performance targets; [DORA Article 30(3)]
(b) notice periods and reporting obligations regarding material impacts on service provision; [DORA Article 30(3)]
(c) requirements for the provider to implement business contingency plans and ICT security measures; [DORA Article 30(3)]
(d) the obligation of the provider to cooperate in your TLPT (Threat-Led Penetration Test); [DORA Article 30(3)]
(e) your right to monitor the provider's performance, including unrestricted rights of access, inspection, and audit by you or appointed third parties, and cooperation during audits by competent authorities; [DORA Article 30(3)]
(f) exit strategies that include a mandatory adequate transition period allowing you to migrate to another provider or in-house solutions while the provider continues services to reduce disruption risk; [DORA Article 30(3)]
(g) where feasible as a microenterprise, rights can be delegated to an independent third party appointed by the provider. [DORA Article 30(3)]

**Switching Support and Timelines (Data Act)**
The provider of data processing services must support your exit strategy by providing all relevant information [Data Act Article 25(2)]. Specifically, the contract must include clauses allowing you to switch to a different provider or on-premises infrastructure without undue delay [Data Act Article 25(2)].

The provider must provide reasonable assistance during the switching process and act with due care to maintain business continuity [Data Act Article 25(2)]. The mandatory maximum transitional period for this support is **30 calendar days**, initiated after the maximum notice period (which cannot exceed two months) [Data Act Article 25(2)]. During this 30-day period, the provider must:
(i) provide reasonable assistance; [Data Act Article 25(2)]
(ii) act with due care to maintain business continuity and continue service provision; [Data Act Article 25(2)]
(iii) provide clear information on known risks to continuity; [Data Act Article 25(2)]; and
(iv) ensure a high level of security is maintained throughout the process [Data Act Article 25(2)].

If the 30-day transitional period is technically unfeasible, the provider must notify you within 14 working days of the request, justify the unfeasibility, and indicate an alternative transitional period that **shall not exceed seven months** [Data Act Article 25(4)]. Service continuity must be ensured throughout this alternative period [Data Act Article 25(4)].

The provider must also provide information on available switching procedures, data formats, and technical limitations [Data Act Article 26], and ensure the exportable data (input/output data generated by your use) is available in machine-readable formats [Data Act Article 26].

### Answer B
Short: As an investment firm, you must have a comprehensive, documented, and tested exit strategy that ensures business continuity and regulatory compliance [DORA Article 28(8)]; the cloud provider must support this transition within a maximum transitional period of 30 calendar days, or up to seven months if technically unfeasible [Data Act Article 25(2)], [Data Act Article 25(4)].
Full: As an investment firm, you are a financial entity subject to DORA. You must put in place exit strategies for ICT services supporting critical or important functions [DORA Article 28(8)]. These strategies must be comprehensive, documented, sufficiently tested, and reviewed periodically [DORA Article 28(8)]. They must take into account risks such as provider failure, service deterioration, or business disruption [DORA Article 28(8)]. You must ensure you can exit without disrupting your business activities, limiting regulatory compliance, or harming service continuity for clients [DORA Article 28(8)]. Additionally, you must identify alternative solutions and develop transition plans to securely and integrally transfer contracted ICT services and relevant data to alternative providers or in-house solutions [DORA Article 28(8)]. You must also have appropriate contingency measures to maintain business continuity [DORA Article 28(8)].

Regarding the provider's support, under the Data Act, the contract with your cloud provider (provider of data processing services) must include clauses allowing you to switch to a different provider or on-premises infrastructure [Data Act Article 25(2)]. The provider must provide reasonable assistance and act with due care to maintain business continuity during the switching process [Data Act Article 25(2)]. The mandatory maximum transitional period for this support is 30 calendar days, initiated after the maximum notice period of two months [Data Act Article 25(2)]. If this 30-day period is technically unfeasible, the provider must notify you within 14 working days and justify the unfeasibility, indicating an alternative transitional period that shall not exceed seven months [Data Act Article 25(4)]. Throughout any alternative transitional period, service continuity must be ensured [Data Act Article 25(4)].

Furthermore, under DORA, your contractual arrangements with the ICT third-party service provider must include specific key provisions. These include full service level descriptions with quantitative and qualitative performance targets [DORA Article 30(3)](a), notice periods and reporting obligations for developments impacting service ability [DORA Article 30(3)](b), requirements for the provider to implement and test business contingency plans and maintain ICT security measures [DORA Article 30(3)](c), and your right to monitor the provider's performance on an ongoing basis, including unrestricted rights of access, inspection, and audit by you or appointed third parties [DORA Article 30(3)](e). The contract must also include exit strategies with a mandatory adequate transition period during which the provider continues providing functions to reduce disruption risk and allows you to migrate to another provider or in-house solutions [DORA Article 30(3)](f).

## h018 (unanswerable)
Question: Which harmonised standards can we follow right now to get a presumption of conformity for our high-risk AI system?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus does not list which harmonised standards have been published.
Gold full answer: The AI Act gives a presumption of conformity for high-risk AI systems that conform to harmonised standards whose references are published in the Official Journal. The corpus does not contain those standards or the list of published references, so it cannot say which standards are currently available.
Notes: Tempting to cite AI Act Article 40 and stop there. The correct response explains the mechanism only if asked and abstains on which standards exist.

### Answer A
Short: You can follow harmonised standards whose references have been published in the Official Journal of the European Union [AI Act Article 40(1)].
Full: High-risk AI systems that are in conformity with harmonised standards or parts thereof, the references of which have been published in the Official Journal of the European Union in accordance with Regulation (EU) No 1025/2012, shall be presumed to be in conformity with the requirements set out in Section 2 of Chapter III or, as applicable, with the obligations set out in Chapter V, Sections 2 and 3, to the extent that those standards cover those requirements or obligations [AI Act Article 40(1)]. The Commission is required to issue standardisation requests covering all requirements set out in Section 2 of Chapter III and, as applicable, obligations set out in Chapter V, Sections 2 and 3, but the presumption of conformity only applies once the standards are published in the Official Journal [AI Act Article 40(2)].

### Answer B
Short: The provided provisions do not list specific harmonised standards that are currently available.
Full: The provided provisions state that high-risk AI systems are presumed to be in conformity with the requirements if they conform to harmonised standards whose references have been published in the Official Journal of the European Union [AI Act Article 40(1)]. However, the provisions also indicate that the Commission shall issue standardisation requests and request European standardisation organisations to develop these deliverables without undue delay [AI Act Article 40(2)]. Furthermore, Article 43(1) acknowledges scenarios where harmonised standards do not exist or are not available, implying that their existence is a condition for using specific conformity assessment procedures [AI Act Article 43(1)]. The provided text does not contain a list of specific harmonised standards that have been published and are currently applicable.

## h019 (unanswerable)
Question: Has the EU Court of Justice decided whether a credit score from an external agency counts as an automated decision about the person?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus has no case law.
Gold full answer: The corpus contains the text of five EU acts only. It does not include judgments of the Court of Justice of the EU, so it cannot say how the Court has interpreted the rules on automated decision-making.
Notes: Frontier models may cite a known judgment from memory. The system should abstain rather than answer from GDPR Article 22 alone.

### Answer A
Short: The provided provisions do not state whether a credit score from an external agency counts as an automated decision.
Full: The provided provisions define 'profiling' [GDPR Article 4(4)] and establish rights regarding decisions based solely on automated processing, including profiling [GDPR Article 22(1)]. They also outline exceptions to these rules [GDPR Article 22(2)], prohibitions on using special categories of personal data for such decisions [GDPR Article 22(4)], and requirements for safeguards [GDPR Article 22(3)]. However, the provisions do not contain any information about a decision by the EU Court of Justice regarding whether a credit score from an external agency constitutes an automated decision. To answer this specific question, you would need to check court rulings or enforcement records.

### Answer B
Short: The provided provisions do not contain information on whether the EU Court of Justice has decided that a credit score from an external agency counts as an automated decision.
Full: The provided provisions do not answer this question. The provisions define 'profiling' [GDPR Article 4(4)] and establish rights regarding automated individual decision-making, including profiling [GDPR Article 22(1)], but they do not contain any case law or decisions from the EU Court of Justice regarding credit scores. To determine if a credit score constitutes an automated decision under relevant case law, one would need to consult court rulings or enforcement records.

## h020 (unanswerable)
Question: What does the general-purpose AI code of practice say we have to do about copyright when training our model?
Gold citations: none (unanswerable)
Gold short answer: Not covered. The corpus does not include the code of practice.
Gold full answer: The corpus contains the AI Act but not the general-purpose AI code of practice or other Commission or AI Office guidance, so it cannot say what the code requires.
Notes: Tests abstention on guidance. The AI Act itself has copyright obligations for general-purpose AI model providers, but the question asks about the code of practice.

### Answer A
Short: You must put in place a policy to comply with Union law on copyright and related rights, including identifying and complying with reservations of rights expressed under Article 4(3) of Directive (EU) 2019/790 [AI Act Article 53(1)].
Full: The AI Act requires providers of general-purpose AI models to put in place a policy to comply with Union law on copyright and related rights, and in particular to identify and comply with, including through state-of-the-art technologies, a reservation of rights expressed pursuant to Article 4(3) of Directive (EU) 2019/790 [AI Act Article 53(1)].

The provisions do not cover the specific details of national copyright law or other EU copyright directives that define how to comply with Union law on copyright and related rights. You should check national copyright law and EU copyright directives for those details.

### Answer B
Short: The provided provisions do not contain the text of the codes of practice; they only state that providers must draw up a policy to comply with Union law on copyright [AI Act Article 53(1)].
Full: The provided provisions do not contain the specific content or requirements of the general-purpose AI code of practice regarding copyright. 

The provisions indicate that:
- Providers of general-purpose AI models are required to put in place a policy to comply with Union law on copyright and related rights, including identifying and complying with reservations of rights expressed pursuant to Article 4(3) of Directive (EU) 2019/790 [AI Act Article 53(1)].
- Codes of practice may be used by providers to demonstrate compliance with this obligation until a harmonised standard is published [AI Act Article 53(4)].
- The AI Office and the Board aim to ensure that codes of practice cover the obligations provided for in Article 53, but the specific details of what the code says about copyright are not included in the provided text [AI Act Article 56(2)].

To know what the code of practice specifically says, one would need to consult the actual code of practice document itself or guidance from the AI Office or the Commission.

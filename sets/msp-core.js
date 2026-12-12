/* Question set "msp-core": the Treasure Hunt of the MSP workshop of 4 November 2026 (the version the
   owner chose as the standard, 12 Dec 2026). Questions adapted from the IASC MSP Workshop Facilitator
   Manual (2024), Annex 5, with two questions added for Nepal. Points follow the facilitator answer key.
   type 'one' = one choice, w = points per option; type 'many' = one point per correct choice, a wrong
   choice takes a point away (never below 0); bonus = not counted in the total. */
window.HUNT_SET = {
 id: 'msp-core',
 title: 'Treasure Hunt: finding our way in the MSP',
 minutes: 35,
 source: 'Questions adapted from the IASC MSP Workshop Facilitator Manual (2024), Annex 5, with two questions added for Nepal. Points follow the facilitator answer key.',
 SEC: {
  1:{c:'#41B7B2',t:'#0A242D',n:'Section 1 · Coordination and assessment'},
  2:{c:'#7C3781',n:'Section 2 · Essential components'},
  3:{c:'#66AA6E',t:'#0A242D',n:'Section 3 · Programme activities'},
  4:{c:'#CF5C4E',n:'Section 4 · Specific settings'},
  0:{c:'#0A242D',n:'Introduction and key considerations'}
},
 Q: [
 {sec:3,pts:2,type:'one',q:'How many MHPSS activities is the Health sector well placed to deliver?',
  hint:'Count the coloured Health icons in the summary of MSP activities, and do not forget what every organization implementing MHPSS does.',
  o:['11','14','18','22'],w:{2:2,1:1}},
 {sec:2,pts:1,type:'one',q:'Which of these is a core action of Activity 2.3, “Care for staff and volunteers providing MHPSS”?',
  hint:'Open Activity 2.3 and read its checklist of core actions.',
  o:['Map who is doing what, where and when in MHPSS','Define working hours, monitor overtime, and provide for rest and recuperation','Select indicators and means of verification for each activity','Offer a single debriefing session to staff after a distressing event'],w:{1:1}},
 {sec:3,pts:1,type:'one',q:'Which key consideration belongs to Activity 3.5, “Provide early childhood development activities to support young children and their caregivers”?',
  hint:'Key considerations sit at the end of each activity.',
  o:['Implementing MHPSS activities remotely','Integrating early childhood development activities into nutrition programmes','Do not offer psychological debriefing','Integrating MHPSS into child protection programming'],w:{1:1}},
 {sec:0,pts:1,type:'one',q:'Where in the MSP can you find a summary of how to integrate MHPSS in Child Protection?',
  hint:'Think about who should implement MSP activities, sector by sector.',
  o:['In Activity 1.1, coordination','A key consideration in the introduction, “Who should implement MHPSS MSP activities?”','In Activity 3.5, early childhood development','In the MSP Costing Tool'],w:{1:1}},
 {sec:0,pts:2,type:'one',q:'You are writing a funding proposal and want effective ways to reach at-risk groups and make MHPSS services accessible, inclusive and appropriate. Where is the overview?',
  hint:'Look in the introduction of the MSP.',
  o:['Activity 2.1, design, plan and coordinate MHPSS programmes','Activity 3.4, group-based community MHPSS activities','The introduction: “How can groups and persons at increased risk be prioritized and reached with MHPSS MSP activities and services?”','Activity 1.2, assess MHPSS needs and resources'],w:{2:2}},
 {sec:0,pts:1,bonus:true,type:'one',q:'Bonus · On the MSP web platform, what is offered for at-risk groups?',
  hint:'Online only: mhpssmsp.org.',
  o:['A list of resources on MHPSS for at-risk groups','The MSP Costing Tool','The MSP Gap Analysis Tool','A certificate course'],w:{0:1}},
 {sec:3,pts:1,type:'one',q:'After an earthquake, an NGO offers single sessions of psychological debriefing to people who saw a family member die. Which part of the MSP helps you advocate for a change?',
  hint:'Evidence shows one-off debriefing is not effective and may harm some people.',
  o:['Key consideration “Implementing MHPSS activities remotely”','Key consideration “MHPSS as part of the public health emergency response”','Key consideration “Do not offer psychological debriefing”','Key consideration “Integrating MHPSS into shelter and settlement programming”'],w:{2:1}},
 {sec:4,pts:2,type:'many',q:'A new infectious disease outbreak limits face-to-face contact. Your coordination group asks how to adapt activities. Which TWO parts of the MSP guide this?',
  hint:'Choose two. One point for each correct choice; a wrong choice takes a point away.',
  o:['Key consideration “Implementing MHPSS activities remotely”','Key consideration “Do not offer psychological debriefing”','Key consideration “MHPSS as part of the public health emergency response”','Key consideration “Integrating MHPSS into WASH programming”'],w:{0:1,2:1}},
 {sec:0,pts:2,type:'many',q:'Floods have damaged homes and water points in your district. Where does the MSP summarise how SHELTER actors and WASH actors can integrate MHPSS? Choose two.',
  hint:'One point for each correct choice; a wrong choice takes a point away.',
  o:['Integrating MHPSS into shelter and settlement programming','Integrating MHPSS into child protection programming','Integrating MHPSS into water, sanitation and hygiene programming','Integrating early childhood development into nutrition programmes'],w:{0:1,2:1}},
 {sec:0,pts:1,type:'one',q:'In the MSP, what is the difference between an “orientation” and a “training”?',
  hint:'Look for a footnote in the introduction.',
  o:['An orientation is for community members; a training is for health staff','An orientation is a brief, one-off session; a training is more comprehensive capacity building with ongoing support and supervision','An orientation takes at least three days; a training takes one day','There is no difference; the MSP uses both words for the same thing'],w:{1:1}}
]
};

---
title: Vue Clinic - Clinical Assessment JSON Schemas
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Vue Clinic - Clinical Assessment JSON Schemas

## Contents

- [Base Schema (Common to All Forms)](#note-section-1)
- [1. Mini-CEX Schema](#note-section-2)
- [2. DOPS Schema](#note-section-3)
- [3. CbD Schema](#note-section-4)
- [4. Professional Presentation Schema](#note-section-5)
- [5. OCA Schema](#note-section-6)
- [6. IOCA Schema](#note-section-7)
- [Complete Base + All Schemas (Combined)](#note-section-8)
- [Frontend Implementation Notes](#note-section-9)
- [Validation Rules Summary](#note-section-10)


Below is a comprehensive JSON schema for all six RANZCP psychiatry assessment tools: **Mini-CEX, DOPS, CbD, Professional Presentation, OCA, and IOCA**.

Each schema includes:
- **Metadata** (form type, version, trainee/supervisor info, dates)
- **Domain ratings** (with stage-aligned scales)
- **Narrative feedback** (where applicable)
- **Signatures**
- **EPA linkage** (where applicable)
- **Validation rules** (min/max, required fields, enums)

---

<a id="note-section-1"></a>

## Base Schema (Common to All Forms)

All forms share a common base structure. I'll define the base first, then extend it for each specific tool.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "definitions": {
    "baseForm": {
      "type": "object",
      "required": [
        "formType",
        "formVersion",
        "assessmentDate",
        "trainee",
        "supervisor",
        "stage",
        "epaLinkage"
      ],
      "properties": {
        "formType": {
          "type": "string",
          "enum": ["miniCEX", "DOPS", "CbD", "professionalPresentation", "OCA", "IOCA"],
          "description": "The type of workplace-based assessment form"
        },
        "formVersion": {
          "type": "string",
          "pattern": "^v\\d+\\.\\d+$",
          "description": "Form version (e.g., v2.3)"
        },
        "assessmentDate": {
          "type": "string",
          "format": "date",
          "description": "Date the assessment was conducted (YYYY-MM-DD)"
        },
        "trainee": {
          "type": "object",
          "required": ["name", "ranzcpId", "stage"],
          "properties": {
            "name": {
              "type": "string",
              "maxLength": 100,
              "description": "Trainee's full name"
            },
            "ranzcpId": {
              "type": "string",
              "pattern": "^[A-Z0-9]{6,10}$",
              "description": "RANZCP ID (alphanumeric, 6-10 characters)"
            },
            "stage": {
              "type": "integer",
              "enum": [1, 2, 3],
              "description": "Training stage (1=Basic, 2=Proficient, 3=Advanced)"
            },
            "signature": {
              "type": "string",
              "description": "Trainee's signature (or typed name as signature)"
            },
            "signatureDate": {
              "type": "string",
              "format": "date",
              "description": "Date trainee signed the form"
            }
          }
        },
        "supervisor": {
          "type": "object",
          "required": ["name", "ranzcpId"],
          "properties": {
            "name": {
              "type": "string",
              "maxLength": 100,
              "description": "Supervisor's full name"
            },
            "ranzcpId": {
              "type": "string",
              "pattern": "^[A-Z0-9]{6,10}$",
              "description": "Supervisor's RANZCP ID"
            },
            "signature": {
              "type": "string",
              "description": "Supervisor's signature (or typed name)"
            },
            "signatureDate": {
              "type": "string",
              "format": "date",
              "description": "Date supervisor signed the form"
            }
          }
        },
        "principalSupervisor": {
          "type": "object",
          "properties": {
            "name": {
              "type": "string",
              "maxLength": 100,
              "description": "Principal supervisor's full name (if different from assessor)"
            },
            "ranzcpId": {
              "type": "string",
              "pattern": "^[A-Z0-9]{6,10}$",
              "description": "Principal supervisor's RANZCP ID"
            },
            "signature": {
              "type": "string",
              "description": "Principal supervisor's signature"
            },
            "signatureDate": {
              "type": "string",
              "format": "date",
              "description": "Date principal supervisor signed"
            }
          }
        },
        "stage": {
          "type": "integer",
          "enum": [1, 2, 3],
          "description": "Stage at which the WBA is being assessed (determines standard)"
        },
        "epaLinkage": {
          "type": "object",
          "required": ["statementAcknowledged"],
          "properties": {
            "statementAcknowledged": {
              "type": "boolean",
              "description": "Acknowledges the EPA linkage statement: 'WBAs used as evidence must be assessed at the same standard as the EPA'"
            },
            "independentFromEpa": {
              "type": "boolean",
              "description": "True if this WBA is conducted independently from any EPA (Professional Presentation only)"
            },
            "contributingToEpa": {
              "type": "boolean",
              "description": "True if this WBA contributes to EPA attainment (Professional Presentation only)"
            },
            "epaTitles": {
              "type": "array",
              "items": {
                "type": "string"
              },
              "description": "List of EPA titles this WBA contributes to (if contributingToEpa is true)"
            }
          }
        },
        "feedback": {
          "type": "object",
          "required": ["doneWell", "suggestions", "agreedActions"],
          "properties": {
            "doneWell": {
              "type": "string",
              "description": "What aspects were done well (that will provide evidence towards entrustment)"
            },
            "suggestions": {
              "type": "string",
              "description": "Suggestions for improvement"
            },
            "agreedActions": {
              "type": "string",
              "description": "Agreed actions/goals"
            }
          }
        },
        "narrativeFeedback": {
          "type": "string",
          "description": "Additional narrative feedback (written on back of form if needed)"
        }
      }
    },
    "rating4Point": {
      "type": "string",
      "enum": ["N/A", "Below standard for end of stage", "Meets standard for end of stage", "Above standard for end of stage"],
      "description": "4-point rating scale for WBAs (Mini-CEX, DOPS, CbD, Professional Presentation)"
    },
    "rating5Point": {
      "type": "integer",
      "enum": [1, 2, 3, 4, 5],
      "description": "5-point rating scale for OCA/IOCA: 1=Below Stage 1, 2=At Stage 1, 3=At Stage 2, 4=At Stage 3, 5=Above Stage 3"
    },
    "rating5PointLabel": {
      "type": "string",
      "enum": [
        "Below the expected standard for the end of Stage 1",
        "At the expected standard for the end of Stage 1",
        "At the expected standard for the end of Stage 2",
        "At the expected standard for the end of Stage 3",
        "Above the expected standard for the end of Stage 3"
      ],
      "description": "Human-readable label for 5-point scale"
    }
  }
}
```

---

<a id="note-section-2"></a>

## 1. Mini-CEX Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$ref": "#/definitions/baseForm",
  "type": "object",
  "required": [
    "formType",
    "formVersion",
    "assessmentDate",
    "trainee",
    "supervisor",
    "stage",
    "epaLinkage",
    "feedback",
    "ratings"
  ],
  "properties": {
    "formType": {
      "const": "miniCEX"
    },
    "formVersion": {
      "const": "v2.3"
    },
    "ratings": {
      "type": "object",
      "required": [
        "historyTakingProcess",
        "historyTakingContent",
        "mentalStateExamination",
        "physicalExamination",
        "communicationSkills",
        "dataSynthesis",
        "organisationEfficiency"
      ],
      "properties": {
        "historyTakingProcess": {
          "$ref": "#/definitions/rating4Point",
          "description": "History-taking process: structure, rapport, sensitivity, engagement"
        },
        "historyTakingContent": {
          "$ref": "#/definitions/rating4Point",
          "description": "History-taking content: completeness, relevance, depth"
        },
        "mentalStateExamination": {
          "$ref": "#/definitions/rating4Point",
          "description": "Mental state examination skills: components, terminology, interpretation"
        },
        "physicalExamination": {
          "$ref": "#/definitions/rating4Point",
          "description": "Physical examination skills: technique, relevance, interpretation"
        },
        "communicationSkills": {
          "$ref": "#/definitions/rating4Point",
          "description": "Communication skills: rapport, clarity, empathy, cultural sensitivity"
        },
        "dataSynthesis": {
          "$ref": "#/definitions/rating4Point",
          "description": "Data synthesis: integration, formulation, diagnostic reasoning"
        },
        "organisationEfficiency": {
          "$ref": "#/definitions/rating4Point",
          "description": "Organisation/efficiency: time management, prioritisation, workflow"
        }
      }
    },
    "encounterDetails": {
      "type": "object",
      "properties": {
        "patientAge": {
          "type": "integer",
          "minimum": 0,
          "maximum": 120
        },
        "patientGender": {
          "type": "string",
          "enum": ["Male", "Female", "Non-binary", "Prefer not to say"]
        },
        "setting": {
          "type": "string",
          "enum": ["Inpatient", "Outpatient", "Community", "Emergency", "Other"]
        },
        "encounterType": {
          "type": "string",
          "enum": ["New patient", "Follow-up", "Review"]
        },
        "complexity": {
          "type": "string",
          "enum": ["Simple", "Moderate", "Complex"]
        },
        "observationDuration": {
          "type": "integer",
          "description": "Duration of observation in minutes (typical: 15-20)"
        },
        "feedbackDuration": {
          "type": "integer",
          "description": "Duration of feedback in minutes (typical: 10-15)"
        }
      }
    }
  }
}
```

---

<a id="note-section-3"></a>

## 2. DOPS Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$ref": "#/definitions/baseForm",
  "type": "object",
  "required": [
    "formType",
    "formVersion",
    "assessmentDate",
    "trainee",
    "supervisor",
    "stage",
    "epaLinkage",
    "feedback",
    "ratings",
    "procedureDetails"
  ],
  "properties": {
    "formType": {
      "const": "DOPS"
    },
    "formVersion": {
      "const": "v2.3"
    },
    "procedureDetails": {
      "type": "object",
      "required": ["procedureType"],
      "properties": {
        "procedureType": {
          "type": "string",
          "enum": [
            "Electroconvulsive therapy (ECT)",
            "Cognitive behavioural therapy (CBT) session",
            "Risk assessment interview",
            "Mental state examination",
            "Physical examination",
            "Giving feedback to patient",
            "Giving feedback to junior colleague",
            "Family therapy session",
            "Psychoeducation session",
            "Medication review",
            "Other"
          ]
        },
        "procedureDescription": {
          "type": "string",
          "description": "Brief description of the procedure observed"
        },
        "patientAge": {
          "type": "integer",
          "minimum": 0,
          "maximum": 120
        },
        "setting": {
          "type": "string",
          "enum": ["Inpatient", "Outpatient", "Community", "Emergency", "Other"]
        },
        "complexity": {
          "type": "string",
          "enum": ["Simple", "Moderate", "Complex"]
        }
      }
    },
    "ratings": {
      "type": "object",
      "required": [
        "communicationSkills",
        "knowledgeOfProcedure",
        "proceduralSkills",
        "organisation",
        "managementOfIssues",
        "boundaries"
      ],
      "properties": {
        "communicationSkills": {
          "$ref": "#/definitions/rating4Point",
          "description": "Communication skills (including therapeutic relationship/approach)"
        },
        "knowledgeOfProcedure": {
          "$ref": "#/definitions/rating4Point",
          "description": "Demonstrated knowledge of procedure"
        },
        "proceduralSkills": {
          "$ref": "#/definitions/rating4Point",
          "description": "Procedural, technical or supervision skills (including provision of feedback)"
        },
        "organisation": {
          "$ref": "#/definitions/rating4Point",
          "description": "Organisation, time management and documentation"
        },
        "managementOfIssues": {
          "$ref": "#/definitions/rating4Point",
          "description": "Management of any issues arising (transference, risks, conflicts, adverse reactions, etc.)"
        },
        "boundaries": {
          "$ref": "#/definitions/rating4Point",
          "description": "Boundaries and professionalism"
        },
        "other": {
          "$ref": "#/definitions/rating4Point",
          "description": "Other skill at supervisor's discretion (optional)"
        }
      }
    }
  }
}
```

---

<a id="note-section-4"></a>

## 3. CbD Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$ref": "#/definitions/baseForm",
  "type": "object",
  "required": [
    "formType",
    "formVersion",
    "assessmentDate",
    "trainee",
    "supervisor",
    "stage",
    "epaLinkage",
    "feedback",
    "ratings",
    "caseDetails"
  ],
  "properties": {
    "formType": {
      "const": "CbD"
    },
    "formVersion": {
      "const": "v2.3"
    },
    "caseDetails": {
      "type": "object",
      "required": ["casesOffered", "caseSelected"],
      "properties": {
        "casesOffered": {
          "type": "array",
          "minItems": 4,
          "items": {
            "type": "object",
            "properties": {
              "caseId": {
                "type": "string",
                "description": "Trainee's case identifier"
              },
              "diagnosis": {
                "type": "string"
              },
              "complexity": {
                "type": "string",
                "enum": ["Simple", "Moderate", "Complex"]
              }
            }
          },
          "description": "At least 4 cases the trainee has managed"
        },
        "caseSelected": {
          "type": "object",
          "required": ["caseId", "briefDescription"],
          "properties": {
            "caseId": {
              "type": "string"
            },
            "briefDescription": {
              "type": "string",
              "description": "Brief description of the case discussed (e.g., '36yo F with first-episode psychosis')"
            },
            "patientAge": {
              "type": "integer",
              "minimum": 0,
              "maximum": 120
            },
            "patientGender": {
              "type": "string",
              "enum": ["Male", "Female", "Non-binary", "Prefer not to say"]
            },
            "setting": {
              "type": "string",
              "enum": ["Inpatient", "Outpatient", "Community", "Emergency", "Other"]
            },
            "diagnosis": {
              "type": "string"
            }
          }
        }
      }
    },
    "ratings": {
      "type": "object",
      "required": [
        "recordKeeping",
        "clinicalAssessment",
        "riskAssessment",
        "medicalComorbidities",
        "treatmentPlanning",
        "referral",
        "followUp",
        "professionalism",
        "clinicalReasoning"
      ],
      "properties": {
        "recordKeeping": {
          "$ref": "#/definitions/rating4Point",
          "description": "Clinical record keeping"
        },
        "clinicalAssessment": {
          "$ref": "#/definitions/rating4Point",
          "description": "Clinical assessment"
        },
        "riskAssessment": {
          "$ref": "#/definitions/rating4Point",
          "description": "Risk assessment and management"
        },
        "medicalComorbidities": {
          "$ref": "#/definitions/rating4Point",
          "description": "Assessment and treatment of medical comorbidities"
        },
        "treatmentPlanning": {
          "$ref": "#/definitions/rating4Point",
          "description": "Treatment planning"
        },
        "referral": {
          "$ref": "#/definitions/rating4Point",
          "description": "Referral"
        },
        "followUp": {
          "$ref": "#/definitions/rating4Point",
          "description": "Follow-up and transfer of care"
        },
        "professionalism": {
          "$ref": "#/definitions/rating4Point",
          "description": "Professionalism"
        },
        "clinicalReasoning": {
          "$ref": "#/definitions/rating4Point",
          "description": "Clinical reasoning"
        }
      }
    },
    "discussionDetails": {
      "type": "object",
      "properties": {
        "duration": {
          "type": "integer",
          "description": "Duration of discussion in minutes (typical: 20-30)"
        },
        "keyDiscussionPoints": {
          "type": "array",
          "items": {
            "type": "string"
          },
          "description": "Key points raised during the discussion"
        }
      }
    }
  }
}
```

---

<a id="note-section-5"></a>

## 4. Professional Presentation Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$ref": "#/definitions/baseForm",
  "type": "object",
  "required": [
    "formType",
    "formVersion",
    "assessmentDate",
    "trainee",
    "supervisor",
    "stage",
    "epaLinkage",
    "feedback",
    "ratings",
    "presentationDetails"
  ],
  "properties": {
    "formType": {
      "const": "professionalPresentation"
    },
    "formVersion": {
      "const": "v2.3"
    },
    "presentationDetails": {
      "type": "object",
      "required": ["presentationType", "topic"],
      "properties": {
        "presentationType": {
          "type": "string",
          "enum": [
            "Journal club",
            "Case conference",
            "Grand rounds",
            "Community education",
            "Clinical audit",
            "Research presentation",
            "Other"
          ]
        },
        "topic": {
          "type": "string",
          "description": "Brief description of the presentation topic"
        },
        "audienceType": {
          "type": "string",
          "enum": ["Peers", "Multidisciplinary team", "Public", "Consumers", "Other"]
        },
        "presentationDuration": {
          "type": "integer",
          "minimum": 30,
          "description": "Duration of presentation in minutes (minimum 30)"
        },
        "qAndADuration": {
          "type": "integer",
          "description": "Duration of Q&A in minutes"
        },
        "presentationDate": {
          "type": "string",
          "format": "date"
        }
      }
    },
    "ratings": {
      "type": "object",
      "required": [
        "introducingTopic",
        "context",
        "analysisCritique",
        "delivery",
        "answeringQuestions",
        "educationalContent"
      ],
      "properties": {
        "introducingTopic": {
          "$ref": "#/definitions/rating4Point",
          "description": "Introducing the topic"
        },
        "context": {
          "$ref": "#/definitions/rating4Point",
          "description": "Setting material in context"
        },
        "analysisCritique": {
          "$ref": "#/definitions/rating4Point",
          "description": "Analysis and critique"
        },
        "delivery": {
          "$ref": "#/definitions/rating4Point",
          "description": "Presentation and delivery"
        },
        "answeringQuestions": {
          "$ref": "#/definitions/rating4Point",
          "description": "Answering questions"
        },
        "educationalContent": {
          "$ref": "#/definitions/rating4Point",
          "description": "Quality of educational content"
        }
      }
    }
  }
}
```

---

<a id="note-section-6"></a>

## 5. OCA Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$ref": "#/definitions/baseForm",
  "type": "object",
  "required": [
    "formType",
    "formVersion",
    "assessmentDate",
    "trainee",
    "supervisor",
    "stage",
    "epaLinkage",
    "feedback",
    "ratings",
    "encounterDetails"
  ],
  "properties": {
    "formType": {
      "const": "OCA"
    },
    "formVersion": {
      "const": "v1.0"
    },
    "encounterDetails": {
      "type": "object",
      "required": ["patientAge", "patientGender", "setting"],
      "properties": {
        "patientAge": {
          "type": "integer",
          "minimum": 0,
          "maximum": 120
        },
        "patientGender": {
          "type": "string",
          "enum": ["Male", "Female", "Non-binary", "Prefer not to say"]
        },
        "setting": {
          "type": "string",
          "enum": ["Inpatient", "Outpatient", "Community", "Emergency", "Other"]
        },
        "diagnosis": {
          "type": "string",
          "description": "Primary diagnosis (if known)"
        },
        "complexity": {
          "type": "string",
          "enum": ["Simple", "Moderate", "Complex"]
        },
        "duration": {
          "type": "integer",
          "description": "Total duration of OCA in minutes (typical: 120 minutes split into two 60-minute sessions)"
        }
      }
    },
    "ratings": {
      "type": "object",
      "required": [
        "historyTakingProcess",
        "historyTakingContent",
        "mentalStateExamination",
        "physicalExamination",
        "dataSynthesis",
        "managementPlan"
      ],
      "properties": {
        "historyTakingProcess": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string",
              "description": "Specific comments on this domain"
            }
          }
        },
        "historyTakingContent": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string"
            }
          }
        },
        "mentalStateExamination": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string"
            }
          }
        },
        "physicalExamination": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string"
            }
          }
        },
        "dataSynthesis": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string"
            }
          }
        },
        "managementPlan": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string"
            }
          }
        }
      }
    },
    "diversity": {
      "type": "object",
      "properties": {
        "patientAgeCategory": {
          "type": "string",
          "enum": ["Child/Adolescent", "Adult", "Older Adult"]
        },
        "diagnosisCategory": {
          "type": "string",
          "enum": ["Psychotic disorder", "Mood disorder", "Anxiety disorder", "Substance use disorder", "Personality disorder", "Neurodevelopmental disorder", "Other"]
        },
        "settingCategory": {
          "type": "string",
          "enum": ["Inpatient", "Outpatient", "Community", "Emergency"]
        },
        "culturalDiversity": {
          "type": "boolean",
          "description": "Was the patient from a culturally diverse background?"
        },
        "firstNations": {
          "type": "boolean",
          "description": "Was the patient Aboriginal or Torres Strait Islander?"
        }
      }
    }
  }
}
```

---

<a id="note-section-7"></a>

## 6. IOCA Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$ref": "#/definitions/baseForm",
  "type": "object",
  "required": [
    "formType",
    "formVersion",
    "assessmentDate",
    "trainee",
    "supervisor",
    "stage",
    "epaLinkage",
    "feedback",
    "ratings",
    "encounterDetails",
    "iocaSpecific"
  ],
  "properties": {
    "formType": {
      "const": "IOCA"
    },
    "formVersion": {
      "const": "v1.0"
    },
    "stage": {
      "const": 3,
      "description": "IOCA is only available for Stage 3 trainees"
    },
    "encounterDetails": {
      "type": "object",
      "required": ["patientAge", "patientGender", "setting"],
      "properties": {
        "patientAge": {
          "type": "integer",
          "minimum": 0,
          "maximum": 120
        },
        "patientGender": {
          "type": "string",
          "enum": ["Male", "Female", "Non-binary", "Prefer not to say"]
        },
        "setting": {
          "type": "string",
          "enum": ["Inpatient", "Outpatient", "Community", "Emergency", "Other"]
        },
        "diagnosis": {
          "type": "string"
        },
        "complexity": {
          "type": "string",
          "enum": ["Simple", "Moderate", "Complex"]
        },
        "duration": {
          "type": "integer",
          "description": "Total duration of IOCA in minutes (typical: 120 minutes)"
        }
      }
    },
    "iocaSpecific": {
      "type": "object",
      "required": [
        "independentAssessorName",
        "independentAssessorRanzcpId",
        "patientFeedbackObtained",
        "thinkingTimeMinutes"
      ],
      "properties": {
        "independentAssessorName": {
          "type": "string",
          "maxLength": 100,
          "description": "Name of the independent assessor (must not have been principal supervisor for past 12 months)"
        },
        "independentAssessorRanzcpId": {
          "type": "string",
          "pattern": "^[A-Z0-9]{6,10}$"
        },
        "independentAssessorSignature": {
          "type": "string"
        },
        "independentAssessorSignatureDate": {
          "type": "string",
          "format": "date"
        },
        "patientFeedbackObtained": {
          "type": "boolean",
          "description": "Was patient feedback obtained as part of the IOCA process?"
        },
        "patientFeedback": {
          "type": "string",
          "description": "Patient's reflections on the trainee's performance"
        },
        "thinkingTimeMinutes": {
          "type": "integer",
          "minimum": 30,
          "maximum": 30,
          "description": "Thinking/reflection time in minutes (must be exactly 30)"
        },
        "priorInformationProvided": {
          "type": "boolean",
          "const": false,
          "description": "No prior patient information should be provided before the encounter"
        },
        "completedInOneSession": {
          "type": "boolean",
          "const": true,
          "description": "IOCA must be completed in a single session"
        },
        "assessorRelationshipDeclaration": {
          "type": "string",
          "description": "Declaration that assessor has no conflict of interest with the trainee"
        }
      }
    },
    "ratings": {
      "type": "object",
      "required": [
        "historyTakingProcess",
        "historyTakingContent",
        "mentalStateExamination",
        "physicalExamination",
        "dataSynthesis",
        "managementPlan"
      ],
      "properties": {
        "historyTakingProcess": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string"
            }
          }
        },
        "historyTakingContent": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string"
            }
          }
        },
        "mentalStateExamination": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string"
            }
          }
        },
        "physicalExamination": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string"
            }
          }
        },
        "dataSynthesis": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string"
            }
          }
        },
        "managementPlan": {
          "type": "object",
          "required": ["score", "levelLabel"],
          "properties": {
            "score": {
              "$ref": "#/definitions/rating5Point"
            },
            "levelLabel": {
              "$ref": "#/definitions/rating5PointLabel"
            },
            "comments": {
              "type": "string"
            }
          }
        }
      }
    }
  }
}
```

---

<a id="note-section-8"></a>

## Complete Base + All Schemas (Combined)

If you want a single JSON file with all definitions, here it is:

<!-- snippet-check: skip -->
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "definitions": {
    "baseForm": { ... },
    "rating4Point": { ... },
    "rating5Point": { ... },
    "rating5PointLabel": { ... }
  },
  "oneOf": [
    { "$ref": "#/definitions/miniCEX" },
    { "$ref": "#/definitions/dops" },
    { "$ref": "#/definitions/cbd" },
    { "$ref": "#/definitions/professionalPresentation" },
    { "$ref": "#/definitions/oca" },
    { "$ref": "#/definitions/ioca" }
  ],
  "definitions": {
    "miniCEX": {
      "type": "object",
      "allOf": [{ "$ref": "#/definitions/baseForm" }],
      "properties": {
        "formType": { "const": "miniCEX" },
        "ratings": { ... }
      }
    },
    "dops": {
      "type": "object",
      "allOf": [{ "$ref": "#/definitions/baseForm" }],
      "properties": {
        "formType": { "const": "DOPS" },
        "ratings": { ... }
      }
    },
    "cbd": {
      "type": "object",
      "allOf": [{ "$ref": "#/definitions/baseForm" }],
      "properties": {
        "formType": { "const": "CbD" },
        "ratings": { ... }
      }
    },
    "professionalPresentation": {
      "type": "object",
      "allOf": [{ "$ref": "#/definitions/baseForm" }],
      "properties": {
        "formType": { "const": "professionalPresentation" },
        "ratings": { ... }
      }
    },
    "oca": {
      "type": "object",
      "allOf": [{ "$ref": "#/definitions/baseForm" }],
      "properties": {
        "formType": { "const": "OCA" },
        "ratings": { ... }
      }
    },
    "ioca": {
      "type": "object",
      "allOf": [{ "$ref": "#/definitions/baseForm" }],
      "properties": {
        "formType": { "const": "IOCA" },
        "ratings": { ... },
        "iocaSpecific": { ... }
      }
    }
  }
}
```

---

<a id="note-section-9"></a>

## Frontend Implementation Notes

For rendering these forms in a web app, here are recommended UI components:

| **Field Type** | **Recommended Widget** |
|:---|:---|
| `rating4Point` (enum) | Radio group with 4 options + "N/A" |
| `rating5Point` (integer 1-5) | Radio group with 5 labels (1=Below Stage 1, 2=At Stage 1, etc.) or a slider |
| `enum` (single choice) | Select dropdown or radio group |
| `array` (multiple items) | Multi-select or checkbox group |
| `string` (short) | Text input |
| `string` (long) | Textarea with character counter (max 1000 chars) |
| `date` | Date picker |
| `boolean` | Checkbox or toggle switch |
| `object` (nested) | Collapsible section or accordion |
| `signature` | Canvas-based drawing widget, or typed name with timestamp |

---

<a id="note-section-10"></a>

## Validation Rules Summary

| **Tool** | **Unique Validation** |
|:---|:---|
| Mini-CEX | Observation duration 15-20 min typical; feedback duration 10-15 min typical |
| DOPS | Procedure type must be selected; other fields optional |
| CbD | Trainee must offer ≥4 cases; supervisor selects 1 |
| Professional Presentation | Duration ≥30 min; EPA checkbox mutually exclusive |
| OCA | 5-point scale required for all 6 domains; diversity tracking encouraged |
| IOCA | Stage must be 3; assessor must be independent; thinking time exactly 30 min; must be one session; no prior info |

---

Let me know if you need:
- **Sample JSON payloads** for each form type
- **Python Pydantic models** derived from these schemas
- **Django models** for database storage
- **API endpoint examples** for submitting these forms

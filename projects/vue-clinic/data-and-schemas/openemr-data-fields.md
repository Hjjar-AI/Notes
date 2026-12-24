---
title: OpenEMR Data Fields
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# OpenEMR Data Fields

{
  "version": "1.0",
  "description": "Complete extraction of OpenEMR medical data fields, organized by layers and tables.",
  "notes": {
    "layout_data_types": {
      "1": "Text (VARCHAR)",
      "2": "Dropdown (FK to list_options)",
      "3": "Date (DATE)",
      "10": "Providers (INT FK to users)",
      "21": "Checkbox List – multi-select (pipe-delimited VARCHAR)",
      "22": "Text with Add (allows quick addition to list)",
      "26": "Canvas Widget (Signature/Drawing) – TEXT base64",
      "28": "Billing Code (diagnosis/procedure codes)"
    },
    "list_types": {
      "medical_problem": "Active/inactive diagnosis",
      "allergy": "Allergies and adverse reactions",
      "medication": "Active/inactive medications",
      "surgery": "Surgical history",
      "dental": "Dental issues",
      "medical_device": "Implants, prosthetics, DME with UDI support",
      "health_concern": "Patient-reported health concerns"
    }
  },
  "layers": [
    {
      "layer_name": "Core Patient Demographics & Identity",
      "description": "Central patient registry, identification, contact details, and addresses.",
      "tables": [
        {
          "table_name": "patient_data",
          "description": "Central repository for all patient-related information.",
          "fields": [
            {"name": "id", "type": "bigint(20) PK", "purpose": "Internal system identifier"},
            {"name": "pid", "type": "bigint(20) UK", "purpose": "Unique patient identifier used across modules"},
            {"name": "uuid", "type": "binary(16) UK", "purpose": "FHIR resource identifier"},
            {"name": "pubpid", "type": "varchar", "purpose": "Public/alternate patient identifier"},
            {"name": "title", "type": "varchar", "purpose": "Patient title (Mr., Ms., Dr., etc.)"},
            {"name": "fname", "type": "varchar(255)", "purpose": "First name"},
            {"name": "lname", "type": "varchar(255)", "purpose": "Last name"},
            {"name": "mname", "type": "varchar(255)", "purpose": "Middle name"},
            {"name": "name_history", "type": "JSON (text)", "purpose": "Tracks previous patient names"},
            {"name": "DOB", "type": "date", "purpose": "Date of birth"},
            {"name": "sex", "type": "varchar(30)", "purpose": "Administrative sex"},
            {"name": "race", "type": "varchar", "purpose": "Race"},
            {"name": "ethnicity", "type": "varchar", "purpose": "Ethnicity"},
            {"name": "language", "type": "varchar", "purpose": "Preferred language"},
            {"name": "street", "type": "varchar", "purpose": "Primary street address"},
            {"name": "city", "type": "varchar", "purpose": "City"},
            {"name": "state", "type": "varchar", "purpose": "State"},
            {"name": "postal_code", "type": "varchar", "purpose": "ZIP/Postal code"},
            {"name": "phone_home", "type": "varchar(255)", "purpose": "Home phone"},
            {"name": "phone_cell", "type": "varchar(255)", "purpose": "Cell phone"},
            {"name": "email", "type": "varchar", "purpose": "Email address"},
            {"name": "additional_addresses", "type": "JSON", "purpose": "Secondary addresses (work, billing, etc.)"},
            {"name": "telecoms", "type": "JSON", "purpose": "Structured telecommunication data"},
            {"name": "related_persons", "type": "JSON", "purpose": "Links to associated persons (emergency contacts, guarantors)"},
            {"name": "patient_groups", "type": "JSON", "purpose": "Group membership for cohort management"},
            {"name": "providerID", "type": "int(11) FK", "purpose": "Default primary provider (references users.id)"},
            {"name": "facility", "type": "int(11) FK", "purpose": "Home facility (references facility.id)"},
            {"name": "care_team_provider", "type": "JSON (text)", "purpose": "Array of care team provider IDs"},
            {"name": "care_team_facility", "type": "JSON", "purpose": "Care team facilities"},
            {"name": "care_team_status", "type": "varchar", "purpose": "Care coordination status"},
            {"name": "squad", "type": "varchar(32)", "purpose": "Security squad for access control"},
            {"name": "date", "type": "datetime", "purpose": "Record creation date"},
            {"name": "deceased_date", "type": "date", "purpose": "Date of death"},
            {"name": "deceased_reason", "type": "varchar(255)", "purpose": "Reason for death"},
            {"name": "billing_note", "type": "text", "purpose": "Billing notes"},
            {"name": "allow_patient_portal", "type": "tinyint", "purpose": "Portal access flag"},
            {"name": "prevent_portal_apps", "type": "tinyint", "purpose": "Restrict portal applications"},
            {"name": "interpreter", "type": "varchar", "purpose": "Interpreter requirement"}
          ]
        },
        {
          "table_name": "addresses",
          "description": "Stores addresses for multiple entity types (patients, insurance companies, pharmacies) via polymorphic foreign key.",
          "fields": [
            {"name": "id", "type": "int(11) PK", "purpose": "Address record ID"},
            {"name": "foreign_id", "type": "int(11) FK", "purpose": "References the owning entity"},
            {"name": "line1", "type": "varchar(255)", "purpose": "Address line 1"},
            {"name": "line2", "type": "varchar(255)", "purpose": "Address line 2"},
            {"name": "city", "type": "varchar(255)", "purpose": "City"},
            {"name": "state", "type": "varchar(35)", "purpose": "State"},
            {"name": "zip", "type": "varchar(10)", "purpose": "ZIP code"},
            {"name": "plus_four", "type": "varchar(4)", "purpose": "ZIP+4 extension"},
            {"name": "country", "type": "varchar(255)", "purpose": "Country"},
            {"name": "district", "type": "VARCHAR(255)", "purpose": "County or district"}
          ]
        }
      ]
    },
    {
      "layer_name": "Encounter Management",
      "description": "Clinical visit and episode of care tracking.",
      "tables": [
        {
          "table_name": "form_encounter",
          "description": "Represents a clinical visit or episode of care.",
          "fields": [
            {"name": "id", "type": "bigint(20) PK", "purpose": "Encounter record ID"},
            {"name": "encounter", "type": "int", "purpose": "Unique visit identifier within a patient record"},
            {"name": "date", "type": "datetime", "purpose": "Service date and time"},
            {"name": "reason", "type": "longtext", "purpose": "Chief complaint or visit reason"},
            {"name": "facility_id", "type": "int FK", "purpose": "Location of service"},
            {"name": "provider_id", "type": "int FK", "purpose": "Rendering provider"},
            {"name": "supervisor_id", "type": "int FK", "purpose": "Supervising provider (if applicable)"},
            {"name": "onset_date", "type": "date", "purpose": "Symptom onset date"},
            {"name": "sensitivity", "type": "enum", "purpose": "Confidentiality level"},
            {"name": "pc_catid", "type": "int", "purpose": "Appointment category"},
            {"name": "class_code", "type": "varchar", "purpose": "Encounter class (ambulatory, inpatient, etc.)"}
          ]
        }
      ]
    },
    {
      "layer_name": "Clinical Forms & Documentation",
      "description": "Dynamic form definition framework and data storage. Uses a 3-layer system: Form Groups → Field Definitions → Option Lists.",
      "tables": [
        {
          "table_name": "layout_group_properties",
          "description": "Defines form groups and their hierarchy.",
          "fields": [
            {"name": "grp_form_id", "type": "varchar(31)", "purpose": "Form identifier ('DEM', 'HIS', 'LBFxxx')"},
            {"name": "grp_group_id", "type": "varchar(31)", "purpose": "Group identifier ('' for root, '1', '2a', '3b1' for subgroups)"},
            {"name": "grp_title", "type": "varchar(63)", "purpose": "Group display name"},
            {"name": "grp_subtitle", "type": "varchar(63)", "purpose": "Group subtitle"},
            {"name": "grp_mapping", "type": "varchar(31)", "purpose": "Category for organization"},
            {"name": "grp_seq", "type": "int(11)", "purpose": "Display order"},
            {"name": "grp_activity", "type": "tinyint(1)", "purpose": "1=active, 0=inactive"},
            {"name": "grp_repeats", "type": "int(11)", "purpose": "Number of historical columns to show"}
          ]
        },
        {
          "table_name": "layout_options",
          "description": "Defines individual field properties.",
          "fields": [
            {"name": "form_id", "type": "varchar(31)", "purpose": "Form identifier"},
            {"name": "field_id", "type": "varchar(31)", "purpose": "Database column name"},
            {"name": "group_id", "type": "varchar(31)", "purpose": "Links to layout_group_properties.grp_group_id"},
            {"name": "title", "type": "varchar(63)", "purpose": "Display label"},
            {"name": "seq", "type": "int(11)", "purpose": "Display order"},
            {"name": "data_type", "type": "tinyint(3)", "purpose": "Field type code (see notes for mapping)"},
            {"name": "uor", "type": "tinyint(1)", "purpose": "Required: 0=unused, 1=optional, 2=required"},
            {"name": "fld_length", "type": "int(11)", "purpose": "Maximum input length"},
            {"name": "max_length", "type": "int(11)", "purpose": "Database column max length"},
            {"name": "list_id", "type": "varchar(100)", "purpose": "References list_options for dropdowns"},
            {"name": "default_value", "type": "varchar(255)", "purpose": "Default value"},
            {"name": "validation", "type": "varchar(100)", "purpose": "Validation rule"},
            {"name": "source", "type": "char(1)", "purpose": "Data source ('D'=demographics, 'H'=history)"}
          ]
        },
        {
          "table_name": "list_options",
          "description": "Stores dropdown options referenced by layout_options.list_id.",
          "fields": [
            {"name": "id", "type": "int PK", "purpose": "Option ID"},
            {"name": "list_id", "type": "varchar", "purpose": "List identifier (e.g., 'race', 'sex')"},
            {"name": "option_id", "type": "varchar", "purpose": "Option value"},
            {"name": "title", "type": "varchar", "purpose": "Display title"},
            {"name": "seq", "type": "int", "purpose": "Order"},
            {"name": "is_default", "type": "tinyint", "purpose": "Default flag"},
            {"name": "option_value", "type": "varchar", "purpose": "Internal value"}
          ]
        },
        {
          "table_name": "forms",
          "description": "Metadata linking form type, form ID, encounter, and patient.",
          "fields": [
            {"name": "id", "type": "int PK", "purpose": "Form instance ID"},
            {"name": "pid", "type": "int FK", "purpose": "Patient ID"},
            {"name": "encounter", "type": "int", "purpose": "Encounter ID"},
            {"name": "form_name", "type": "varchar", "purpose": "Form directory name"},
            {"name": "form_id", "type": "int", "purpose": "ID within the specific form table"},
            {"name": "date", "type": "datetime", "purpose": "Creation date"},
            {"name": "authorized", "type": "tinyint", "purpose": "Authorization status"},
            {"name": "activity", "type": "tinyint", "purpose": "Active flag"}
          ]
        },
        {
          "table_name": "lbf_data",
          "description": "Generic storage for layout-based form data.",
          "fields": [
            {"name": "id", "type": "int PK", "purpose": "Record ID"},
            {"name": "pid", "type": "int FK", "purpose": "Patient ID"},
            {"name": "encounter", "type": "int", "purpose": "Encounter ID"},
            {"name": "form_id", "type": "varchar", "purpose": "Form identifier"},
            {"name": "field_id", "type": "varchar", "purpose": "Field column name"},
            {"name": "field_value", "type": "text", "purpose": "Value stored"},
            {"name": "date", "type": "datetime", "purpose": "Record date"}
          ]
        }
      ]
    },
    {
      "layer_name": "Medical Issues, Problems, & Allergies",
      "description": "Unified storage for clinical concerns, including problems, allergies, medications, devices, and health concerns.",
      "tables": [
        {
          "table_name": "lists",
          "description": "Unified storage for patient issues.",
          "fields": [
            {"name": "id", "type": "bigint(20) PK", "purpose": "Issue record ID"},
            {"name": "pid", "type": "bigint(20) FK", "purpose": "Patient ID"},
            {"name": "type", "type": "varchar", "purpose": "Issue category (see notes for types)"},
            {"name": "title", "type": "varchar", "purpose": "Issue description"},
            {"name": "begdate", "type": "date", "purpose": "Start date"},
            {"name": "enddate", "type": "date", "purpose": "End date"},
            {"name": "diagnosis", "type": "varchar", "purpose": "Associated diagnosis code"},
            {"name": "outcome", "type": "varchar", "purpose": "Resolution status"},
            {"name": "occurrence", "type": "varchar", "purpose": "Frequency (for medications)"},
            {"name": "reaction", "type": "varchar", "purpose": "Allergy reaction"}
          ]
        },
        {
          "table_name": "issue_encounter",
          "description": "Links issues to specific encounters for provenance/evidence.",
          "fields": [
            {"name": "id", "type": "int PK", "purpose": "Link ID"},
            {"name": "list_id", "type": "int FK", "purpose": "References lists.id"},
            {"name": "encounter", "type": "int", "purpose": "Encounter ID"}
          ]
        }
      ]
    },
    {
      "layer_name": "Prescriptions & Medications",
      "description": "Medication ordering and e‑prescribing.",
      "tables": [
        {
          "table_name": "prescriptions",
          "description": "Manages patient medication orders.",
          "fields": [
            {"name": "id", "type": "bigint(20) PK", "purpose": "Prescription record ID"},
            {"name": "pid", "type": "bigint(20) FK", "purpose": "Patient ID"},
            {"name": "encounter", "type": "int", "purpose": "Associated encounter"},
            {"name": "drug", "type": "varchar", "purpose": "Medication name/identifier"},
            {"name": "dosage", "type": "varchar", "purpose": "Prescribed dosage"},
            {"name": "quantity", "type": "varchar", "purpose": "Dispensed quantity"},
            {"name": "refills", "type": "int", "purpose": "Number of refills"},
            {"name": "date_ordered", "type": "datetime", "purpose": "Order date"},
            {"name": "status", "type": "varchar", "purpose": "Prescription status"}
          ]
        },
        {
          "table_name": "drugs",
          "description": "Compendium of available medications.",
          "fields": [
            {"name": "id", "type": "int PK", "purpose": "Drug ID"},
            {"name": "name", "type": "varchar", "purpose": "Drug name"},
            {"name": "code", "type": "varchar", "purpose": "NDC or other code"},
            {"name": "category", "type": "varchar", "purpose": "Drug category"},
            {"name": "unit", "type": "varchar", "purpose": "Dispensing unit"}
          ]
        }
      ]
    },
    {
      "layer_name": "Insurance & Coverage",
      "description": "Patient insurance policies, companies, and eligibility.",
      "tables": [
        {
          "table_name": "insurance_data",
          "description": "Stores insurance policies with support for primary, secondary, and tertiary coverage.",
          "fields": [
            {"name": "id", "type": "bigint(20) PK", "purpose": "Insurance record ID"},
            {"name": "uuid", "type": "binary(16) UK", "purpose": "FHIR Coverage resource ID"},
            {"name": "pid", "type": "bigint(20) FK", "purpose": "Patient ID"},
            {"name": "type", "type": "enum('primary','secondary','tertiary')", "purpose": "Coverage level"},
            {"name": "provider", "type": "int(11) FK", "purpose": "Insurance company (references insurance_companies.id)"},
            {"name": "plan_name", "type": "varchar(255)", "purpose": "Plan name"},
            {"name": "policy_number", "type": "varchar", "purpose": "Policy number"},
            {"name": "group_number", "type": "varchar", "purpose": "Group number"},
            {"name": "subscriber_fname", "type": "varchar", "purpose": "Subscriber first name"},
            {"name": "subscriber_lname", "type": "varchar", "purpose": "Subscriber last name"},
            {"name": "subscriber_DOB", "type": "date", "purpose": "Subscriber date of birth"},
            {"name": "subscriber_relationship", "type": "varchar", "purpose": "Relationship to patient"},
            {"name": "effective_date", "type": "date", "purpose": "Coverage effective date"},
            {"name": "expiration_date", "type": "date", "purpose": "Coverage expiration date"},
            {"name": "copay", "type": "decimal", "purpose": "Copay amount"}
          ]
        },
        {
          "table_name": "insurance_companies",
          "description": "Insurance company names and contact information.",
          "fields": [
            {"name": "id", "type": "int PK", "purpose": "Company ID"},
            {"name": "name", "type": "varchar", "purpose": "Company name"},
            {"name": "address", "type": "varchar", "purpose": "Street address"},
            {"name": "city", "type": "varchar", "purpose": "City"},
            {"name": "state", "type": "varchar", "purpose": "State"},
            {"name": "zip", "type": "varchar", "purpose": "ZIP"},
            {"name": "phone", "type": "varchar", "purpose": "Phone number"}
          ]
        },
        {
          "table_name": "eligibility_verification",
          "description": "Tracks insurance eligibility checks.",
          "fields": [
            {"name": "id", "type": "bigint(20) PK", "purpose": "Verification record"},
            {"name": "insurance_id", "type": "bigint(19) FK", "purpose": "References insurance_data"},
            {"name": "eligibility_check_date", "type": "DATETIME", "purpose": "Date of check"},
            {"name": "response", "type": "text", "purpose": "Raw eligibility response"}
          ]
        }
      ]
    },
    {
      "layer_name": "Finance & Accounts Receivable",
      "description": "Billing, payments, adjustments, and insurance EOB processing.",
      "tables": [
        {
          "table_name": "ar_activity",
          "description": "Primary repository for accounts receivable transactions. Each encounter generates multiple rows (one per payer).",
          "fields": [
            {"name": "id", "type": "bigint(20) PK", "purpose": "Transaction record ID"},
            {"name": "pid", "type": "bigint(20) FK", "purpose": "Patient ID"},
            {"name": "encounter", "type": "int", "purpose": "Associated encounter"},
            {"name": "sequence_no", "type": "int", "purpose": "Sequence number within the encounter"},
            {"name": "code", "type": "varchar", "purpose": "Procedure code (CPT/HCPCS)"},
            {"name": "modifier", "type": "varchar", "purpose": "Procedure modifier"},
            {"name": "payer_type", "type": "tinyint(3)", "purpose": "0=Patient, 1=Primary Insurance, 2=Secondary Insurance"},
            {"name": "post_time", "type": "datetime", "purpose": "Date and time of posting"},
            {"name": "post_user", "type": "int(11) FK", "purpose": "User who posted the transaction"},
            {"name": "session_id", "type": "int(11) FK", "purpose": "Links to ar_session for batch EOB processing"},
            {"name": "memo", "type": "text", "purpose": "Transaction memo/note"},
            {"name": "pay_amount", "type": "decimal(12,2)", "purpose": "Payment amount"},
            {"name": "adj_amount", "type": "decimal(12,2)", "purpose": "Adjustment amount"}
          ]
        },
        {
          "table_name": "ar_session",
          "description": "Represents a batch session for insurance EOB processing.",
          "fields": [
            {"name": "session_id", "type": "int(11) PK", "purpose": "Session identifier"},
            {"name": "payer_id", "type": "int(11) FK", "purpose": "Payer (references insurance_companies.id)"},
            {"name": "user_id", "type": "int(11) FK", "purpose": "User who created/posted the session"},
            {"name": "closed", "type": "tinyint(1)", "purpose": "1=closed/completed, 0=open"},
            {"name": "reference", "type": "varchar", "purpose": "Check number or EOB reference number"}
          ]
        }
      ]
    },
    {
      "layer_name": "Document Management",
      "description": "Stores metadata for all patient documents (images, PDFs, scans).",
      "tables": [
        {
          "table_name": "documents",
          "description": "Metadata for patient documents.",
          "fields": [
            {"name": "id", "type": "int PK", "purpose": "Primary key"},
            {"name": "uuid", "type": "binary(16)", "purpose": "Universal unique identifier"},
            {"name": "foreign_id", "type": "int", "purpose": "Patient ID"},
            {"name": "foreign_reference_id", "type": "int", "purpose": "Reference to other table records"},
            {"name": "foreign_reference_table", "type": "varchar", "purpose": "Table name for foreign reference"},
            {"name": "type", "type": "enum", "purpose": "Document type classification"},
            {"name": "url", "type": "varchar", "purpose": "File path or identifier"},
            {"name": "thumb_url", "type": "varchar", "purpose": "Thumbnail file path"},
            {"name": "mimetype", "type": "varchar", "purpose": "MIME type"},
            {"name": "size", "type": "int", "purpose": "File size in bytes"},
            {"name": "date", "type": "datetime", "purpose": "Upload timestamp"},
            {"name": "date_expires", "type": "datetime", "purpose": "Expiration date"},
            {"name": "docdate", "type": "date", "purpose": "Logical document date"},
            {"name": "name", "type": "varchar", "purpose": "Human-readable filename"},
            {"name": "hash", "type": "varchar", "purpose": "SHA1 or SHA3-512 hash for validation"},
            {"name": "owner", "type": "int", "purpose": "User ID who uploaded"},
            {"name": "encrypted", "type": "tinyint", "purpose": "0=not encrypted, 1=encrypted"},
            {"name": "storagemethod", "type": "tinyint", "purpose": "0=filesystem, 1=CouchDB"},
            {"name": "couch_docid", "type": "varchar", "purpose": "CouchDB document ID"},
            {"name": "couch_revid", "type": "varchar", "purpose": "CouchDB revision ID"},
            {"name": "path_depth", "type": "int", "purpose": "Directory depth for filesystem"},
            {"name": "list_id", "type": "int", "purpose": "Reference to issues/problems"},
            {"name": "encounter_id", "type": "int", "purpose": "Reference to encounter"},
            {"name": "deleted", "type": "tinyint", "purpose": "Soft delete flag"}
          ]
        }
      ]
    },
    {
      "layer_name": "Clinical Rules & Quality Measures",
      "description": "Decision support rules, quality measures, and Meaningful Use tracking.",
      "tables": [
        {
          "table_name": "clinical_rules",
          "description": "Defines clinical decision support rules and quality measures.",
          "fields": [
            {"name": "id", "type": "int PK", "purpose": "Rule identifier"},
            {"name": "pid", "type": "bigint(20)", "purpose": "Patient ID (per-patient rule status)"},
            {"name": "active_alert_flag", "type": "tinyint(1)", "purpose": "Active alert flag"},
            {"name": "passive_alert_flag", "type": "tinyint(1)", "purpose": "Passive alert flag"},
            {"name": "cqm_flag", "type": "tinyint(1)", "purpose": "Clinical Quality Measure flag"},
            {"name": "cqm_2011_flag", "type": "tinyint(1)", "purpose": "2011 CQM flag"},
            {"name": "amc_flag", "type": "tinyint(1)", "purpose": "Meaningful Use (AMC) flag"},
            {"name": "patient_reminder_flag", "type": "tinyint(1)", "purpose": "Patient reminder flag"}
          ]
        },
        {
          "table_name": "amc_misc_data",
          "description": "Tracks Meaningful Use (AMC) data.",
          "fields": [
            {"name": "amc_id", "type": "varchar(31)", "purpose": "Maps to clinical_rules list_options"},
            {"name": "pid", "type": "bigint(20)", "purpose": "Patient ID"},
            {"name": "map_category", "type": "varchar(255)", "purpose": "Object category (prescriptions, etc.)"},
            {"name": "map_id", "type": "bigint(20)", "purpose": "Object ID"},
            {"name": "date_created", "type": "datetime", "purpose": "Creation date"},
            {"name": "date_completed", "type": "datetime", "purpose": "Completion date"},
            {"name": "soc_provided", "type": "datetime", "purpose": "Standard of care provided date"}
          ]
        }
      ]
    },
    {
      "layer_name": "Scheduling & Appointments",
      "description": "Appointment types and categories.",
      "tables": [
        {
          "table_name": "openemr_postcalendar_categories",
          "description": "Defines appointment types and categories.",
          "fields": [
            {"name": "id", "type": "int PK", "purpose": "Category ID"},
            {"name": "name", "type": "varchar", "purpose": "Category name"},
            {"name": "color", "type": "varchar", "purpose": "Display color"},
            {"name": "active", "type": "tinyint", "purpose": "Active flag"}
          ]
        }
      ]
    },
    {
      "layer_name": "Procedures & Labs",
      "description": "Compendium of procedures and laboratory tests.",
      "tables": [
        {
          "table_name": "procedure_type",
          "description": "Holds the compendium of possible procedures and laboratory tests.",
          "fields": [
            {"name": "id", "type": "int PK", "purpose": "Procedure identifier"},
            {"name": "name", "type": "varchar", "purpose": "Procedure name"},
            {"name": "code", "type": "varchar", "purpose": "Procedure code"},
            {"name": "category", "type": "varchar", "purpose": "Procedure category"},
            {"name": "price", "type": "decimal", "purpose": "Standard price"}
          ]
        }
      ]
    },
    {
      "layer_name": "Patient Portal & API",
      "description": "API access logging and integration.",
      "tables": [
        {
          "table_name": "api_log",
          "description": "Tracks API access and requests.",
          "fields": [
            {"name": "id", "type": "bigint(20) PK", "purpose": "Log entry ID"},
            {"name": "log_id", "type": "int(11)", "purpose": "Log identifier"},
            {"name": "user_id", "type": "bigint(20)", "purpose": "User ID"},
            {"name": "patient_id", "type": "bigint(20)", "purpose": "Patient ID"},
            {"name": "ip_address", "type": "varchar(255)", "purpose": "Client IP"},
            {"name": "method", "type": "varchar(20)", "purpose": "HTTP method"},
            {"name": "request", "type": "varchar(255)", "purpose": "Request endpoint"},
            {"name": "request_url", "type": "text", "purpose": "Full request URL"},
            {"name": "request_body", "type": "longtext", "purpose": "Request payload"},
            {"name": "response", "type": "longtext", "purpose": "Response data"}
          ]
        }
      ]
    },
    {
      "layer_name": "Amendments & Record Corrections",
      "description": "Patient record amendment requests (HIPAA correction rights) and audit trail.",
      "tables": [
        {
          "table_name": "amendments",
          "description": "Tracks patient record amendment requests.",
          "fields": [
            {"name": "amendment_id", "type": "int(11) PK", "purpose": "Amendment ID"},
            {"name": "amendment_date", "type": "date", "purpose": "Request date"},
            {"name": "amendment_by", "type": "varchar(50)", "purpose": "Requesting party"},
            {"name": "amendment_status", "type": "varchar(50)", "purpose": "Status: accepted/rejected/null"},
            {"name": "pid", "type": "bigint(20) FK", "purpose": "Patient ID"},
            {"name": "amendment_desc", "type": "text", "purpose": "Amendment details"},
            {"name": "created_by", "type": "int(11) FK", "purpose": "Created by user"},
            {"name": "modified_by", "type": "int(11) FK", "purpose": "Modified by user"},
            {"name": "created_time", "type": "timestamp", "purpose": "Creation timestamp"},
            {"name": "modified_time", "type": "timestamp", "purpose": "Modification timestamp"}
          ]
        },
        {
          "table_name": "amendments_history",
          "description": "Tracks amendment status changes over time.",
          "fields": [
            {"name": "amendment_id", "type": "int(11)", "purpose": "Amendment ID"},
            {"name": "amendment_note", "type": "text", "purpose": "Amendment note"},
            {"name": "amendment_status", "type": "VARCHAR(50)", "purpose": "Status change"},
            {"name": "created_by", "type": "int(11) FK", "purpose": "Created by user"},
            {"name": "created_time", "type": "timestamp", "purpose": "Change timestamp"}
          ]
        }
      ]
    }
  ],
  "summary": "This extraction covers the core tables and fields of OpenEMR, organized into 13 logical layers. The actual database contains approximately 250 tables; this document focuses on the most clinically and administratively significant ones. For the complete schema, refer to the official database.sql."
}

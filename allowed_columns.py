# Correct column names for each table, used to catch misspelled or extra columns.
# Keys match the table names in `tables` (conditions.py).
# All note tables (note_2, note_contact, ...) use the "note" list.
# A table with a missing or empty list is skipped.

allowed_columns = {
    "candidate": [
        "id", "srno", "firstname", "lastname", "emailid", "genderid",
        "contactnumber", "qualificationid", "specialization", "locationid", "workexpyr", "workexpmonth",
        "candidatedob", "currentsalary", "salaryexpectation", "resume", "resumefilename", "willingtorelocate",
        "lastorganisation", "currentstatus", "noticeperiod", "currencyid", "slug", "authid",
        "resumeupdatedon", "resumeupdaterequestedon", "requestresumelinkstatus", "resumeaddedon", "profilepic", "profilefacebook",
        "profilegithub", "profiletwitter", "profilelinkedin", "deleted", "ownerid", "accountid",
        "createdby", "createdon", "updatedby", "updatedon", "locality", "city",
        "lng", "relevantexperience", "position", "canaccess", "availablefrom", "salarytype",
        "source", "sourceadded", "languageskills", "skill", "isduplicate", "address",
        "lat", "sourceid", "migration_reserved1", "migration_reserved2", "email_opt_out", "profilexing",
        "unavailable", "availability_updated_by", "sms_consent", "sovren_document_id", "state", "country",
        "processed", "email_opt_out_source", "merge_flag", "formatted_contact_number", "formatted_profile_linkedin", "external_profile_updated_on",
        "sms_opt_out", "postal_code", "sms_consent_method", "sms_consent_recorded_by", "sms_consent_recorded_on",
    ],
    "company": [
        "id", "parent_company_id", "parent_company_slug", "haschildren", "hasparent", "srno",
        "industryid", "companyname", "logo", "slug", "ownerid", "accountid",
        "createdby", "createdon", "updatedby", "updatedon", "city", "lat",
        "lng", "deleted", "website", "totalopenjob", "totalclosedjob", "totalonholdjob",
        "totalcanceledjob", "profilefacebook", "profiletwitter", "profilelinkedin", "address", "sourceid",
        "migration_reserved1", "migration_reserved2", "aboutcompany", "vms_mapped", "merge_flag", "sanitized_website",
        "formatted_profile_linkedin", "locality", "state", "country", "postal_code", "linkedin_id",
        "monster_board_company_name", "indeed_opted_out",
    ],
    "contact": [
        "id", "srno", "companyid", "companyslug", "firstname", "lastname",
        "email", "contactnumber", "photo", "slug", "ownerid", "accountid",
        "createdby", "createdon", "updatedby", "updatedon", "city", "lat",
        "lng", "address", "locality", "deleted", "designation", "profilefacebook",
        "profiletwitter", "profilelinkedin", "stageid", "canaccess", "relatedtocandidate", "sourceid",
        "migration_reserved1", "migration_reserved2", "email_opt_out", "vms_mapped", "sms_consent", "profilexing",
        "email_opt_out_source", "merge_flag", "formatted_profile_linkedin", "sms_opt_out", "state", "country",
        "postal_code", "formatted_contact_number", "sms_consent_method", "sms_consent_recorded_by", "sms_consent_recorded_on",
    ],
    "job": [
        "id", "srno", "name", "description", "qualificationid", "specialization",
        "minexperienceinyears", "maxexperienceinyears", "annualsalarymin", "annualsalarymax", "noofopenings", "jobstatus",
        "companyid", "contactid", "currencyid", "slug", "allowapply", "jdtext",
        "details", "detailfilename", "deleted", "collaborator", "authid", "ownerid",
        "accountid", "createdby", "createdon", "updatedby", "updatedon", "jobpostingdate",
        "locality", "city", "lat", "lng", "address", "state",
        "country", "jobpostingstatus", "jobcode", "showcompany", "showaccountname", "canaccess",
        "salarytype", "jobstatuscomment", "jobquestions", "sharecandidatefields", "submitcandidateemailsenton", "cvljobpostingid",
        "sourceid", "migration_reserved1", "migration_reserved2", "hiring_pipeline_id", "archived", "job_type",
        "job_category", "mapped_pending_job_id", "closed_logicmelon_advert", "enable_vms_link", "job_skill", "kanban_visible_fields",
        "job_document_id", "remote", "postalcode", "merge_flag", "job_online_candidate_list_passcode", "pay_rate_dep",
        "bill_rate_dep", "pay_rate", "bill_rate", "job_function", "job_industry", "last_posted_on_opn",
        "calculate_charge_by", "margin_percentage", "markup_percentage", "rate_type",
    ],
    "job_assignment": [
        "id", "jobid", "candidateid", "candidatestatusid", "billingdate", "billingamount",
        "tax", "total", "remark", "updatedbytype", "ownerid", "accountid",
        "createdby", "createdon", "updatedby", "updatedon", "share", "joiningdate",
        "stagedate", "paymentstatusid", "invoiceid", "jobname", "candidatename", "companyname",
        "contactname", "jobslug", "candidateslug", "companyslug", "contactslug", "invoiceurl",
        "clientfeedback", "formatted_cv", "coverletter", "portfolio", "other_file_1", "other_file_2",
        "client_id", "migration_reserved1", "is_deleted",
    ],
    "deal": [
        "id", "srno", "name", "dealstage", "dealvalue", "dealpercentagevalue",
        "closedate", "dealtype", "slug", "relatedcompany", "relatedcandidate", "archived",
        "ownerid", "accountid", "createdby", "createdon", "updatedby", "updatedon",
        "sourceid", "related_job", "split_type", "migration_reserved1", "migration_reserved2", "migration_reserved3",
        "migration_reserved4", "migration_reserved5",
    ],
    "note": [
        "id", "relatedto", "relatedtotypeid", "relatedtoname", "description", "title",
        "status", "type", "enddate", "startdate", "reminderdate", "creatorname",
        "address", "allday", "ownerid", "accountid", "createdby", "createdon",
        "updatedby", "updatedon", "eventid", "relatedtocompany", "emailbatchid", "mentionedusers",
        "reminder", "htmllink", "deleted", "calendarid", "pin", "notetype",
    ],
}

# meeting and task use the same columns as note
allowed_columns["meeting"] = allowed_columns["note"]
allowed_columns["task"] = allowed_columns["note"]

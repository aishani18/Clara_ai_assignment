Automation Pipeline

Pipeline A – Demo Call Processing

1. Load demo transcript
2. Run extraction script
3. Generate account memo JSON
4. Generate Retell agent spec v1
5. Store output in outputs/accounts/<account_id>/v1

Pipeline B – Onboarding Update

1. Load onboarding transcript
2. Extract updated rules
3. Update account memo
4. Generate v2 agent spec
5. Save changelog
6. Store outputs in outputs/accounts/<account_id>/v2

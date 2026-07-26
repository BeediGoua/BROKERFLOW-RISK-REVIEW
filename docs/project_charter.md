# BrokerFlow Project Charter

## Business problem

Credit analysts receive heterogeneous applications containing structured
financial information, document-status information and unstructured notes.
A probability of default alone is insufficient to prioritize reviews because
applications may also be incomplete, contradictory or outside the model's
reliable operating range.

## User

The primary user is a credit analyst or underwriter.

## System objective

Estimate credit risk and recommend a review workflow while preserving
human responsibility for the final lending decision.

## Model output

A calibrated probability of default.

## Workflow output

- STANDARD_REVIEW
- PRIORITY_REVIEW
- REQUEST_INFORMATION
- ESCALATE

## Role of the LLM

The LLM may:
- extract predefined signals from notes;
- write a summary from validated facts.

The LLM may not:
- change the probability;
- change the workflow recommendation;
- create new reason codes;
- accept or reject a credit application.

## Non-goals

The system is not:
- an automated lending decision system;
- a production banking system;
- a regulatory-compliance certification;
- a fraud-detection system;
- an OCR system.
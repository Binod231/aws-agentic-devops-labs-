# Module: Multi-Region Event Bridge Pipeline

## Functional Specifications (EARS Syntax)

### Rule 1: Payload Validation

* **Trigger & Action:** WHEN a new JSON payload arrives via the REST API,
  THE SYSTEM SHALL verify that the `version_id` field uses correct Semantic
  Versioning (e.g., 1.0.4).

* **Failure Exception:** WHEN the validation fails, THE SYSTEM SHALL block
  the request, log a warning to CloudWatch, and return an HTTP 422 error code.

### Rule 2: Compliance-Based Routing Boundaries

* **Trigger & Action:** WHEN the incoming payload's `origin_country` field
  equals `'EU'`, THE SYSTEM SHALL route the traffic exclusively to the `eu-west-1` region.

* **Trigger & Action:** WHEN the incoming payload's `origin_country` field
  equals `'US'`, THE SYSTEM SHALL route the traffic exclusively to the `us-east-1` region.

# Web service discovery

Use this workflow only for web services included in a written assessment scope.

## Objectives

- Inventory approved HTTP and HTTPS services.
- Record observable protocol and certificate metadata.
- Identify redirects and basic service information without attempting authentication or exploitation.

## Process

1. Confirm the hostname/IP and port are explicitly in scope.
2. Confirm whether HTTP probing is allowed and what rate limit applies.
3. Select only low-impact, documented checks.
4. Record the source vantage point and timestamp.
5. Avoid submitting credentials, forms, or state-changing requests unless separately approved.
6. Review output for sensitive banners and redact them before broader sharing.

This guide intentionally does not supply a mass-target discovery or directory brute-force workflow.

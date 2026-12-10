# Authorized network assessment workflow

This guide describes process controls, not a universal scan recipe.

## 1. Scope and approvals

Obtain written authorization and an explicit target list. Record excluded hosts, allowed techniques, testing window, rate limits, and emergency contacts. Confirm that cloud, hosting, and third-party providers permit the planned activity.

## 2. Plan the least-impact method

Choose only the discovery and service-identification methods needed to meet the approved objective. Avoid intrusive NSE categories unless the written scope specifically permits them. Coordinate with operations and monitoring teams.

## 3. Execute in a controlled environment

Use a managed workstation, approved Nmap version, scoped target file, and the engagement's rate limits. Do not broaden the target range based on discovery results without written approval.

## 4. Protect the output

Store XML and other artifacts in an access-controlled location. Remove secrets and personal data from reports. Preserve timestamps, scanner version, and scope details.

## 5. Validate and report

Distinguish observed facts from inferred versions or potential vulnerabilities. Confirm high-impact findings with the system owner using an approved method. Document limitations and false-positive potential.

## 6. Close out

Stop scans at the approved end time, notify the owner, transfer results securely, and delete temporary artifacts according to the agreed retention schedule.

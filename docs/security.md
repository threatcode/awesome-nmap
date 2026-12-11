# Security and responsible use

Nmap is a dual-use tool. Use it only on networks and systems you own or where you have explicit permission to test.

## Authorization and scope

Written authorization should identify target IPs/domains, excluded systems, allowed scan types, time windows, rate limits, data retention, third-party dependencies, and an emergency stop contact. Do not infer authorization from public accessibility, a bug bounty logo, or a network relationship. The [authorized assessment guide](guides/authorized-assessment.md) walks through scope documentation in practice.

## Minimize impact

- Start with the least intrusive technique that answers the approved question.
- Coordinate scans with system owners and monitoring teams.
- Avoid testing production systems unless explicitly approved.
- Do not run brute-force, exploit, denial-of-service, or fuzzing scripts without a specific authorization that covers them.
- Stop immediately if the agreed scope is unclear or an unexpected impact occurs.

## NSE scripts

NSE scripts are not sandboxed. Review script source, arguments, side effects, and data handling. Upstream category labels are useful metadata but are not a substitute for assessment.

## Results handling

Scan results may reveal internal hosts, software versions, services, and infrastructure relationships. Store them securely, minimize distribution, and delete them according to the engagement's retention policy.

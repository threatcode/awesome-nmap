# Example profiles

These examples are documentation aids, not an automation runner. Review your local Nmap manual and use a machine you own or administer. Do not substitute public or third-party targets.

## Localhost service inventory

```bash
nmap -sT -sV -oX localhost.xml 127.0.0.1
```

## Lab host inventory

Replace `192.0.2.10` only with an address in a lab or assessment scope where you have explicit permission. `192.0.2.0/24` is reserved for documentation examples; do not assume a live target belongs to you.

```bash
nmap -sT -sV -oX lab-host.xml 192.0.2.10
```

Do not add broad subnet ranges, stealth techniques, brute-force options, exploit scripts, or denial-of-service checks to examples without a clearly scoped educational need and authorization context.

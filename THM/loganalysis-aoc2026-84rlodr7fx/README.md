# Footprints in the Snow — SSH Log Analysis

- **Room:** Footprints in the Snow (`loganalysis-aoc2026-84rlodr7fx`)
- **URL:** https://tryhackme.com/room/loganalysis-aoc2026-84rlodr7fx
- **Difficulty:** Easy
- **Type:** Walkthrough (Advent of Cyber 2026, Day 16)
- **Tier:** Free
- **Tags:** Log Analysis, SSH, Brute Force, Blue Team, Linux

## Scenario summary

The **GET Bandits** have found a forgotten server on Wareville's network. McSkidy's SOC team saw hundreds of failed logins, but the server was compromised before they could block the source. The job is to read the server's SSH authentication logs and work out where the attack came from, which accounts it targeted, and when a password was cracked.

## Summary of answers

| Task | Question | Answer |
|------|----------|--------|
| Task 1, Q1 | I have started the machine and am ready for the next tasks! | `(no answer needed)` |
| Task 2, Q1 | What UID number do you see after running the `id` command on the compromised host? | `1002` |
| Task 3, Q1 | Which tool do attackers regularly use for brute-force attacks? | `Hydra` |
| Task 4, Q1 | Was the server actually under a brute-force attack? | `Yea` |
| Task 4, Q2 | Which IP address was used for the brute-force attack? | `192.168.130.54` |
| Task 4, Q3 | Which users were targeted by the brute-force attack? (alphabetical order) | `it-admin, it-backup, it-support` |
| Task 4, Q4 | Which of the user accounts actually exists on the system? | `it-support` |
| Task 4, Q5 | When was the active user's password first cracked during the brute-force attack? | `2026-07-28 10:27:29` |

## Step-by-step walkthrough

### 1. Connect to the compromised host

Start the lab machine and log in over SSH with the credentials from the Task 1 connection card:

```bash
ssh analyst@<MACHINE_IP>
id
```

```text
uid=1002(analyst) gid=1002(analyst) groups=1002(analyst),4(adm),27(sudo)
```

The UID is `1002`. Membership of the `adm` group is what lets `analyst` read the logs in `/var/log` without `sudo`.

### 2. Know the attacker's tool

SSH password guessing is usually automated. The room introduces **Hydra**, which tries every password in a wordlist against a username:

```bash
hydra -l username -P passwords.txt ssh://<MACHINE_IP>
```

This is noisy: every wrong guess leaves a `Failed password` line in the target's authentication log.

### 3. Open the right log file

```bash
ls -la /var/log/auth.log*
```

The attack is in the rotated log, `/var/log/auth.log.1`, which is the file the task names. The live `/var/log/auth.log` only covers the current session, so the logins it shows are your own.

### 4. Confirm the brute force and find its source

```bash
grep -c "Failed password" /var/log/auth.log.1
```

```text
1200
```

Group the attempts by result, username and source IP:

```bash
grep -oE "(Failed|Accepted) password for (invalid user )?[^ ]+ from [0-9.]+" /var/log/auth.log.1 | sort | uniq -c
```

```text
      2 Accepted password for it-support from 192.168.130.54
    425 Failed password for invalid user it-admin from 192.168.130.54
    430 Failed password for invalid user it-backup from 192.168.130.54
    345 Failed password for it-support from 192.168.130.54
```

There were 1,200 failures in under five minutes (10:24:36 to 10:29:25), all from `192.168.130.54`, against three usernames: `it-admin`, `it-backup` and `it-support`.

### 5. Find the account that really exists

`invalid user` means the username does not exist on the system. Only `it-support` appears without it, and `/etc/passwd` confirms this:

```bash
grep "^it-" /etc/passwd
```

```text
it-support:x:1001:1001::/home/it-support:/bin/bash
```

### 6. Find when the password was cracked

```bash
grep "Accepted password" /var/log/auth.log.1
```

```text
2026-07-28T10:27:29.630578+00:00 cort-srv sshd[2036]: Accepted password for it-support from 192.168.130.54 port 50260 ssh2
2026-07-28T10:34:00.742491+00:00 cort-srv sshd[2355]: Accepted password for it-support from 192.168.130.54 port 50600 ssh2
```

The first success, at `2026-07-28 10:27:29`, came in the middle of the failed attempts, so that is when the password was cracked. The 10:34:00 login came several minutes after the guessing had stopped, which suggests the attacker returned with the working password.

## Defending SSH

- **Use SSH keys and turn off password logins** (`PasswordAuthentication no`), which removes the password-guessing route entirely.
- **Limit repeated failures** with a tool such as `fail2ban`, and restrict SSH to trusted networks or a VPN.
- **Use strong, unique passwords** wherever password logins must stay enabled.
- **Alert on the pattern**, especially many failures from one IP followed by an `Accepted password`.

## Key takeaways

- Check rotated logs (`auth.log.1`, `auth.log.2.gz`) as well as the live file.
- Separate your own logins from the evidence before naming an attacker.
- `invalid user` quickly separates guessed usernames from real accounts.

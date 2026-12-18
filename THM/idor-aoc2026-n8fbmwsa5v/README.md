# Next Door Neighbour — IDOR

- **Room:** Next Door Neighbour (`idor-aoc2026-n8fbmwsa5v`)
- **URL:** https://tryhackme.com/room/idor-aoc2026-n8fbmwsa5v
- **Difficulty:** Easy
- **Type:** Walkthrough (Advent of Cyber 2026, Day 9)
- **Tier:** Free
- **Tags:** Web, IDOR,broken access control, Enumeration

## Scenario summary

The Wareville Gazette subscriber portal stores names, addresses, subscription details, and private account notes for every subscriber. SOC analyst McSkidy logs in with her own legitimate account and notices the address bar decides which account is displayed: `http://<MACHINE_IP>/account.php?user_id=54`. Changing the number loads other subscribers' accounts with no authorisation check — a textbook Insecure Direct Object Reference (IDOR). The oldest account (`user_id=1`) belongs to the Gazette's head of security and holds the flag in its private notes.

## Summary of flags / answers

| Task | Question | Answer |
|------|----------|--------|
| Task 1, Q1 | I have successfully started my machine instance | (completion confirmation — start the lab machine) |
| Task 2, Q1 | What is the name of the parameter in the address bar that decides which account is displayed? | `user_id` |
| Task 2, Q2 | What flag is stored in the head of security's account notes? | `THM{n3v3r_ch3ck3d_th3_t1ck3t}` |
| Task 3, Q1 | Promo link to the `idor` room (not a flag) | n/a |

## Step-by-step walkthrough

### 1. Start the lab machine and open the portal

Click **Start Lab Machine** in Task 1 (~2 minutes to boot), then open `http://<MACHINE_IP>/`. You land on the Gazette Subscribers sign-in page (`/index.php`, username/password form, POST to itself) — no public links to any account page.

Confirm the portal requires authentication before changing anything:

```bash
curl -s -i "http://<MACHINE_IP>/account.php?user_id=1"
# HTTP/1.1 302 Found
# Location: /index.php
```

Unauthenticated requests are bounced to login. That proves *authentication* exists. It says nothing about *authorisation* — keep that distinction in mind.

### 2. Log in as McSkidy and notice your own slot number

The room gives you a real subscriber login:

```text
mcskidy:h0meAl0ne2026
```

In a browser, sign in and you land on:

```text
http://<MACHINE_IP>/account.php?user_id=54
```

Headlessly, the same login (with a cookie jar to carry `PHPSESSID`):

```bash
curl -s -c cookies.txt -b cookies.txt -d "username=mcskidy&password=h0meAl0ne2026" http://<MACHINE_IP>/index.php
# 302 Found
# Location: /account.php?user_id=54
```

Your own account page shows: McSkidy, Subscriber reference 54, Print and online, `mcskidy@tbfc.thm`, 14 Frostmill Road, Wareville, member since November 2019, notes "Delivery paused over the holidays. Subscriber asked to be contacted by email only."

**The key observation:** look at the address bar, not the page. Everything after `?` is a name=value *parameter*: name `user_id`, value `54`. The page shows her account because the address says 54 — not because she signed in as herself (step 4 proves this).

### 3. Change one number — the IDOR

Click the address bar, change `54` → `1`, press Enter. A completely different account loads: Wendell Barlowe, Subscriber reference 1, "Staff account, Head of Security", `wendell.barlowe@gazette.thm`, 2 Quay Cottages, member since March 2004 — plus his private notes.

Headlessly (same session cookie):

```bash
curl -s -b cookies.txt "http://<MACHINE_IP>/account.php?user_id=1"
```

No tools, no payload, nothing unusual in a log. You asked for a different number and the site handed it over.

### 4. Confirm enumeration works (every number is a real account)

Accounts are created in order, so low numbers are the oldest accounts — usually the people who set the system up. Spot-check `user_id=2`:

```bash
curl -s -b cookies.txt "http://<MACHINE_IP>/account.php?user_id=2"
# Marguerite Holloway, Subscriber reference 2, Online only,
# marguerite.holloway@wareville.thm, 7 Mistletoe Close, member since 2011
```

Every subscriber sits behind one guessable number. An attacker would script `1..N` and empty the database in minutes — this is *enumeration*.

### 5. Read the flag in the head of security's notes

`user_id=1` (Wendell Barlowe, Head of Security) private account notes — verified live:

```text
Reminder to self: the pattern is the same in every case. Every household
that clicked had somebody named on our own staff page, and every one of
those emails quoted something the Gazette had already published itself.
Whoever is doing this read the town first and then wrote to it. I have put
that to the council twice now and been told both times not to alarm anyone.

Portal recovery key: THM{n3v3r_ch3ck3d_th3_t1ck3t}
```

Submit `THM{n3v3r_ch3ck3d_th3_t1ck3t}` for Task 2, Q2.

### 6. Why it worked — authentication ≠ authorisation

McSkidy logged in properly, yet could read anyone's account. Two different checks answer two different questions:

| Check | Question | Here |
|-------|----------|------|
| Authentication | Who are you? | ✅ Done — login required, unauthenticated → 302 to `/index.php` |
| Authorisation | Are you allowed this specific thing? | ❌ Missing — `user_id` trusted blindly |

The flaw was present even on her *own* page (`user_id=54`): the site never confirmed 54 was hers; it just happened to be. Only asking for someone else's number made the missing check visible. As McSkidy puts it: "They checked my ticket, they never checked my face."

### 7. Why hiding the number is not a fix (Task 3 theory)

- **Base64 disguise** — `user_id=NTQ=` is just `54` in Base64 (verify: `echo -n 54 | base64` → `NTQ=`). Decode with `base64 -d` or CyberChef, add one, re-encode (`55` → `NTU=`), carry on. Cost to attacker: ~10 seconds. A disguise is not a lock.
- **Long random UUIDs** — genuinely helps (no "next number" to guess) and is worth doing, but is still not a fix: anyone who obtains a valid ID (shared link, forwarded email) gets the account just as happily. Guessing got harder; asking did not.
- **The real fix** — the server must check, on *every* request, that the requested account belongs to the authenticated session, and refuse otherwise. The check must live server-side; anything the browser enforces can be ignored by editing the address bar.

## Key commands recap

```bash
# Login as McSkidy (save session cookie)
curl -s -c cookies.txt -b cookies.txt -d "username=mcskidy&password=h0meAl0ne2026" http://<MACHINE_IP>/index.php

# Own account (user_id=54), then IDOR to head of security (user_id=1)
curl -s -b cookies.txt "http://<MACHINE_IP>/account.php?user_id=54"
curl -s -b cookies.txt "http://<MACHINE_IP>/account.php?user_id=1"

# Base64 "disguise" from Task 3 — proves NTQ= is just 54
echo -n 54 | base64   # NTQ=
```

## Lessons / pitfalls

- **302-to-login proves authentication, not security.** Always test authorisation by changing the object ID while logged in as a low-privilege user.
- **Sequential IDs + no ownership check = full database dump by enumeration.** Script `1..N` before assuming a site is safe.
- **Obscurity (Base64, UUIDs) slows guessing; only a server-side ownership check closes an IDOR.**
- Benign-looking requests are the danger: an IDOR request looks identical to a legitimate one in logs — monitor for enumeration patterns (one session touching many `user_id`s), not just errors.

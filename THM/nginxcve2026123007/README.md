# TryHackMe — nginx: CVE-2026-123007 (`nginxcve2026123007`) Write-Up

## Overview
- **Room**: nginx: CVE-2026-123007 ([`nginxcve2026123007`](https://tryhackme.com/r/room/nginxcve2026123007))
- **Difficulty**: Hard
- **Tier**: MAX (Walkthrough)
- **Category**: Vulnerability Analysis / HTTP/2 Internals / Detection & Remediation
- **CVE**: `CVE-2026-123007` (CWE-191 Integer Underflow &rarr; CWE-787 Out-of-Bounds Write; CVSS 4.0: 9.2 Critical, `AC:H`)
- **Affected Versions**: nginx HTTP/2 (`1.9.5` through `1.31.8` mainline / `1.30.6` stable)
- **Fixed Versions**: nginx `1.31.9` (mainline) and `1.30.7` (stable)
- **Scenario**: Northvale Academy hosts course PDFs and slides over HTTPS on a containerized static asset server (`assets.northvale.thm`) running nginx `1.31.8` inside a Debian 13 container (`glibc 2.41`). We analyze the HTTP/2 flow-control accounting flaw, verify the target environment and privilege boundaries, confirm worker-level impact via the lab validation harness, and deploy both behavioral detection criteria and an interim protocol mitigation (`http2 off;`).

---

## Summary of Answers

| Task | Question | Answer |
|---|---|---|
| **Task 2 (Q1)** | Per RFC 9113, what is the maximum value of an HTTP/2 flow-control window (`2^NN-1`)? | `2^31-1` |
| **Task 2 (Q2)** | Which protocol version does the response status line of `curl -skI --http2 https://assets.northvale.thm/` show? | `HTTP/2` |
| **Task 3 (Q1)** | Once the connection send window is driven past the top of the signed `off_t` range, what sign does the output limit take? | `negative` |
| **Task 4 (Q1)** | Name the HTTP/2 control frame flooded billions of times to replenish send credit (`UPPER_CASE`). | `WINDOW_UPDATE` |
| **Task 5 (Q1)** | Which unprivileged user runs the nginx worker process (`ps -eo user,comm \| grep nginx`)? | `nobody` |
| **Task 6 (Q1)** | What flag is recovered from `https://assets.northvale.thm/flag.txt` after the lab validation run? | `THM{nginx2r00t_h2_wind0w_wrap}` |
| **Task 6 (Q2)** | What `--profile` path is pinned for the Debian container calibration? | `profiles/debian-profile.json` |
| **Task 6 (Q3)** | What is the major.minor `glibc` version inside the victim container (`sudo lab-glibc-version`)? | `2.41` |
| **Task 6 (Q4)** | Which nginx mainline release first closes CVE-2026-123007? | `1.31.9` |
| **Task 7 (Q1)** | After disabling HTTP/2 (`lab-http2-off`) and reloading nginx, which protocol version does the status line fall back to? | `HTTP/1.1` |

---

## Technical Analysis & Walkthrough

### Task 1 & 2: Target Fingerprinting & HTTP/2 Flow-Control Accounting
1. **SSH into the lab host** (`analyst@<MACHINE_IP>`) and fingerprint `assets.northvale.thm`:
   ```bash
   curl -skI --http2 https://assets.northvale.thm/
   ```
   **Observed Response**:
   ```http
   HTTP/2 200
   server: nginx/1.31.8
   content-type: text/html
   content-length: 896
   last-modified: Wed, 25 Nov 2026 18:06:27 GMT
   etag: "6b0723a3-380"
   accept-ranges: bytes
   ```
2. **ALPN Negotiation Verification** (`curl -skv --http2 https://assets.northvale.thm/ -o /dev/null`):
   ```text
   * ALPN: curl offers h2,http/1.1
   * SSL connection using TLSv1.3 / TLS_AES_256_GCM_SHA384 / X25519 / RSASSA-PSS
   * ALPN: server accepted h2
   * using HTTP/2
   ```
   ALPN negotiates `h2` inside the TLS 1.3 handshake before any HTTP headers are transmitted, confirming that the HTTP/2 send path is active.

3. **RFC 9113 Credit-Based Flow Control**:
   - HTTP/2 multiplexes concurrent streams over a single TLS connection and maintains two credit-based flow-control windows: a **per-stream window** and a **per-connection send window**.
   - Per RFC 9113 section 6.9, `WINDOW_UPDATE` increments are carried in a 31-bit field, capping the flow-control window at **`2^31-1`** (`2,147,483,647`).
   - **Root Cause**: When nginx terminates a stream that still holds queued response data, its cleanup routine refunds the reserved send allowance back to the connection send window without enforcing the `2^31-1` ceiling check.

---

### Task 3: Integer Underflow (CWE-191) to Out-of-Bounds Copy (CWE-787)
Once a stream-reset refund nudges the connection send window above `MAX` (`2^31-1`):
1. **Unsigned Bounds-Check Underflow (`CWE-191`)**:
   - On subsequent `WINDOW_UPDATE` frames, nginx computes available headroom via unsigned subtraction (`MAX - send_window`).
   - When `send_window > MAX`, the unsigned subtraction underflows and wraps to a massive positive integer, causing the guard check to pass.
2. **Signed `off_t` Wraparound**:
   - On 64-bit systems, nginx casts the window counter into a signed 64-bit `off_t` to cap the response buffer output limit.
   - Pushing the counter past `INT64_MAX` (`2^63-1`) wraps the signed value to a **`negative`** number.
3. **Out-of-Bounds `memcpy` (`CWE-787`)**:
   - Calculating `end = start + negative_limit` places the buffer end pointer before the start address (`end < start`).
   - On the TLS send path, passing the wrapped distance as an unsigned `size_t` byte count to `memcpy` triggers constrained out-of-bounds memory reads and writes.

---

### Task 4: Memory Disclosure, ASLR Concepts, and Network Volume
- **ASLR & Memory Disclosure**: Driving the wrapped length calculation on the read path prepends live worker heap bytes ahead of normal HTTP response data. Resolving runtime pointers from the response reveals the worker heap, nginx binary, and `libc` base addresses, demonstrating why ASLR alone cannot stop an information disclosure coupled with a corruption primitive.
- **Traffic Volume & Bridge MTU**:
  - Advancing a 64-bit counter with 31-bit `WINDOW_UPDATE` increments requires billions of control frames (`8,589,934,593` frames in the lab run), moving **~119 GiB plaintext (~128 GB wire I/O)**—roughly 104 GiB of `WINDOW_UPDATE` frames alongside 15 GiB of request-header carrier traffic.
  - Because nginx enforces a 1-hour connection idle/lifetime boundary, moving ~128 GB requires >300 Mbit/s throughput over the host-local container bridge rather than a VPN tunnel.
  - Checking `sudo lab-network-inspect` and `ip link show` confirms:
    - Lab Docker bridge `labnet` (`br-065fc071b2ff`): **MTU `65535`**
    - Host cloud interface `ens5`: **MTU `9001`** (jumbo frame)

---

### Task 5: Privilege Separation & Container Blast Radius
Inspecting the nested container processes from the host namespace:
```bash
ps -eo user,pid,ppid,comm | grep nginx
```
**Observed Output**:
```text
root        1384    1361 nginx
nobody      1439    1384 nginx
```
- **Master (`root`, PID 1384)**: Binds privileged ports and handles reload signals.
- **Worker (`nobody`, PID 1439)**: Drops privileges to **`nobody`** and processes all client HTTP/2 traffic.
- Redirecting a request-pool cleanup callback executes only with the worker's **`nobody`** privileges inside the container—not host `root`. Escaping the container or gaining host `root` requires a separate kernel or container vulnerability.
- In this lab, `/flag` has permissions `0400` owned by `nobody`, verifying the exact privilege boundary reached.

---

### Task 6: Lab Validation & Container Runtime Verification
1. **Profile Calibration & Container vs. Host `glibc`**:
   - Running auto-detection stops with `in-band fingerprint leaves incompatible schedules` because multiple Debian 13 profiles match.
   - Listing `/opt/tools/nginx_rce/profiles/` provides the container-calibrated profile: **`profiles/debian-profile.json`**.
   - Inspecting versions from inside the container via the lab's read-only helpers confirms why containers must be profiled separately from their host:
     ```bash
     sudo lab-nginx-version
     # nginx version: nginx/1.31.8

     sudo lab-glibc-version
     # ldd (Debian GLIBC 2.41-12+deb13u5) 2.41

     ldd --version | head -n 1   # Host Ubuntu runtime
     # ldd (Ubuntu GLIBC 2.39-0ubuntu8.8) 2.39
     ```
2. **Observed Lab Verification Telemetry**:
   - Runtime: `440.52s` (~7.3 minutes)
   - Carrier + `WINDOW_UPDATE` replay: `15.00 GiB` carrier (`93.95s`) + `8,589,934,593` frames across 96 tranches (`119.02 GiB` plaintext total)
   - Memory disclosure: `14,393` bytes captured &rarr; ASLR resolved (`local-nginx-1.31.8-debian13-amd64`)
   - Verified flag served from web root:
     ```bash
     curl -sk https://assets.northvale.thm/flag.txt
     # THM{nginx2r00t_h2_wind0w_wrap}
     ```
3. **Upstream Patch**: Fixed the same day in nginx **`1.31.9`** (mainline) and **`1.30.7`** (stable).

---

### Task 7: Behavioral Detection & Remediation

#### 1. Behavioral Detection Matrix
Because the issue occurs at the HTTP/2 binary framing layer while request URIs remain normal static paths, signature-based WAF rules and access logs miss it. Detection relies on behavioral signals:

| Signal | Normal Baseline (Static Asset Server) | Anomalous Activity (CVE-2026-123007) | Where Observed |
|---|---|---|---|
| **Connection Volume** | Kilobyte PDFs over short connections | Single connection streaming ~119 GiB (~128 GB wire) | Network flow / `NET I/O` |
| **HTTP/2 Control Frames** | Occasional `WINDOW_UPDATE` frames | Relentless flood of billions of `WINDOW_UPDATE` frames | Packet / HTTP/2 L7 inspection |
| **Worker Process Lineage** | `nginx` worker only serves static files | Worker crashes repeatedly or spawns child binaries (`sh`, `cp`) | Host EDR / auditd process tree |

#### 2. Interim Protocol Mitigation (`http2 off;`)
Disabling HTTP/2 removes the vulnerable flow-control send path while preserving service over HTTP/1.1:
```bash
sudo lab-http2-off
sudo lab-nginx-test && sudo lab-nginx-reload
sleep 2
curl -skI --http2 https://assets.northvale.thm/
```
**Verified Output**:
```text
nginx: the configuration file /opt/nginx/conf/nginx.conf syntax is ok
nginx: configuration file /opt/nginx/conf/nginx.conf test is successful
HTTP/1.1 200 OK
Server: nginx/1.31.8
Date: Mon, 30 Nov 2026 08:54:04 GMT
Content-Type: text/html
Content-Length: 896
Connection: keep-alive
```
Even with `--http2`, the server refuses `h2` over ALPN and falls back cleanly to **`HTTP/1.1`**.

#### 3. Permanent Container Fix
- Editing `/opt/nginx/conf/nginx.conf` inside a live container is temporary; recreating the container from the unpatched image reverts `http2 off;` and re-exposes the flaw.
- **Permanent Remediation**: Rebuild the container image on nginx **`1.31.9`** (mainline) or **`1.30.7`** (stable) and redeploy.

---

## Key Takeaways
1. **Cross-Type Arithmetic Hygiene**: Mixing unsigned headroom subtraction with signed `off_t` limits and unsigned `size_t` copy counts creates chained `CWE-191` &rarr; `CWE-787` bugs.
2. **Container vs. Host Separation**: Containers share the host kernel, not user-space libraries—always verify the container's own `nginx` (`1.31.8`) and `glibc` (`2.41`) builds.
3. **Defense-in-Depth**: Unprivileged worker isolation (`nobody`) restricts initial blast radius, behavioral monitoring catches framing-layer zero-days without signatures, and container fixes must always be baked into rebuilt images.

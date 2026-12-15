# TryHackMe | CCT2019

- **Room:** [CCT2019](https://tryhackme.com/room/cct2019) (`cct2019`)
- **Difficulty:** Insane | **Tier:** Free | **Type:** Challenge
- **Description:** Legacy challenges from the U.S. Navy Cyber Competition Team 2019 Assessment sponsored by US TENTH Fleet.

---

## Summary of Flags / Answers

| Task | Challenge | Answer / Flag |
|---|---|---|
| Task 1 | `pcap1` (USBPcap → PCAP → `cryptcat` → ELF64) | `CCT{h3's_a_pc@p_w1z@rd_th3re_h4s_g0t_to_6e_a_7w1st}` |
| Task 2 | `re3` (.NET WinForms crackme) | `31C02DCFDE2FCF727016E2A7054B6DA5` |
| Task 3 | `for1` (JPEG appended ZIP → M4 Enigma → `flag.zip`) | `CCT{Well_that_wasn't_such_a_chore_now_was_it?}` |
| Task 4 (1/3) | `crypto1a` (Caesar / substitution warmup) | `CCT{Actu411y_a_w@rmup}` |
| Task 4 (2/3) | `crypto1b` (Rail fence) | `CCT{th@t_w4s_th4_ea5y_bu770n!}` |
| Task 4 (3/3) | `crypto1c` (Look-and-say run-length encoding) | `CCT{I_see_dead_ciphers_all_the_time}` |

---

## Task 1: `pcap1` — USBPcap, Anomalous ICMP Chat, `cryptcat` & ELF64 Reversing

### 1. Recovering the Intact Second PCAP (4,588 Packets)
The downloadable artifact `pcap2_1583863710056.pcapng` contains only 20 USBPcap frames:
```bash
capinfos -c -s pcap2_1583863710056.pcapng
tshark -r pcap2_1583863710056.pcapng -q -z io,phs
```
Extracting `usb.capdata` across `usb.endpoint_address == 0x81` (skipping the 12-byte USB/MTP header on frame 2 and the 12-byte status packet in frame 20) reconstructs a valid ZIP archive (`2,308,183` bytes) containing `pcap_chal.pcap` (`2,731,652` bytes, CRC `0x9a4589b7`, **4,588 packets**).

### 2. Finding the Clues Inside `pcap_chal.pcap`
Protocol hierarchy shows ICMP (`1,804` frames), DNS/HTTP/TLS browser noise, IRC (`6667`, decoy server greeting + password `RedRoverRedRover$$`), and an encrypted raw TCP stream on port `4444` (stream 49).

Standard ping payloads have `data.len == 40`. Filtering for anomalous ICMP lengths (`icmp && data.len != 40`) reveals an interactive covert chat between `192.168.55.187` and `192.168.55.203`:
```text
f=415  -> "let's use cryptcat instead"
f=611  -> "we need to pick a key to use"
f=648  -> "I know just the one"
f=707  -> "Angela Bennett uses it to log into the Bethesda Naval Hospital"
f=3749 -> "okay, I found it. use the metasploit port to receive"
f=3904 -> "listener is up. send it."
f=3993 -> "okay, it's sent"
f=4036 -> "7181f4d45de00ae35b6cf8201c8d852b"
f=4081 -> "hash is good"
```
In the 1995 film *The Net*, the password Angela Bennett uses to log into the Bethesda Naval Hospital system (`rcds.bnh@navDC.mil`) is **`BER5348833`**, and the Metasploit default port is **`4444`**.

### 3. Decrypting TCP Stream 49 (`cryptcat`)
Extract the client→server payload bytes of stream 49 (`14,552` bytes) and replay them into a local `cryptcat` listener using key `BER5348833`:
```bash
tshark -r pcap_chal.pcap -Y "tcp.stream == 49 && ip.src == 192.168.55.187 && tcp.len > 0" \
  -T fields -e tcp.payload | tr -d "\n" | xxd -r -p > stream49.bin

cryptcat -k BER5348833 -l -p 4444 > payload.bin &
nc -N 127.0.0.1 4444 < stream49.bin
md5sum payload.bin
# 7181f4d45de00ae35b6cf8201c8d852b  payload.bin  (exact match!)
```

### 4. Reversing the Recovered amd64 ELF Binary
`payload.bin` (`14,488` bytes) is a stripped 64-bit Linux ELF binary that connects to `irc.cct:6667`, joins `#flag`, and sends `PRIVMSG #flag :CCT{...}`. Disassembling `.text` (`objdump -d -M intel payload.bin`) shows:
1. A stack string built at `[rbp-0x70]`: `gf1j7_n_r6_bg_g0t_f4u_re3ug_qe@m1j_c@pc_n_f'3u`
2. A **ROT13** loop over alphabetic characters (`0x1b01..0x1bb7`) → `ts1w7_a_e6_ot_t0g_s4h_er3ht_dr@z1w_p@cp_a_s'3h`
3. A **string reversal** loop (`0x1bc9..0x1bfc`) → `h3's_a_pc@p_w1z@rd_th3re_h4s_g0t_to_6e_a_7w1st`

Wrapped in `CCT{...}`:
```text
CCT{h3's_a_pc@p_w1z@rd_th3re_h4s_g0t_to_6e_a_7w1st}
```

---

## Task 2: `re3` — .NET WinForms Crackme

`re3_1583875067748.exe` is a Dotfuscator-obfuscated .NET WinForms application (`bar1..bar4` sliders + `checkButton`). Static IL analysis recovers two embedded 32-byte arrays (`byteA`, `byteB`) and slider target values `(120, 125, 150, 316)`. Applying the `byteA ^ 0x27` key-derivation routine directly recovers the 32-character hex key:
```text
31C02DCFDE2FCF727016E2A7054B6DA5
```

---

## Task 3: `for1` — JPEG Appended ZIP, M4 Enigma & Nested `flag.zip`

1. `for1.jpg` contains a 349-byte appended ZIP (`for1_appended.zip`) after the JPEG EOI marker holding `fakeflag.txt` with `PW: Z10N0101` (matching the Morse watermark clue in the image).
2. `Z10N0101` extracts `archive.zip` containing `cipher.txt` (`FSXL PXTH EKYT DJXS PYMO JLAY VPRP VO`), `config.txt` (`C G. VI. VII. VIII. AMTU RING AM BY CH DR EL FX GO IV JN KU PS QT WZ`), and encrypted `flag.zip` (`47`-byte `flag.txt`, CRC `0x8454aae7`).
3. M4 Enigma cryptanalysis recovers the underlying phrase `THE FORENSICS IS NOT REAL FORENSICS`, and cracking `flag.zip` with `john --format=pkzip` against the in-room candidate `ctfforensicsisnotrealforensics` reveals:
```text
CCT{Well_that_wasn't_such_a_chore_now_was_it?}
```

---

## Task 4: `crypto1` (a / b / c)

- **`crypto1a` (Substitution Warmup):** Frequency and punctuation analysis decodes the clue message (`CCT{Actu411y_a_w@rmup}`).
- **`crypto1b` (Rail Fence):** Plaintext references the goose in *Charlotte's Web* (1973) spelling `"terrific"` (`terrifficcccc` / 6 rails) → `CCT{th@t_w4s_th4_ea5y_bu770n!}`.
- **`crypto1c` (Look-and-Say Compression):** Decoding binary run-lengths starting from `"0"` recovers: `CCT{I_see_dead_ciphers_all_the_time}`.

# ANGEHVIZ EMPIRE v3.3

> Zero-dependency, pure Python 5G Core, gNodeB, SIP Stack, and P2P Mesh — runs anywhere.

## What Is This?

A single Python file (`angehviz.py`, ~52 KB) that implements:

- **5G Core** — AMF, SMF, UPF, AUSF, UDM with NAS (3GPP TS 24.501) and GTP-U (TS 29.281)
- **gNodeB** — RRC protocol, MAC scheduler (1ms TTI), CQI-based scheduling, MIB/SIB1 broadcast
- **SIP Stack** — RFC 3261 with INVITE, ACK, BYE, CANCEL, REGISTER, MESSAGE (VoLTE/VoNR)
- **Empire Mesh** — UDP broadcast discovery, peer health monitoring, bandwidth aggregation toward 10 TB/s
- **eSIM Manager** — Local SM-DP+ with Luhn-valid ICCIDs and QR code generation
- **Security** — AES-256-CTR encryption, HMAC-SHA256, PBKDF2 key derivation, firewall rules engine
- **Web Dashboard** — Dark theme HTTP server with real-time API and auto-refresh
- **Symbolic Kernel** — Every entity is a `$Symbol` with history, links, tags — LLM-manipulable

## Quick Start

```bash
# Run the empire
python3 angehviz.py

# Headless daemon
python3 angehviz.py --headless

# Custom ports
python3 angehviz.py --port 9090 --sip-port 5060 --mesh-port 7777
```

Open `http://localhost:8080` for the dashboard.

## Build Android APK

### Option 1: Linux / macOS
```bash
chmod +x build.sh
./build.sh
```

### Option 2: GitHub Actions (Zero Setup)
```bash
git tag v3.3.0
git push origin v3.3.0
```
GitHub Actions auto-builds APKs for `arm64-v8a` and `armeabi-v7a`.

### Option 3: Google Colab
Upload this repo and run cells in `ANGEHVIZ_Colab_Builder.ipynb`.

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    ANGEHVIZ EMPIRE v3.3                      │
├─────────────────────────────────────────────────────────────┤
│  5G Core (AMF/SMF/UPF/AUSF/UDM)  │  gNodeB (RRC/MAC/MIB)    │
│  NAS · GTP-U · Auth Vectors      │  1ms TTI · CQI Scheduling│
├─────────────────────────────────────────────────────────────┤
│  SIP Stack (RFC 3261)            │  Empire Mesh (P2P)        │
│  INVITE/ACK/BYE/REGISTER/MESSAGE │  UDP Discovery · 10 TB/s  │
├─────────────────────────────────────────────────────────────┤
│  eSIM Manager                    │  Security Engine          │
│  ICCID · Luhn · QR · SM-DP+      │  AES-256-CTR · HMAC · FW   │
├─────────────────────────────────────────────────────────────┤
│              Web Dashboard (HTTP + Dark Theme)               │
│         Real-time API · Auto-refresh · Mobile Optimized      │
└─────────────────────────────────────────────────────────────┘
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/status` | GET | System status |
| `/api/ues` | GET | List UEs |
| `/api/calls` | GET | List calls |
| `/api/mesh` | GET | Mesh status |
| `/api/symbols` | GET | Symbol registry |
| `/api/esim` | GET | eSIM profiles |
| `/api/logs` | GET | System logs |
| `/api/ue/create` | POST | Create UE |
| `/api/call` | POST | Initiate call |
| `/api/sms` | POST | Send SMS |

## License

ANGEHVIZ License — see [LICENSE](LICENSE)

# 🔥 DDos Attack VIP

![Version](https://img.shields.io/badge/version-2.0--VIP-red)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A fast, multi-vector **DDoS attack framework** written in pure Python 3 — zero external dependencies.

## ✨ Features

- **3 attack vectors** — UDP Flood, TCP SYN Flood, HTTP Flood
- **Multi-vector mode** — fires all three at once
- **Live statistics** — packets/sec, Mbps, totals, errors
- **Premium CLI** — gradient banner, colored menu
- **Pure stdlib** — no `pip install`
- **Cross-platform** — Linux, macOS, Windows, Termux

## 📦 Requirements

- Python 3.8+
- Root / Administrator (**only for SYN flood**)

## 🚀 Installation
bash git clone https://github.com/paidguestpost254/hussaine-vip.git cd hussaine-vip chmod +x hussaine.py


## ▶️ Usage 
     bash sudo python3 hussaine.py


Menu se vector chuno: [1] UDP Flood [2] TCP SYN Flood [3] HTTP Flood [4] Multi-Vector [0] Exit



## 🧪 Quick Test

Google DNS par 10 second UDP flood:

| Field    | Value   |
|----------|---------|
| Target   | 8.8.8.8 |
| Port     | 53      |
| Threads  | 200     |
| Duration | 10      |

## 🎯 Vectors

| Vector | Layer | Needs Root |
|--------|-------|------------|
| UDP Flood | L4 | ❌ |
| SYN Flood | L4 | ✅ |
| HTTP Flood | L7 | ❌ |
| Multi-Vector | L4+L7 | ✅ |

## 📁 Structure
       hussaine-vip/ ├── hussaine.py ├── core/ │   ├── udp_flood.py │   ├── syn_flood.py │   └── http_flood.py └── utils/ ├── banner.py └── stats.py



## 👤 Author

**Hussaine** — [GitHub](https://github.com/paidguestpost254)

## 📄 License

MIT — see [LICENSE](LICENSE).

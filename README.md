<div align="center">

# 🪐 Jupiter Tour Corp

### *Your luxury gateway to the Jovian system*

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Mission Status](https://img.shields.io/badge/Mission%20Status-GO%20FOR%20LAUNCH-brightgreen?style=for-the-badge&logo=rocket&logoColor=white)](https://github.com/zakarel/ms-ai-tour26-gh-announcments)
[![Departure](https://img.shields.io/badge/Departure-Sep%201%202026-orange?style=for-the-badge&logo=calendar&logoColor=white)](https://github.com/zakarel/ms-ai-tour26-gh-announcments)
[![GitHub Copilot](https://img.shields.io/badge/Built%20with-GitHub%20Copilot-black?style=for-the-badge&logo=github&logoColor=white)](https://github.com/features/copilot)

<br/>

> *"In the year 2026, humanity's first luxury interplanetary cruise line
> invites you aboard the **JTC Odyssey** — a 195-day journey from Earth
> to the breathtaking moons of Jupiter."*

<br/>

```
     ██╗██╗   ██╗██████╗ ██╗████████╗███████╗██████╗
     ██║██║   ██║██╔══██╗██║╚══██╔══╝██╔════╝██╔══██╗
     ██║██║   ██║██████╔╝██║   ██║   █████╗  ██████╔╝
██   ██║██║   ██║██╔═══╝ ██║   ██║   ██╔══╝  ██╔══██╗
╚█████╔╝╚██████╔╝██║     ██║   ██║   ███████╗██║  ██║
 ╚════╝  ╚═════╝ ╚═╝     ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
              ✦  T O U R   C O R P  ✦
```

</div>

---

## 🌌 Overview

**Jupiter Tour Corp** is a Python demo application built for the
[Microsoft AI Tour 2026](https://aitour.microsoft.com/) presentation on
**GitHub Copilot & AI-assisted development**.

The app simulates a **spacecraft room-scheduling system** for the
*JTC Odyssey* — humanity's first luxury interplanetary cruiser on a
195-night voyage from Earth to Jupiter. It is intentionally simple and
static, serving as a clean, readable canvas for live coding demos.

| Detail | Value |
|---|---|
| 🚀 Vessel | JTC Odyssey — Interplanetary Luxury Cruiser |
| 📅 Departure | 1 September 2026 |
| 🪐 Arrival | 15 March 2027 |
| 🛣️ Distance | 628,730,000 km |
| ⚡ Cruise Speed | 18.5 km/s |
| 👥 Capacity | 240 passengers |

---

## ✨ Features

| Feature | Description |
|---|---|
| 🛏️ **Room Catalogue** | 14 distinct rooms across 6 categories |
| 🔍 **Room Filtering** | Filter by type, availability, and max price |
| 📋 **Booking Engine** | Create, confirm, and cancel bookings |
| 📊 **Occupancy Dashboard** | Real-time occupancy stats & progress bar |
| 🗓️ **Mission Timeline** | Key mission milestones from launch to arrival |
| 🎨 **Coloured CLI** | ANSI-coloured interactive terminal interface |

---

## 🛸 Room Categories

```
Deck 11  ★★★★★  VIP Suites            (private dome · jacuzzi · AI butler)
Deck 10  ★★★★   Observation Suites    (360° panoramic dome · zero-g lounge)
Deck  7  ★★★    Conference Rooms      (holographic projector · AI assistant)
Deck  5  ★★★    Science Labs          (telescope array · holographic display)
Deck  4  ★★     Recreation & Wellness (zero-g fitness · cosmic spa)
Deck  3  ★      Crew Quarters         (cosy, functional, and affordable)
```

### Sample Rooms

| Room ID | Name | Type | Price / Night |
|---|---|---|---|
| `VIP-501` | Jupiter Grand Presidential Suite | VIP Suite | $12,500 |
| `OBS-101` | Ganymede Vista Suite | Observation Suite | $4,200 |
| `CNF-401` | Mission Briefing Room | Conference Room | $2,000 |
| `LAB-201` | Jovian Research Lab Alpha | Science Lab | $1,500 |
| `CRW-301` | Io Crew Cabin | Crew Quarters | $450 |
| `REC-601` | Zero-G Fitness Center | Recreation | Free |

---

## 🚀 Getting Started

### Prerequisites

- Python **3.10** or newer
- A terminal with ANSI colour support (any modern terminal)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/zakarel/ms-ai-tour26-gh-announcments.git
cd ms-ai-tour26-gh-announcments

# 2. (Optional) Install lightweight extras for enhanced display
pip install -r requirements.txt

# 3. Launch the app
python app.py
```

### Quick Start

```
python app.py
```

You will be greeted by the Jupiter Tour Corp banner and an interactive
menu:

```
──────────────────────────────────────────────────────
  MAIN MENU
──────────────────────────────────────────────────────
  [1]  Spacecraft Information
  [2]  Mission Timeline
  [3]  All Rooms
  [4]  Available Rooms
  [5]  Current Bookings
  [6]  Occupancy Dashboard
  [7]  Demo: Create New Booking
  [0]  Exit
```

---

## 🗂️ Project Structure

```
jupiter-tour-corp/
├── app.py                    # Interactive CLI entry point
├── scheduler.py              # Core booking & scheduling logic
├── models.py                 # Room, Passenger, Booking dataclasses
├── data/
│   └── spacecraft_data.py    # Static spacecraft, room & mission data
├── requirements.txt          # Optional lightweight dependencies
└── README.md                 # You are here 📍
```

---

## 🗓️ Mission Timeline

| Mission Day | Event |
|---|---|
| Day 0 | 🚀 Departure from Earth Orbital Station Alpha |
| Day 14 | 🌕 Moon flyby — Luna gravitational slingshot |
| Day 30 | 🔴 Mars closest approach — optional surface excursion |
| Day 90 | ☄️ Asteroid Belt transit begins |
| Day 120 | ☄️ Asteroid Belt transit ends |
| Day 150 | 🪐 Jupiter system entry — Io volcanic observation window |
| Day 165 | 🌊 Europa close flyby — ocean plume observation |
| Day 180 | 🛬 Ganymede Station rendezvous & resupply |
| Day 195 | 🎉 Jupiter orbital insertion — arrival celebration! |

---

## 🤖 About This Demo

This repository is used in the **Microsoft AI Tour 2026** to showcase how
**GitHub Copilot** accelerates development workflows:

- **Code generation** — Scaffolding models, classes, and CLI apps
- **Inline suggestions** — Completing repetitive data structures
- **Chat & refactoring** — Asking Copilot to extend or improve code
- **Documentation** — Generating docstrings and README content
- **Issue & PR workflows** — Copilot in GitHub Issues and Pull Requests

> **Tip for the demo:** Try asking Copilot to add a new room type,
> implement a search-by-amenity feature, or generate unit tests!

---

## 📄 License

This project is released under the [MIT License](LICENSE) and is intended
solely for demonstration purposes.

---

<div align="center">

*Made with ❤️ and a lot of ☕ for the Microsoft AI Tour 2026*

**🪐 Safe travels, and enjoy the Jovian view! 🪐**

</div>

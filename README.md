<div align="center">

<br/>

```
 ██████╗ ██╗      █████╗     ███████╗██╗     ███████╗ ██████╗████████╗██████╗ ██╗ ██████╗
██╔═══██╗██║     ██╔══██╗    ██╔════╝██║     ██╔════╝██╔════╝╚══██╔══╝██╔══██╗██║██╔════╝
██║   ██║██║     ███████║    █████╗  ██║     █████╗  ██║        ██║   ██████╔╝██║██║
██║   ██║██║     ██╔══██║    ██╔══╝  ██║     ██╔══╝  ██║        ██║   ██╔══██╗██║██║
╚██████╔╝███████╗██║  ██║    ███████╗███████╗███████╗╚██████╗   ██║   ██║  ██║██║╚██████╗
 ╚═════╝ ╚══════╝╚═╝  ╚═╝    ╚══════╝╚══════╝╚══════╝ ╚═════╝   ╚═╝   ╚═╝  ╚═╝╚═╝ ╚═════╝
```

###  OLA ELECTRIC MOBILITY Platform — Powered by AI · IoT · Blockchain

<br/>

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![Web3](https://img.shields.io/badge/Web3.py-Ethereum-F16822?style=for-the-badge&logo=ethereum&logoColor=white)](https://web3py.readthedocs.io)
[![MQTT](https://img.shields.io/badge/MQTT-IoT-660066?style=for-the-badge&logo=mqtt&logoColor=white)](https://mqtt.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

<br/>

> **A production-grade full-stack platform for Ola Electric vehicle owners** — combining real-time IoT telemetry, on-chain warranty records, AI-driven vehicle recommendations, and a smart charging network into a single unified experience.

<br/>

[🚀 Live Demo](#) · [📖 Docs](#documentation) · [🐛 Report Bug](../../issues) · [💡 Request Feature](../../issues)

<br/>

---

</div>

## 📸 Platform Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    OLA ELECTRIC PLATFORM                        │
│                                                                 │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐     │
│   │   AI ENGINE  │    │  IoT / MQTT  │    │  BLOCKCHAIN  │     │
│   │              │    │              │    │              │     │
│   │ • Recommend  │    │ • Telemetry  │    │ • Warranty   │     │
│   │ • ML Scoring │    │ • Live Speed │    │ • Ethereum   │     │
│   │ • Chatbot    │    │ • Battery %  │    │ • Tamper-    │     │
│   │ • Battery    │    │ • Location   │    │   proof Hash │     │
│   │   Lifecycle  │    │ • WebSocket  │    │              │     │
│   └──────────────┘    └──────────────┘    └──────────────┘     │
│                                                                 │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐     │
│   │  SMART       │    │  AR PREVIEW  │    │  COST SIM    │     │
│   │  CHARGING    │    │              │    │              │     │
│   │              │    │ • Three.js   │    │ • ROI Calc   │     │
│   │ • Find Near  │    │ • 3D Models  │    │ • EV vs ICE  │     │
│   │ • Book Slot  │    │ • Color Pick │    │ • Savings    │     │
│   │ • Live Avail │    │ • 360° View  │    │ • CO₂ Saved  │     │
│   └──────────────┘    └──────────────┘    └──────────────┘     │
└─────────────────────────────────────────────────────────────────┘
```

<br/>

## ✨ Features

### 🤖 AI & Machine Learning
- **Smart Vehicle Recommender** — Multi-factor ML scoring engine weighing budget (40%), range requirements (35%), and daily travel patterns (25%) to suggest the perfect Ola model
- **Battery Lifecycle Predictor** — 10-year capacity degradation forecasting accounting for fast-charge frequency, usage intensity, and environmental factors
- **Multilingual AI Chatbot** — GPT-4 powered assistant fluent in English, Hindi, and Tamil — handles everything from vehicle queries to service bookings
- **Savings Calculator** — Compares real-world petrol costs vs EV running costs with CO₂ emission offset reporting

### 📡 Real-Time IoT Telemetry
- **MQTT Integration** — Live data pipeline from vehicle sensors via Eclipse MQTT broker
- **WebSocket Dashboard** — Sub-second battery %, speed, motor temperature, and GPS location updates via Flask-SocketIO
- **Historical Analytics** — Ride-by-ride telemetry archiving with Chart.js powered visualizations
- **Geofencing Alerts** — Location-based notifications powered by live coordinate streaming

### ⛓️ Blockchain Warranty System
- **Tamper-Proof Records** — Maintenance logs hashed and stored on Ethereum / Polygon
- **Smart Contracts** — Automated warranty validation without human intermediaries
- **Multi-Network Support** — Ganache (dev) → Polygon Mumbai (test) → Ethereum/Polygon (prod)
- **Audit Trail** — Complete, immutable service history retrievable by hash

### ⚡ Smart Charging Network
- **Live Slot Availability** — Real-time station capacity updates
- **Slot Booking System** — Reserve charging slots in advance with collision-safe inventory management
- **Station Finder** — Map-based discovery of operational charging points
- **Booking Management** — Full lifecycle: pending → active → completed

### 🎨 AR Vehicle Preview
- **Three.js 3D Rendering** — Real-time interactive vehicle models in-browser
- **Color Customization** — Live paint preview across the entire Ola lineup
- **360° Inspection** — Orbit controls for full vehicle walkthrough

### 🏆 Community & Gamification
- **Eco Score** — Points system rewarding sustainable riding habits
- **Badges & Ranks** — Achievements for milestones (distance, efficiency, green riding)
- **Leaderboards** — City-level and national EV community rankings

<br/>

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Backend** | Python 3.13 + Flask 3.0 | Core web framework |
| **ORM** | Flask-SQLAlchemy 3.1 | Database abstraction |
| **Real-Time** | Flask-SocketIO 5.3 + Eventlet | WebSocket engine |
| **Auth** | Flask-Login + JWT | Session & token management |
| **ML / AI** | NumPy · Pandas · scikit-learn | Recommendation & prediction |
| **IoT** | Paho-MQTT 1.6 | Vehicle sensor communication |
| **Blockchain** | Web3.py 6.11 | Ethereum/Polygon smart contracts |
| **Frontend** | HTML5 · CSS3 · ES6+ JS | Responsive UI |
| **3D / AR** | Three.js | In-browser vehicle rendering |
| **Charts** | Chart.js | Telemetry & analytics dashboards |
| **Database** | SQLite (dev) / PostgreSQL (prod) | Data persistence |
| **Migrations** | Flask-Migrate + Alembic | Schema versioning |
| **Server** | Gunicorn 21.2 | Production WSGI server |
| **AI API** | OpenAI GPT-4 | Chatbot & NLP features |

<br/>

## 📁 Project Structure

```
ola-electric-mobility/
│
├── app/
│   ├── blueprints/                 # Modular route handlers
│   │   ├── auth/                   # Login, register, profile, forgot password
│   │   ├── main/                   # Landing, vehicles, about, community
│   │   ├── ai_recommend/           # ML recommendation engine routes
│   │   ├── telemetry/              # IoT dashboard & WebSocket handlers
│   │   ├── charging/               # Station finder & slot booking
│   │   ├── admin/                  # Admin analytics dashboard
│   │   ├── api/                    # RESTful JSON API endpoints
│   │   └── home/                   # Root redirect handler
│   │
│   ├── services/
│   │   ├── ai_service.py           # ML scoring, battery prediction
│   │   ├── blockchain_service.py   # Web3 warranty contract handler
│   │   ├── iot_service.py          # MQTT client & telemetry processor
│   │   └── chatbot_service.py      # GPT-4 chatbot orchestration
│   │
│   ├── templates/                  # Jinja2 HTML templates
│   │   ├── base.html               # Master layout with nav & chatbot
│   │   ├── index.html              # Hero landing page
│   │   ├── ai_recommend.html       # Interactive recommendation UI
│   │   ├── telemetry_dashboard.html# Live vehicle monitor
│   │   ├── charging_stations.html  # Station map & booking
│   │   ├── ar_preview.html         # Three.js vehicle viewer
│   │   ├── cost_simulator.html     # EV vs petrol ROI calculator
│   │   └── auth/                   # Auth page templates
│   │
│   ├── static/
│   │   ├── css/                    # Stylesheets (main, dashboard, AR)
│   │   └── js/                     # Client-side logic per feature
│   │
│   ├── models.py                   # SQLAlchemy data models
│   ├── config.py                   # Environment configuration
│   ├── extensions.py               # Shared Flask extensions
│   └── __init__.py                 # App factory
│
├── migrations/                     # Alembic migration scripts
├── tests/                          # Test suite
├── instance/                       # SQLite DB (dev only)
├── run.py                          # App entry point
├── requirements.txt
├── .env.example
└── README.md
```

<br/>

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip / virtualenv
- Git
- (Optional) Node.js for frontend tooling
- (Optional) Ganache for local blockchain development

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/4RIVX/ola-electric-mobility.git
cd ola-electric-mobility
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Configure environment variables**
```bash
cp .env.example .env
```

Open `.env` and fill in your values:

```env
SECRET_KEY=your-strong-secret-key
JWT_SECRET_KEY=your-jwt-secret

DATABASE_URL=sqlite:///ola_electric.db        # Dev
# DATABASE_URL=postgresql://user:pass@host/db  # Prod

OPENAI_API_KEY=sk-...

MQTT_BROKER_URL=mqtt.eclipseprojects.io
MQTT_BROKER_PORT=1883

BLOCKCHAIN_NETWORK=ganache                    # ganache | polygon_mumbai | ethereum
```

**5. Initialize the database**
```bash
flask db upgrade
```

**6. Run the development server**
```bash
python run.py
```

Open [http://localhost:5000](http://localhost:5000) 🎉

<br/>

## 🗄️ Database Models

```
User ──────────────── Vehicle ──────────────── Telemetry
  │                     │                    (battery, speed,
  │                     │                     GPS, temp, dist)
  │                     │
  │                     └──────────────────── Maintenance
  │                                          (service logs +
  │                                           blockchain_hash)
  │
  ├── ChargingBooking ── ChargingStation
  │                      (slots, coords,
  │                       rate, status)
  │
  └── Community
       (eco_score, badges,
        rank, total_distance)
```

<br/>

## 🔌 API Reference

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| `GET` | `/api/vehicles` | List all vehicles | ✅ |
| `GET` | `/api/telemetry/<vehicle_id>` | Latest telemetry snapshot | ✅ |
| `POST` | `/ai/recommend` | Get ML vehicle recommendation | ❌ |
| `GET` | `/charging/` | List operational charging stations | ❌ |
| `POST` | `/charging/book` | Book a charging slot | ✅ |
| `GET` | `/telemetry/dashboard/<id>` | Live telemetry dashboard | ✅ |
| `GET` | `/admin/` | Admin analytics panel | 🔐 Admin |

<br/>

## 🧠 AI Recommendation Engine

The recommender uses a **weighted multi-criteria scoring algorithm**:

```python
Score = (Budget Match × 0.40)
      + (Range Adequacy × 0.35)
      + (Daily Travel Fit × 0.25)
```

Savings are computed using real-world Indian pricing:
- Petrol: ₹105/litre @ 45 km/litre
- Electricity: ₹8/unit @ 1.5 km/unit
- CO₂ offset: 120g per km avoided

**Battery Lifecycle Prediction** simulates 10-year capacity degradation:
```
Annual Degradation = Base (2%) + Fast Charge Penalty + Usage Intensity
```
Replacement is flagged when predicted capacity drops below **70%**.

<br/>

## ⛓️ Blockchain Architecture

```
User triggers service event
        │
        ▼
Flask Backend generates record
        │
        ▼
blockchain_service.py hashes payload (SHA-256)
        │
        ▼
Web3.py submits transaction to smart contract
        │
        ▼
Hash stored on Ethereum / Polygon
        │
        ▼
blockchain_hash saved to Maintenance.blockchain_hash
```

Supported networks:
| Network | Use Case |
|---------|----------|
| Ganache | Local development |
| Polygon Mumbai | Testing & QA |
| Polygon Mainnet | Production (low gas) |
| Ethereum Mainnet | High-value warranty records |

<br/>

## 📡 IoT Data Flow

```
Ola Scooter Sensors
       │
       │  (MQTT publish)
       ▼
Eclipse MQTT Broker (mqtt.eclipseprojects.io:1883)
       │
       │  (paho-mqtt subscribe)
       ▼
IoTService.on_message()
       │
       ├── Persist to Telemetry table (SQLAlchemy)
       │
       └── Emit via Flask-SocketIO → Browser Dashboard (real-time)
```

MQTT topic structure:
```
ola-electric/vehicles/{vehicle_id}/telemetry
ola-electric/vehicles/{vehicle_id}/alerts
```

<br/>

## 🔐 Security

- Passwords hashed with **Werkzeug PBKDF2-SHA256**
- Sessions managed via **Flask-Login** with secure cookie flags
- JWT tokens for stateless API authentication
- Route-level `@login_required` and admin guards
- Environment-based secret management via `.env` (never committed)
- CORS configured via **Flask-CORS**

<br/>

## 🌍 Deployment

### Production with Gunicorn + Nginx

```bash
# Install production deps
pip install gunicorn eventlet

# Run with Gunicorn (WebSocket-compatible)
gunicorn --worker-class eventlet -w 1 run:app --bind 0.0.0.0:8000
```

### Environment Checklist
- [ ] Set `DATABASE_URL` to PostgreSQL connection string
- [ ] Set strong `SECRET_KEY` and `JWT_SECRET_KEY`
- [ ] Add real `OPENAI_API_KEY`
- [ ] Configure `BLOCKCHAIN_NETWORK` for production
- [ ] Point `MQTT_BROKER_URL` to your secure broker
- [ ] Run `flask db upgrade` on prod DB

<br/>

## 🤝 Contributing

Contributions are welcome! Here's how to get started:

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'feat: add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

Please follow [Conventional Commits](https://www.conventionalcommits.org/) for commit messages.

<br/>

## 📄 License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for more information.

<br/>

## 👤 Author

**Arivumathi S**

[![GitHub](https://img.shields.io/badge/GitHub-4RIVX-181717?style=for-the-badge&logo=github)](https://github.com/4RIVX)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/arivumathimr)

<br/>

---

<div align="center">

**Built with ⚡ for India's electric future**

*Ola Electric Mobility Platform — Driving sustainability, one charge at a time.*

</div>

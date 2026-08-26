# MGM Fantasy Football

A custom fantasy football application combining the power of Sleeper API integration with NFLverse statistical analysis. Built to provide value-based drafting insights and intelligent waiver wire recommendations.

## 🏈 Features

### Phase 1: Draft War Room
- **Value-Based Drafting**: Historical player stats merged with current ADP
- **Live Sync**: Real-time draft tracking via Sleeper API
- **Player Rankings**: Custom projections based on NFLverse data

### Phase 2: In-Season Management
- **Roster Sync**: Automatic roster and matchup updates from Sleeper
- **Waiver Wire Analysis**: AI-powered free agent recommendations
- **Performance Tracking**: Weekly stats and trend analysis

## 🏗️ Architecture

```
mgm-fantasy/
├── frontend/          # React + TypeScript (Vite)
│   ├── src/
│   │   ├── App.tsx    # Main app with routing
│   │   └── ...
│   └── package.json
│
└── backend/           # Python FastAPI
    ├── app/
    │   ├── main.py    # FastAPI app
    │   └── routers/   # API endpoints
    │       ├── sleeper.py   # Sleeper API integration
    │       ├── players.py   # NFLverse data
    │       └── draft.py     # Draft analysis
    └── requirements.txt
```

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ (for frontend)
- Python 3.9+ (for backend)
- npm or yarn

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Frontend runs on: http://localhost:3000

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Backend runs on: http://localhost:8000
API docs: http://localhost:8000/docs

## 📊 Data Sources

- **Sleeper API**: Free read-only API for league/roster sync
- **NFLverse (`nfl_data_py`)**: Historical and play-by-play NFL statistics
- No enterprise subscriptions required!

## 🔧 Tech Stack

**Frontend**
- React 18
- TypeScript
- Vite
- React Router
- Axios

**Backend**
- FastAPI
- NFLverse (nfl_data_py)
- httpx (async HTTP)
- Pandas/NumPy

## 📝 API Endpoints

### Sleeper Integration
- `GET /api/sleeper/user/{username}` - Get user info
- `GET /api/sleeper/league/{league_id}` - Get league details
- `GET /api/sleeper/league/{league_id}/rosters` - Get rosters

### Player Data (NFLverse)
- `GET /api/players/stats/weekly` - Weekly player stats
- `GET /api/players/stats/seasonal` - Seasonal aggregates
- `GET /api/players/injuries` - Injury reports

### Draft Analysis
- `GET /api/draft/rankings` - Value-based player rankings
- `GET /api/draft/available` - Available players
- `POST /api/draft/value-analysis` - VBD calculations

## 🎯 Roadmap

- [ ] Real-time draft board UI
- [ ] Custom projection models
- [ ] Trade analyzer
- [ ] Mobile responsive design
- [ ] Historical trend charts
- [ ] Playoff simulator

## 📄 License

MIT

## 🤝 Contributing

This is a personal project, but feel free to fork and customize for your own leagues!

---

Built with ❤️ for fantasy football nerds who want more control over their data

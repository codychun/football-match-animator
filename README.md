# Football Match Animator - Interactive Match Visualization Web App

## Overview

Football Match Animator is a web-based visualization tool that transforms StatsBomb's extensive football match data into an immersive, animated match experience. Built for fans, analysts, and journalists to explore match events, player movements, and tactical decisions in real-time.

## Key Features

### 🎬 Match Event Animation
- **Timeline-based playback**: Watch matches unfold minute by minute from kickoff to final whistle
- **Real-time event visualization**: Each shot, pass, goal, card, substitution, and tactical shift appears as it happened
- **Auto-play and manual scrubbing**: Control playback speed or jump to specific moments
- **Multi-layer visualization**: See formations, player positions, event heatmaps, and 360° tracking simultaneously

### 📊 Detailed Event Exploration
- **Shot tracker with xG**: Every shot visualized with expected goals (xG), showing chance quality and location
- **Goal replays with freeze frames**: See opponent positioning and defensive structure at goal moments
- **Card timeline**: Yellow/red cards with player details, timing, and reasons
- **Substitution tracker**: Formation changes and player swaps with position updates
- **Tactical shift detection**: Automatic formation change identification with visual overlay

### ⚽ Dynamic Pitch Display
- **Real-time formation overlay**: Team formations (4-4-2, 4-3-3, etc.) displayed with player numbers
- **Player position heatmaps**: See where each player spends time on the pitch
- **Shot density maps**: Team and individual shot location distributions
- **Pass network visualization**: Passing patterns and teammate connections
- **360° freeze frames**: Detailed player positioning for key events (where available)

### 📱 User-Friendly Interface
- **Competition selector**: Choose from 50+ competitions (Premier League, Champions League, World Cup, etc.)
- **Match explorer**: Search by teams, date competition
- **Event filters**: Focus on specific event types (goals, shots, cards, etc.)
- **Downloadable visualizations**: Export charts and pitch plots as images

## What Makes This Novel

### 1. First-Of-Its-Kind Match Animation for Open Data
Unlike traditional analytics dashboards that show static charts, this tool **animates matches frame-by-frame** using professional event data. No other open-source tool provides this immersive match replay experience for free.

### 2. 360° Tracking Integration
- Integrates StatsBomb's 360° freeze frame data (player tracking) with regular event streams
- Shows opponent defensive positioning at shot moments
- Visualizes spacing, pressing, and tactical structures in real-time

### 3. Automatic Formation Detection
- Reads lineup and position data to automatically identify formations
- Tracks tactical shifts and changes throughout the match
- Displays formation names (4-4-2, 4-3-3, 3-5-2, etc.) with visual confirmation

### 4. Multi-Competition Support
Access data from:
- **Club competitions**: Premier League, La Liga, Bundesliga, Serie A, MLS
- **International tournaments**: World Cup, UEFA Euro, Copa America, Africa Cup
- **Women's football**: Women's World Cup, FA WSL
- **Historical data**: Matches spanning 1950s to 2024

### 5. Professional Analytics for Free
Brings soccer analytics tools previously available only to professional clubs and premium news outlets:
- Expected goals (xG) calculations
- Advanced shot metrics (body part, technique, distance)
- Passing networks and positional intelligence
- Pressure indicators and defensive action tracking

## Why It's Useful For Different Users

### For Fans
- Relive classic matches with professional-grade visualizations
- Understand tactical decisions managers made in real-time
- Compare your favorite players' shot locations and quality
- See how formations changed after substitutions

### For Aspiring Analysts
- Learn football analytics techniques using real match data
- Practice reading professional football data and patterns
- Build portfolio-quality visualizations
- Understand modern tactical analysis methods

### For Journalists and Content Creators
- Create compelling match graphics for articles and social media
- Find interesting tactical stories with data support
- Export images for news coverage
- Quick access to historical match context

### For Coaches and Scouters
- Analyze opponent formations and tactical approaches
- Study team style patterns across matches
- Identify player positioning tendencies
- Prepare match analyses with visual evidence

### For Educators and Students
- Football analytics training tool
- Data visualization and web development project example
- Sports science teaching resource
- Programming showcase for sports data

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

```bash
# Clone the repository
git clone <repository-url> football-match-animator
cd football-match-animator

# Create virtual environment (recommended)
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Quick Start Guide

1. **Select Competition**: Choose from the dropdown (e.g., Premier League, FIFA World Cup)
2. **Pick a Match**: Select from available matches (teams, date, score)
3. **Press Play**: Watch the match animate from beginning to end
4. **Explore Details**:
   - Hover over shots to see xG values
   - Click events to see full details
   - Adjust playback speed (slow motion to 8x fast-forward)
   - Filter by event type (goals, shots, cards, subs)

## Technical Architecture

### Frontend
- **Streamlit**: Python web framework for rapid prototyping
- **Matplotlib**: Pitch visualization and event plotting
- **mplsoccer**: Soccer-specific plotting library

### Backend
- **Python**: Data processing and event handling
- **Pandas**: Data manipulation and aggregation
- **Requests**: Fetching StatsBomb data from GitHub

### Data Sources
- **StatsBomb Open Data**: Professional football data from GitHub API
- **Event Streams**: 24+ event types per match
- **360 Tracking**: Player coordinate data (where available)
- **Lineups**: Formations, positions, substitutions

## Event Types Supported

- ⚽ Goals with xG and shot details
- 🎯 Shots with location, technique, and quality
- 🟨🟥 Yellow/Red cards
- 🔄 Substitutions
- 📋 Tactical shifts (formation changes)
- 🧤 Goalkeeper events
- 📊 Pressure indicators
- 🦶 Passes (all types)
- 🏃 Dribbles and carries
- 🛡️ Defensive actions (blocks, clearances, interceptions)
- 💥 Duels and aerial challenges
- 🚩 Corner kicks and set pieces
- 🧼 Ball recoveries and turnovers

## Data Limitations

- 360° tracking data is only available for selected matches in the dataset
- Historical data coverage varies by competition
- Some competitions have limited event detail (e.g., older matches)
- Real-time data updates are not available (all data is historical)

## Future Enhancements (Planned)

- [ ] Multi-match comparisons
- [ ] Player performance dashboards across seasons
- [ ] Team style analytics (pressing, possession, shot volume)
- [ ] Head-to-head matchups
- [ ] Export match report PDFs
- [ ] Integration with live data streams
- [ ] Mobile app version
- [ ] API for third-party integrations

## Contributing

We welcome contributions! Areas open for development:
- New visualization types
- Performance optimizations
- Additional data source integrations
- UI/UX improvements
- New analytics features

## License

This project uses:
- **StatsBomb Open Data** (non-commercial license)
- **mplsoccer** (MIT license)
- **Streamlit** (Apache 2.0 license)
- Custom contribution (MIT license)

## Credits

- **StatsBomb**: Providing professional football data as open data
- **mplsoccer library**: Soccer visualization tools
- **Streamlit**: Web framework foundation

## Contact

For questions, issues, or collaboration opportunities, please open an issue on GitHub.

---

## Example Use Cases

### Case 1: Tactical Analysis
"A journalist wants to analyze Manchester City's 4-3-3 formation in a Champions League match. They select the match, watch the animation, capture screenshots of formation changes after a 60th-minute substitution, and use the exported images for their article."

### Case 2: Fan Engagement
"A Liverpool fan wants to relive the 2019 Champions League final. They select the match, press play, watch key goals unfold with xG overlays, see the penalty shootout event timeline, and share memorable moments on social media."

### Case 3: Scout Report
"A youth scout analyzes a striker's shot locations and quality across three U-20 World Cup matches. They filter to shot events, generate heatmaps, review xG values, and prepare a player evaluation report."

---

Built with 🧡 for football fans everywhere
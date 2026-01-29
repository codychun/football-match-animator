# Football Match Animator - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Python 3.8 or higher
- pip package manager
- 200MB free space

### Step 1: Install Dependencies

```bash
# Navigate to project directory
cd football-match-animator

# (Optional) Create virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install required packages
pip install -r requirements.txt

# Or use the simple setup script
python setup.py
```

### Step 2: Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### Step 3: Select a Match

1. Click **"Load Competitions"** in the sidebar
2. Select a competition (e.g., "England - Premier League (2023/2024)")
3. Choose a match from the dropdown (e.g., "Manchester City FC vs Arsenal FC")
4. Click **"Load Match Data"** button

### Step 4: Explore the Match

Once data loads, you'll see:

- **📊 Match Statistics** - Total shots, goals, xG metrics
- **🏟️ Pitch Visualization** - Shot map with expected goals coloring
- **📅 Event Timeline** - Browse events minute-by-minute
- **🧩 Formations** - Team lineups with player numbers

---

## 📱 Using the Timeline

The event timeline allows you to watch the match unfold:

1. Use the slider to jump to any minute (0-90+)
2. Click events in the list to expand details
3. See shots with xG values overlaid on events
4. Scroll through all events with timestamps

---

## 🎯 Understanding Shot Maps

The pitch visualization shows all shots with:

- **Red markers** (★) = Goals
- **Orange dots** = Moderate chance shots (xG 0.2-0.5)
- **Green dots** = Low chance shots (xG < 0.2)
- **Red numbers** = Distance-based expected goals

Hover over any shot to see the exact xG value!

---

## 💡 Tips

- Start with high-profile matches (Champions League, Premier League finals)
- Use the event filter to focus on goals, cards, or substitutions
- Download pitch plots for use in articles or reports
- Compare formations before/after substitutions

---

## 🛠️ Troubleshooting

### "No competitions loaded"
- Click "Load Competitions" button in sidebar
- Check your internet connection (data fetched from GitHub)

### "Error loading match data"
- Some matches may not have events available
- Try a different match or competition

### App runs slowly
- Use a computer with at least 4GB RAM
- Select matches with 360% tracking available (faster load)
- Close other browser tabs

---

## 📊 Supported Competitions

### Club Competitions
- **Premier League** (England, 2003-2024)
- **La Liga** (Spain, 2008-2024)
- **Bundesliga** (Germany, 2015-2024)
- **Serie A** (Italy, 2015-2024)
- **MLS** (USA, 2023-2024)
- **Champions League** (Europe, 1971-2024)

### International Tournaments
- **FIFA World Cup** (1958-2022)
- **UEFA Euro** (2020, 2024)
- **Copa America** (2024)
- **Africa Cup of Nations** (multiple years)

### Women's Football
- **FIFA Women's World Cup** (2019, 2023)
- **FA Women's Super League** (England, 2018-2024)

### Youth Competitions
- **FIFA U-20 World Cup** (multiple years)
- **UEFA European Under-21 Championship** (Various)

---

## 🎓 Learning Resources

### For New Users
- Watch matches to understand football analytics
- Compare shot maps between winners/losers
- Analyze team formations and tactical changes

### For Analysts
- Calculate advanced metrics from events
- Study pressing patterns and position switches
- Build custom visualizations

### For Developers
- Explore the StatsBomb data structure
- Add new visualization types
- Contribute features via pull requests

---

## 🆘 Need Help?

- Open an issue on GitHub
- Read the full README.md
- Check CONTRIBUTING.md for development tips
- Review StatsBomb API documentation

---

## 🎉 Enjoy Exploring Football Data!

Built for fans, by fans. Happy analyzing! ⚽
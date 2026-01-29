# Football Match Animator - Main Streamlit App
# Interactive web application for visualizing football matches using StatsBomb data

import streamlit as st
import pandas as pd
import numpy as np
from typing import Dict, List
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch
import matplotlib.animation as animation
import seaborn as sns

from statsbomb_data import StatsBombData

# Page configuration
st.set_page_config(
    page_title="Football Match Animator",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-title {
        font-size: 2.5rem;
        color: #1f9e5c;
        text-align: center;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .subtitle {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 30px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-title">⚽ Football Match Animator</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Interactive match visualization from StatsBomb professional football data</p>', unsafe_allow_html=True)

st.divider()

# Initialize session state
if 'competitions' not in st.session_state:
    st.session_state.competitions = None
if 'selected_competition' not in st.session_state:
    st.session_state.selected_competition = None
if 'selected_season' not in st.session_state:
    st.session_state.selected_season = None
if 'matches' not in st.session_state:
    st.session_state.matches = None
if 'selected_match' not in st.session_state:
    st.session_state.selected_match = None
if 'events' not in st.session_state:
    st.session_state.events = None
if 'events_df' not in st.session_state:
    st.session_state.events_df = None
if 'lineups' not in st.session_state:
    st.session_state.lineups = None
if 'formations' not in st.session_state:
    st.session_state.formations = None
if 'current_event_index' not in st.session_state:
    st.session_state.current_event_index = 0

def load_competitions():
    """Load all competitions"""
    st.session_state.competitions = StatsBombData.get_competitions()

def draw_pitch(ax, pitch_color="#f0f8ff", line_color="black"):
    """Draw a football pitch with professional markings"""
    # Pitch dimensions (105m x 68m)
    pitch_length = 105
    pitch_width = 68

    # Set pitch background
    ax.set_facecolor(pitch_color)

    # Outer boundary
    ax.add_patch(Rectangle((0, 0), pitch_length, pitch_width,
                         fill=False, edgecolor=line_color, linewidth=2))

    # Center line
    ax.plot([pitch_length/2, pitch_length/2], [0, pitch_width],
            color=line_color, linewidth=2)

    # Center circle
    center_circle = Circle((pitch_length/2, pitch_width/2), 9.15,
                          fill=False, edgecolor=line_color, linewidth=2)
    ax.add_patch(center_circle)

    # Penalty areas
    ax.add_patch(Rectangle((0, pitch_width/2 - 20.32), 16.5, 40.64,
                         fill=False, edgecolor=line_color, linewidth=2))
    ax.add_patch(Rectangle((pitch_length-16.5, pitch_width/2 - 20.32), 16.5, 40.64,
                         fill=False, edgecolor=line_color, linewidth=2))

    # Goal areas
    ax.add_patch(Rectangle((0, pitch_width/2 - 9.16), 5.5, 18.32,
                         fill=False, edgecolor=line_color, linewidth=2))
    ax.add_patch(Rectangle((pitch_length-5.5, pitch_width/2 - 9.16), 5.5, 18.32,
                         fill=False, edgecolor=line_color, linewidth=2))

    # Penalty spots
    ax.plot(11, pitch_width/2, 'o', color=line_color, markersize=5)
    ax.plot(pitch_length-11, pitch_width/2, 'o', color=line_color, markersize=5)

    # Goals
    ax.add_patch(Rectangle((-2, pitch_width/2 - 3.66), 2, 7.32,
                         fill=False, edgecolor=line_color, linewidth=2))
    ax.add_patch(Rectangle((pitch_length, pitch_width/2 - 3.66), 2, 7.32,
                         fill=False, edgecolor=line_color, linewidth=2))

    # Styling
    ax.set_xlabel("Distance (m)")
    ax.set_ylabel("Width (m)")
    ax.set_xlim(-5, pitch_length + 5)
    ax.set_ylim(-5, pitch_width + 5)
    ax.set_aspect('equal')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.spines['left'].set_visible(False)

def plot_shots(ax, shots_df, team_color_map):
    """Plot shots on the pitch with xG coloring"""
    for _, shot in shots_df.iterrows():
        location = shot.get('location')
        if not location or len(location) != 2:
            continue

        x, y = location
        xg = shot.get('xg', 0)
        outcome = shot.get('shot_outcome', '')
        team_name = shot.get('team_name', '')

        # Color based on xG
        if xg >= 0.5:
            color = '#ff4d4d'  # Red for high xG
        elif xg >= 0.2:
            color = '#ffa500'  # Orange
        else:
            color = '#32cd32'  # Green for low xG

        # Marker size based on xG
        size = 50 + (xg * 100)

        alpha = 0.8
        edgecolor = 'black'

        marker = 'o'
        if 'goal' in str(outcome).lower():
            marker = '*'
            color = '#ff0000'
            size = 150
        elif 'saved' in str(outcome).lower():
            edgecolor = 'red'

        ax.scatter(x, y, s=size, c=color, marker=marker,
                  alpha=alpha, edgecolors=edgecolor, linewidth=1, zorder=5)

        # Add xG label for notable shots
        if xg >= 0.1:
            ax.text(x + 1, y, f'{xg:.2f}',
                   fontsize=7, color='black',
                   bbox=dict(facecolor='white', alpha=0.7,
                            edgecolor='black', boxstyle='round,pad=0.2'))

def display_match_sidebar():
    """Display match selection sidebar"""
    with st.sidebar:
        st.header("⚙️ Match Selection")

        # Load competitions button
        if st.button("Load Competitions"):
            with st.spinner("Loading competitions..."):
                load_competitions()

        # Competition selection
        if st.session_state.competitions is not None:
            # Format competitions for dropdown
            competition_options = []
            competition_dict = {}
            for comp in st.session_state.competitions:
                name = f"{comp['country_name']} - {comp['competition_name']} ({comp['season_name']})"
                competition_options.append(name)
                competition_dict[name] = {
                    'competition_id': comp['competition_id'],
                    'season_id': comp['season_id'],
                    'competition_name': comp['competition_name'],
                    'season_name': comp['season_name']
                }

            selected_comp = st.selectbox("Select Competition", competition_options)

            if selected_comp:
                comp_data = competition_dict[selected_comp]
                st.session_state.selected_competition = comp_data['competition_name']
                st.session_state.selected_season = comp_data['season_name']

                # Load matches
                with st.spinner("Loading matches..."):
                    matches = StatsBombData.get_matches(
                        comp_data['competition_id'],
                        comp_data['season_id']
                    )
                    st.session_state.matches = matches

                if matches:
                    st.success(f"Found {len(matches)} matches")

                    def get_match_name(match):
                        """Safely extract match name with error handling"""
                        try:
                            home_team = match.get('home_team', {}).get('home_team_name', 'Unknown')
                            away_team = match.get('away_team', {}).get('away_team_name', 'Unknown')
                            match_score = match.get('match_score', {})
                            home_score = match_score.get('home_team_score', 'N/A')
                            away_score = match_score.get('away_team_score', 'N/A')
                            match_date = match.get('match_date', 'Unknown date')[:10]
                            return f"{home_team} vs {away_team} ({home_score}-{away_score}) - {match_date}"
                        except Exception as e:
                            return f"Match error - {str(e)}"

                    # Match selection
                    match_options = [get_match_name(m) for m in matches]
                    match_matches = {option: match for option, match in zip(match_options, matches)}

                    selected_match = st.selectbox("Select Match", match_options)

                    if selected_match:
                        match_data = match_matches[selected_match]
                        st.session_state.selected_match = match_data

                        # Safely extract match details
                        match_date = match_data.get('match_date', 'Unknown')
                        home_team_name = match_data.get('home_team', {}).get('home_team_name', 'Unknown')
                        away_team_name = match_data.get('away_team', {}).get('away_team_name', 'Unknown')
                        match_score = match_data.get('match_score', {})
                        home_score = match_score.get('home_team_score', 'N/A')
                        away_score = match_score.get('away_team_score', 'N/A')

                        st.info(f"""
                        **Match Details:**
                        - Date: {match_date}
                        - Home: {home_team_name}
                        - Away: {away_team_name}
                        - Score: {home_score}-{away_score}
                        """)

                        # Load match data button
                        if st.button("Load Match Data 📊"):
                            load_match_data(match_data)

def load_match_data(match_data):
    """Load events and lineups for selected match"""
    match_id = match_data.get('match_id')
    home_team_name = match_data.get('home_team', {}).get('home_team_name', 'Home Team')
    away_team_name = match_data.get('away_team', {}).get('away_team_name', 'Away Team')

    with st.spinner(f"Loading data for {home_team_name} vs {away_team_name}..."):
        try:
            # Load events
            events = StatsBombData.get_match_events(match_id)
            st.session_state.events = events

            # Parse to dataframe
            events_df = StatsBombData.parse_events_to_dataframe(events)
            st.session_state.events_df = events_df

            # Load lineups
            lineups = StatsBombData.get_match_lineups(match_id)
            st.session_state.lineups = lineups

            # Extract formations
            formations = StatsBombData.get_formations(lineups)
            st.session_state.formations = formations

            st.success(f"Loaded {len(events)} events!")

        except Exception as e:
            st.error(f"Error loading match data: {str(e)}")

def display_event_timeline(events_df):
    """Display interactive event timeline"""
    st.header("📅 Event Timeline")

    if events_df is None or len(events_df) == 0:
        st.warning("No events loaded. Select a match to load event data.")
        return

    # Filter to key events
    key_events_df = StatsBombData.filter_events(events_df)

    # Minute slider
    all_minutes = sorted(key_events_df['minute'].unique())
    current_minute = st.slider(
        "Match Minute",
        min_value=0,
        max_value=max(all_minutes) if all_minutes else 0,
        value=0,
        step=1
    )

    # Get events up to current minute
    events_up_to_now = key_events_df[key_events_df['minute'] <= current_minute]

    st.info(f"Showing events up to minute {current_minute} ({len(events_up_to_now)} events)")

    # Create two columns
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Event List")
        for _, event in events_up_to_now.iterrows():
            minute = event['minute']
            event_type = event['type_name']
            team = event.get('team_name', '')
            player = event.get('player_name', '')

            # Format event display
            icon_emoji = get_event_icon(event_type)
            display_text = f":{icon_emoji}: **{minute}'** {event_type}"

            if team:
                display_text += f" - {team}"
            if player:
                display_text += f" ({player})"

            # Add details for specific events
            if event_type == 'Shot':
                xg = event.get('xg', 0)
                outcome = event.get('shot_outcome', '')
                if xg > 0:
                    display_text += f" - **xG: {xg:.2f}**"
                if outcome:
                    display_text += f" - {outcome}"

            st.markdown(display_text)

def get_event_icon(event_type):
    """Get emoji icon for event type"""
    icons = {
        'Shot': 'soccer',
        'Goal': 'goal',
        'Foul Committed': 'yellow_square',
        'Substitution': 'arrows_counterclockwise',
        'Tactical Shift': 'bricks',
        'Half Start': 'right_arrow',
        'Half End': 'left_arrow',
        'Pass': 'link',
        'Corner': 'arrow_forward',
    }
    return icons.get(event_type, 'square')

def display_pitch_visualization():
    """Display pitch with shots and events"""
    st.header("🏟️ Pitch Visualization")

    if st.session_state.events_df is None:
        st.warning("No match data loaded. Select a match to load match data.")
        return

    events_df = st.session_state.events_df

    # Filter shots
    shots_df = events_df[events_df['type_name'] == 'Shot']

    if len(shots_df) == 0:
        st.info("No shots to display for this match.")
        return

    st.info(f"Displaying {len(shots_df)} shots")

    # Create figure
    fig, ax = plt.subplots(figsize=(12, 8))

    # Draw pitch
    draw_pitch(ax)

    # Plot shots
    team_color_map = {}
    plot_shots(ax, shots_df, team_color_map)

    # Add legend
    legend_elements = [
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#ff4d4d',
                  markersize=10, label='High xG (≥0.5)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#ffa500',
                  markersize=10, label='Medium xG (0.2-0.5)'),
        plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='#32cd32',
                  markersize=10, label='Low xG (<0.2)'),
        plt.Line2D([0], [0], marker='*', color='w', markerfacecolor='#ff0000',
                  markersize=15, label='Goal'),
    ]
    ax.legend(handles=legend_elements, loc='upper right')

    plt.title("Shot Map with Expected Goals (xG)")
    plt.tight_layout()

    st.pyplot(fig)

def display_match_statistics():
    """Display match statistics summary"""
    st.header("📊 Match Statistics")

    if st.session_state.events_df is None:
        st.warning("No match data loaded.")
        return

    events_df = st.session_state.events_df

    # Get shot summary
    shot_summary = StatsBombData.get_shot_summary(events_df)

    if not shot_summary:
        st.info("No shot data available for this match.")
        return

    # Calculate team-specific stats
    teams = events_df['team_name'].unique()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Shots", shot_summary['total_shots'])

    with col2:
        st.metric("Goals", shot_summary['goals'])

    with col3:
        if shot_summary['total_shots'] > 0:
            conversion_rate = (shot_summary['goals'] / shot_summary['total_shots']) * 100
            st.metric("Conversion Rate", f"{conversion_rate:.1f}%")

    st.divider()

    st.subheader("Expected Goals (xG)")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total xG", f"{shot_summary['total_xg']:.2f}")

    with col2:
        st.metric("Average xG", f"{shot_summary['avg_xg']:.2f}")

    with col3:
        st.metric("Highest xG Shot", f"{shot_summary['max_xg']:.2f}")

    # Team breakdown
    st.divider()
    st.subheader("Team Breakdown")

    if len(teams) >= 2:
        team1, team2 = teams[0], teams[1]

        team1_shots = events_df[(events_df['team_name'] == team1) &
                               (events_df['type_name'] == 'Shot')]
        team2_shots = events_df[(events_df['team_name'] == team2) &
                               (events_df['type_name'] == 'Shot')]

        col1, col2 = st.columns(2)

        with col1:
            st.write(f"**{team1}**")
            st.metric("Shots", len(team1_shots))
            if len(team1_shots) > 0:
                st.metric("xG", f"{team1_shots['xg'].sum():.2f}")
                goals = len(team1_shots[team1_shots['shot_outcome'].str.contains('Goal', na=False)])
                st.metric("Goals", goals)

        with col2:
            st.write(f"**{team2}**")
            st.metric("Shots", len(team2_shots))
            if len(team2_shots) > 0:
                st.metric("xG", f"{team2_shots['xg'].sum():.2f}")
                goals = len(team2_shots[team2_shots['shot_outcome'].str.contains('Goal', na=False)])
                st.metric("Goals", goals)

def display_formations():
    """Display team formations"""
    st.header("🧩 Formations")

    if st.session_state.formations is None:
        st.warning("No formation data loaded.")
        return

    formations = st.session_state.formations

    for team_name, players in formations.items():
        st.subheader(f"{team_name}")

        # Display players in a table
        player_data = []
        for player in players:
            player_name = player.get('player_name', '')
            jersey_number = player.get('jersey_number', '')
            position = player.get('position', {})

            if isinstance(position, dict):
                position_name = position.get('name', '')
            else:
                position_name = str(position)

            player_data.append({
                'Number': jersey_number,
                'Player': player_name,
                'Position': position_name
            })

        if player_data:
            df = pd.DataFrame(player_data)
            df = df.sort_values('Number')
            st.dataframe(df, use_container_width=True)

def display_pass_network():
    """Display pass network visualization showing connections between teammates"""
    st.header("🔗 Pass Network")

    if st.session_state.events_df is None:
        st.warning("No match data loaded.")
        return

    events_df = st.session_state.events_df

    # Get pass events
    passes_df = events_df[events_df['type_name'] == 'Pass']

    if len(passes_df) == 0:
        st.info("No pass data available for this match.")
        return

    # Get teams
    teams = events_df['team_name'].unique()
    if len(teams) == 0:
        st.info("No team data available.")
        return

    # Select team
    selected_team = st.selectbox("Select Team for Pass Network", teams)

    # Filter passes for selected team
    team_passes_df = passes_df[passes_df['team_name'] == selected_team]

    if len(team_passes_df) == 0:
        st.info(f"No passes found for {selected_team}")
        return

    # Calculate pass connections
    pass_connections = {}
    player_positions = {}
    pass_counts = {}

    for _, pass_event in team_passes_df.iterrows():
        player_name = pass_event.get('player_name', 'Unknown')
        recipient = pass_event.get('recipient') if 'recipient' in team_passes_df.columns else None
        if pd.isna(recipient):
            recipient = None

        # Store player positions (use pass locations as proxy)
        try:
            location = pass_event.get('location')
            # Check if location is valid
            if location is not None:
                # Convert to list if it's a Series or numpy array
                if hasattr(location, 'tolist'):
                    location = location.tolist()
                elif isinstance(location, pd.Series):
                    location = location.values.tolist()

                # Now check if it's a valid list/tuple/array
                if isinstance(location, (list, tuple)) and len(location) >= 2:
                    # Check if first two elements are valid numbers
                    x, y = location[0], location[1]
                    if isinstance(x, (int, float)) and isinstance(y, (int, float)):
                        if player_name not in player_positions:
                            player_positions[player_name] = [float(x), float(y)]
        except Exception:
            pass  # Skip invalid location data

        # Count pass connections
        if recipient and recipient != player_name:
            key = tuple(sorted([player_name, recipient]))
            pass_connections[key] = pass_connections.get(key, 0) + 1

            # Store pass counts per player
            pass_counts[player_name] = pass_counts.get(player_name, 0) + 1
            pass_counts[recipient] = pass_counts.get(recipient, 0) + 1

    if len(pass_connections) == 0:
        st.info("No complete pass data found (recipient information may not be available)")
        return

    if not player_positions:
        st.info("No valid position data found for pass network")
        return

    # Create pass network visualization
    col1, col2 = st.columns([2, 1])

    with col1:
        fig, ax = plt.subplots(figsize=(12, 10))

        # Draw pitch
        draw_pitch(ax)

        # Draw pass connections
    max_passes = max(pass_connections.values()) if pass_connections else 1

    for (player1, player2), count in pass_connections.items():
        if player1 in player_positions and player2 in player_positions:
            pos1 = player_positions[player1]
            pos2 = player_positions[player2]

            # Line width based on pass count
            linewidth = 1 + (count / max_passes) * 3
            alpha = 0.3 + (count / max_passes) * 0.5

            ax.plot([pos1[0], pos2[0]], [pos1[1], pos2[1]],
                   color='blue', linewidth=linewidth, alpha=alpha, zorder=1)

    # Draw players as nodes
    for player_name, position in player_positions.items():
        pass_count = pass_counts.get(player_name, 0)
        size = 100 + pass_count * 2

        ax.scatter(position[0], position[1], s=size, c='red',
                  edgecolors='black', linewidth=2, zorder=5)
        ax.text(position[0] + 1, position[1], player_name,
               fontsize=8, bbox=dict(facecolor='white', alpha=0.7,
                                      edgecolor='black', boxstyle='round,pad=0.3'))

    plt.title(f"{selected_team} - Pass Network (Connectivity)")
    plt.tight_layout()
    st.pyplot(fig)

    with col2:
        st.subheader("Pass Statistics")
        top_passers = sorted(pass_counts.items(), key=lambda x: x[1], reverse=True)[:10]

        for i, (player, count) in enumerate(top_passers, 1):
            st.metric(f"{i}. {player}", f"{count} passes")

    st.info(f"""
    **Pass Network Details:**
    - Total connections: {len(pass_connections)}
    - Active players: {len(player_positions)}
    - Most passes between any two players: {max_passes}
    """)

def display_heatmaps():
    """Display heatmap visualizations of event locations"""
    st.header("🔥 Heatmaps")

    if st.session_state.events_df is None:
        st.warning("No match data loaded.")
        return

    events_df = st.session_state.events_df

    # Filter events with location data
    events_with_location = events_df[events_df['location'].notna()]

    # Get teams
    teams = events_df['team_name'].unique()
    if len(teams) == 0:
        st.info("No team data available.")
        return

    # Select team for heatmap
    selected_team = st.selectbox("Select Team for Heatmaps", teams)

    # Filter events for selected team
    team_events_df = events_with_location[events_with_location['team_name'] == selected_team]

    if len(team_events_df) == 0:
        st.info(f"No location data found for {selected_team}")
        return

    # Create tabs for different heatmap types
    tab1, tab2, tab3 = st.tabs(["Shot Heatmap", "Pass Heatmap", "All Events"])

    with tab1:
        st.subheader(f"{selected_team} - Shot Locations")

        # Get shots for team
        team_shots_df = team_events_df[team_events_df['type_name'] == 'Shot']

        if len(team_shots_df) > 0:
            # Create shot locations for KDE plot
            shot_locations = []
            for _, shot in team_shots_df.iterrows():
                loc = shot.get('location')
                if loc and len(loc) == 2:
                    shot_locations.append(loc)

            if shot_locations:
                shot_locations = np.array(shot_locations)

                # Create figure
                fig, ax = plt.subplots(figsize=(12, 8))

                # Draw pitch
                draw_pitch(ax)

                # Create heatmap
                sns.kdeplot(x=shot_locations[:, 0], y=shot_locations[:, 1],
                           levels=10, cmap='YlOrRd', fill=True,
                           alpha=0.6, ax=ax)

                # Overlay actual shot points
                ax.scatter(shot_locations[:, 0], shot_locations[:, 1],
                          c='black', s=30, alpha=0.5, edgecolors='white')

                plt.title(f"{selected_team} - Shot Heatmap")
                plt.tight_layout()
                st.pyplot(fig)
            else:
                st.info("No shot positions available")
        else:
            st.info("No shots found for this team")

    with tab2:
        st.subheader(f"{selected_team} - Pass Locations")

        # Get passes for team
        team_passes_df = team_events_df[team_events_df['type_name'] == 'Pass']

        if len(team_passes_df) > 0:
            # Create pass locations for KDE plot
            pass_locations = []
            for _, pass_event in team_passes_df.iterrows():
                loc = pass_event.get('location')
                if loc and len(loc) == 2:
                    pass_locations.append(loc)

            if pass_locations:
                pass_locations = np.array(pass_locations)

                # Create figure
                fig, ax = plt.subplots(figsize=(12, 8))

                # Draw pitch
                draw_pitch(ax)

                # Create heatmap
                sns.kdeplot(x=pass_locations[:, 0], y=pass_locations[:, 1],
                           levels=15, cmap='Blues', fill=True,
                           alpha=0.6, ax=ax)

                # Overlay actual pass points
                ax.scatter(pass_locations[:, 0], pass_locations[:, 1],
                          c='white', s=20, alpha=0.5, edgecolors='black')

                plt.title(f"{selected_team} - Pass Heatmap")
                plt.tight_layout()
                st.pyplot(fig)
            else:
                st.info("No pass positions available")
        else:
            st.info("No passes found for this team")

    with tab3:
        st.subheader(f"{selected_team} - All Events")

        # Create event locations for KDE plot
        event_locations = []
        for _, event in team_events_df.iterrows():
            loc = event.get('location')
            if loc and len(loc) == 2:
                event_locations.append(loc)

        if event_locations:
            event_locations = np.array(event_locations)

            # Create figure
            fig, ax = plt.subplots(figsize=(12, 8))

            # Draw pitch
            draw_pitch(ax)

            # Create heatmap
            sns.kdeplot(x=event_locations[:, 0], y=event_locations[:, 1],
                       levels=12, cmap='plasma', fill=True,
                       alpha=0.6, ax=ax)

            plt.title(f"{selected_team} - Event Location Heatmap")
            plt.tight_layout()
            st.pyplot(fig)
        else:
            st.info("No event positions available")

def display_match_animation():
    """Display frame-by-frame animation of match events"""
    st.header("🎬 Match Animation")

    if st.session_state.events_df is None:
        st.warning("No match data loaded.")
        return

    events_df = st.session_state.events_df
    events_df = events_df.sort_values(['minute', 'second']).reset_index(drop=True)

    if len(events_df) == 0:
        st.info("No events to animate.")
        return

    # Filter to key events for better animation
    key_events_df = events_df[events_df['type_name'].isin(
        ['Shot', 'Goal', 'Foul Committed', 'Substitution', 'Tactical Shift']
    )]

    display_events = events_df if len(key_events_df) < 50 else key_events_df
    total_events = len(display_events)

    # Initialize animation controls
    if 'current_anim_event' not in st.session_state:
        st.session_state.current_anim_event = 0
    if 'is_playing' not in st.session_state:
        st.session_state.is_playing = False
    if 'animation_speed' not in st.session_state:
        st.session_state.animation_speed = 1.0

    # Controls col
    col1, col2, col3, col4, col5, col6 = st.columns([1, 1, 1, 1, 2, 2])

    with col1:
        if st.button("⏮️ prev"):
            if st.session_state.current_anim_event > 0:
                st.session_state.current_anim_event -= 1
                st.rerun()

    with col2:
        play_pause = "⏸️ Pause" if st.session_state.is_playing else "▶️ Play"
        if st.button(play_pause):
            st.session_state.is_playing = not st.session_state.is_playing
            if st.session_state.is_playing:
                st.rerun()

    with col3:
        if st.button("next ⏭️"):
            if st.session_state.current_anim_event < total_events - 1:
                st.session_state.current_anim_event += 1
                st.rerun()

    with col4:
        speed = st.slider("Speed", 0.5, 5.0, st.session_state.animation_speed, 0.5)
        st.session_state.animation_speed = speed

    with col5:
        st.write(f"Event: {st.session_state.current_anim_event + 1}/{total_events}")

    with col6:
        if st.slider("Event Index", 0, total_events - 1,
                     st.session_state.current_anim_event,
                     key="event_slider") != st.session_state.current_anim_event:
            st.session_state.current_anim_event = st.session_state.get("event_slider", 0)
            st.rerun()

    st.divider()

    # Auto-play logic
    if st.session_state.is_playing:
        import time
        time.sleep(1.0 / st.session_state.animation_speed)
        if st.session_state.current_anim_event < total_events - 1:
            st.session_state.current_anim_event += 1
            st.rerun()
        else:
            st.session_state.is_playing = False

    # Display current event
    current_idx = st.session_state.current_anim_event
    if current_idx >= 0 and current_idx < total_events:
        event = display_events.iloc[current_idx]

        col1, col2 = st.columns([2, 1])

        with col1:
            # Create pitch visualization with current event
            fig, ax = plt.subplots(figsize=(12, 8))
            draw_pitch(ax)

            # Show event location
            location = event.get('location')
            event_type = event.get('type_name', 'Unknown')
            team_name = event.get('team_name', 'Unknown')
            player_name = event.get('player_name', 'Unknown')
            minute = event.get('minute', 0)
            second = event.get('second', 0)

            if location and len(location) >= 2:
                x, y = location[0], location[1]

                # Marker based on event type
                marker = 'o'
                color = 'blue'
                size = 200

                if event_type == 'Shot':
                    marker = 'X'  # X marker for shots
                    color = 'red'
                    xg = event.get('xg', 0)
                    if 'goal' in str(event.get('shot_outcome', '')).lower():
                        marker = '*'  # Star for goals
                        color = 'darkred'
                        size = 400
                elif event_type == 'Goal':
                    marker = '*'  # Star for goals
                    color = 'red'
                    size = 400
                elif event_type == 'Foul Committed':
                    marker = 's'  # Square for fouls
                    color = 'yellow'
                elif event_type == 'Substitution':
                    marker = 'D'  # Diamond for substitutions
                    color = 'green'
                elif event_type == 'Tactical Shift':
                    marker = 'P'  # Plus for tactical shifts
                    color = 'purple'

                # Plot event
                ax.scatter(x, y, s=size, c=color, marker=marker,
                          edgecolors='black', linewidth=2, zorder=10)

                # Add label
                ax.text(x + 2, y, f"{event_type}",
                       fontsize=9, bbox=dict(facecolor='white', alpha=0.8,
                                             edgecolor='black', boxstyle='round,pad=0.3'))

            plt.title(f"Match Animation - {minute}'{second:02d} - {team_name} - {event_type}",
                      fontsize=12, fontweight='bold')
            plt.tight_layout()
            st.pyplot(fig)

        with col2:
            st.subheader("Current Event Details")
            st.markdown(f"""
            **Event Type:** {event_type}
            **Team:** {team_name}
            **Player:** {player_name}
            **Time:** Minute {minute}, Second {second}
            """)

            # Show event-specific details
            if event_type == 'Shot':
                st.markdown(f"""
                - **Outcome:** {event.get('shot_outcome', 'N/A')}
                - **xG:** {event.get('xg', 0):.2f}
                - **Technique:** {event.get('technique', 'N/A')}
                - **Body Part:** {event.get('body_part', 'N/A')}
                """)
                if event.get('location') and len(event.get('location', [0, 0, 0])) >= 3:
                    st.write(f"- **Distance:** {event.get('location')[0]}m from goal")

            elif event_type == 'Foul Committed':
                st.write(f"- **Card:** {event.get('card', 'N/A')}")

            elif event_type == 'Substitution':
                st.write(f"Player substitution event")

            elif event_type == 'Tactical Shift':
                formation = event.get('formation')
                if formation:
                    st.write(f"New formation: {formation}")

            # Show all events list with current highlighted
            st.subheader("Events List")
            for idx in range(max(0, current_idx - 5), min(total_events, current_idx + 6)):
                ev = display_events.iloc[idx]
                ev_min = ev.get('minute', 0)
                ev_type = ev.get('type_name', '')
                ev_team = ev.get('team_name', '')

                bg_color = "#90EE90" if idx == current_idx else "transparent"

                st.markdown(f"""
                <div style="background-color: {bg_color}; padding: 8px; border-radius: 5px;
                            margin-bottom: 4px; border-left: 3px solid {'red' if idx == current_idx else 'gray'};">
                    <b>{ev_min}'</b> {ev_type} - {ev_team}
                </div>
                """, unsafe_allow_html=True)

# Main app layout
def main():
    # Sidebar with match selection
    display_match_sidebar()

    if st.session_state.selected_match and st.session_state.events_df is not None:
        st.toast("Match data loaded successfully!", icon="✅")

        try:
            # Statistics overview
            display_match_statistics()
        except Exception as e:
            st.error(f"Error displaying statistics: {str(e)}")

        st.divider()

        try:
            # Pitch visualization
            display_pitch_visualization()
        except Exception as e:
            st.error(f"Error displaying pitch visualization: {str(e)}")

        st.divider()

        try:
            # Event timeline
            display_event_timeline(st.session_state.events_df)
        except Exception as e:
            st.error(f"Error displaying event timeline: {str(e)}")

        st.divider()

        try:
            # Formations
            display_formations()
        except Exception as e:
            st.error(f"Error displaying formations: {str(e)}")

        st.divider()

        try:
            # Pass network
            display_pass_network()
        except Exception as e:
            st.error(f"Error displaying pass network: {str(e)}")

        st.divider()

        try:
            # Heatmaps
            display_heatmaps()
        except Exception as e:
            st.error(f"Error displaying heatmaps: {str(e)}")

        st.divider()

        try:
            # Match animation
            display_match_animation()
        except Exception as e:
            st.error(f"Error displaying match animation: {str(e)}")

    else:
        st.info("👈 Use the sidebar to select a competition and match")
        st.info("Once loaded, you'll be able to:")
        st.write("- View match statistics and xG data")
        st.write("- Explore shot maps with expected goals")
        st.write("- Browse the event timeline minute by minute")
        st.write("- See team formations and player lineups")
        st.write("- Analyze passing patterns with network diagrams")
        st.write("- View heatmaps of shots, passes, and all events")
        st.write("- Watch frame-by-frame match animation")

# Run the app
if __name__ == "__main__":
    main()
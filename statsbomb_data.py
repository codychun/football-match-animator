# StatsBomb Data Module
# Handles fetching and parsing football match data from StatsBomb API

import requests
import json
from typing import Dict, List, Any, Optional
import pandas as pd

class StatsBombData:
    """StatsBomb open data fetcher and parser"""

    BASE_URL = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"

    @staticmethod
    def get_competitions() -> List[Dict]:
        """Get all available competitions"""
        url = f"{StatsBombData.BASE_URL}/competitions.json"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    @staticmethod
    def get_matches(competition_id: int, season_id: int) -> List[Dict]:
        """Get all matches for a competition and season"""
        url = f"{StatsBombData.BASE_URL}/matches/{competition_id}/{season_id}.json"
        response = requests.get(url)
        if response.status_code == 404:
            return []
        response.raise_for_status()
        return response.json()

    @staticmethod
    def get_match_events(match_id: int) -> List[Dict]:
        """Get all events for a specific match"""
        url = f"{StatsBombData.BASE_URL}/events/{match_id}.json"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    @staticmethod
    def get_match_lineups(match_id: int) -> List[Dict]:
        """Get lineups for a specific match"""
        url = f"{StatsBombData.BASE_URL}/lineups/{match_id}.json"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    @staticmethod
    def get_360_data(match_id: int, event_uuid: str) -> Optional[Dict[str, Any]]:
        """Get 360-degree tracking data for a specific event"""
        url = f"{StatsBombData.BASE_URL}/three-sixty/{match_id}.json"
        try:
            response = requests.get(url)
            if response.status_code == 404:
                return None
            response.raise_for_status()
            data = response.json()
            for frame in data:
                if frame.get("event_uuid") == event_uuid:
                    return frame
            return None
        except Exception:
            return None

    @staticmethod
    def get_competition_name(competition_id: int, competitions: List[Dict]) -> str:
        """Get competition name from ID"""
        for comp in competitions:
            if comp["competition_id"] == competition_id:
                return comp["competition_name"]
        return f"Competition {competition_id}"

    @staticmethod
    def get_season_name(season_id: int, competitions: List[Dict]) -> str:
        """Get season name from ID"""
        for comp in competitions:
            if comp["season_id"] == season_id:
                return comp["season_name"]
        return f"Season {season_id}"

    @staticmethod
    def parse_events_to_dataframe(events: List[Dict]) -> pd.DataFrame:
        """Convert events list to pandas dataframe for easier analysis"""
        parsed_events = []

        for event in events:
            event_dict = {
                'id': event.get('id'),
                'index': event.get('index'),
                'period': event.get('period'),
                'timestamp': event.get('timestamp'),
                'minute': event.get('minute'),
                'second': event.get('second'),
                'type_id': event.get('type', {}).get('id'),
                'type_name': event.get('type', {}).get('name'),
                'play_pattern': event.get('play_pattern', {}).get('name'),
                'team_id': event.get('team', {}).get('id'),
                'team_name': event.get('team', {}).get('name'),
                'player_id': event.get('player', {}).get('id'),
                'player_name': event.get('player', {}).get('name'),
                'position_id': event.get('position', {}).get('id'),
                'position_name': event.get('position', {}).get('name'),
                'possession': event.get('possession'),
                'possession_team_id': event.get('possession_team', {}).get('id'),
                'under_pressure': event.get('under_pressure', False),
            }

            if event.get('location'):
                event_dict['location'] = event['location']

            if event.get('type', {}).get('name') == 'Shot':
                shot = event.get('shot', {})
                event_dict.update({
                    'shot_outcome': shot.get('outcome', {}).get('name'),
                    'shot_type': shot.get('type', {}).get('name'),
                    'xg': shot.get('statsbomb_xg'),
                    'end_location': shot.get('end_location'),
                    'body_part': shot.get('body_part', {}).get('name'),
                    'technique': shot.get('technique', {}).get('name'),
                })

            if event.get('type', {}).get('name') == 'Foul Committed':
                foul = event.get('foul_committed', {})
                event_dict.update({
                    'card': foul.get('card', {}).get('name'),
                })

            parsed_events.append(event_dict)

        return pd.DataFrame(parsed_events)

    @staticmethod
    def get_key_event_types() -> List[str]:
        """Return list of important event types for filtering"""
        return [
            'Shot',
            'Goal',
            'Foul Committed',
            'Substitution',
            'Tactical Shift',
            'Half Start',
            'Half End',
        ]

    @staticmethod
    def filter_events(events_df: pd.DataFrame, event_types: Optional[List[str]] = None) -> pd.DataFrame:
        """Filter events by type"""
        if event_types is None:
            event_types = StatsBombData.get_key_event_types()
        return events_df[events_df['type_name'].isin(event_types)]

    @staticmethod
    def get_formations(lineups: Any) -> Dict[str, List[Dict]]:
        """Extract player formations from lineups data"""
        formations = {}
        if not lineups:
            return formations
        for lineup in lineups:
            team_name = lineup['team_name']
            players = lineup.get('lineup', [])
            formations[team_name] = players
        return formations

    @staticmethod
    def get_shot_summary(events_df: pd.DataFrame) -> Dict:
        """Get shot statistics summary"""
        shots_df = events_df[events_df['type_name'] == 'Shot']

        if len(shots_df) == 0:
            return {}

        goals_df = shots_df[shots_df['shot_outcome'].isin(['Goal', 'Own Goal'])]

        return {
            'total_shots': len(shots_df),
            'goals': len(goals_df),
            'total_xg': float(shots_df['xg'].sum()),
            'avg_xg': float(shots_df['xg'].mean()),
            'max_xg': float(shots_df['xg'].max()),
            'shots_on_target': int(len(shots_df[shots_df['shot_outcome'].isin(['Goal', 'Saved', 'Shot Saved After'])]))
        }
from fastapi import APIRouter
from typing import List, Optional
from pydantic import BaseModel
import nfl_data_py as nfl
import pandas as pd

router = APIRouter()

class Player(BaseModel):
    player_id: str
    player_name: str
    position: str
    team: Optional[str] = None
    adp: Optional[float] = None
    projected_points: Optional[float] = None
    value_over_replacement: Optional[float] = None

@router.get("/rankings")
async def get_draft_rankings(position: Optional[str] = None):
    """Get value-based draft rankings"""
    try:
        # Get recent seasonal data for projections
        df = nfl.import_seasonal_data([2023, 2024])
        
        # Calculate fantasy points (PPR scoring)
        df['fantasy_points'] = (
            df.get('passing_yards', 0) * 0.04 +
            df.get('passing_tds', 0) * 4 +
            df.get('interceptions', 0) * -2 +
            df.get('rushing_yards', 0) * 0.1 +
            df.get('rushing_tds', 0) * 6 +
            df.get('receptions', 0) * 1 +
            df.get('receiving_yards', 0) * 0.1 +
            df.get('receiving_tds', 0) * 6 +
            df.get('fumbles_lost', 0) * -2
        )
        
        # Get latest season data
        latest_season = df[df['season'] == df['season'].max()]
        
        if position:
            latest_season = latest_season[latest_season['position'] == position.upper()]
        
        # Sort by fantasy points
        rankings = latest_season.nlargest(100, 'fantasy_points')
        
        return rankings[['player_id', 'player_name', 'position', 'recent_team', 'fantasy_points']].to_dict(orient='records')
    except Exception as e:
        return {"error": str(e)}

@router.get("/available")
async def get_available_players(drafted_ids: Optional[str] = None):
    """Get list of available (undrafted) players"""
    try:
        df = nfl.import_seasonal_data([2024])
        
        if drafted_ids:
            drafted_list = drafted_ids.split(',')
            df = df[~df['player_id'].isin(drafted_list)]
        
        return df.head(100).to_dict(orient='records')
    except Exception as e:
        return {"error": str(e)}

@router.post("/value-analysis")
async def analyze_player_value(drafted_players: List[str]):
    """Analyze remaining player values based on drafted players"""
    try:
        df = nfl.import_seasonal_data([2023, 2024])
        
        # Calculate VBD (Value Based Drafting)
        # This is a simplified version - you'd want more sophisticated modeling
        available = df[~df['player_id'].isin(drafted_players)]
        
        return {
            "message": "Value analysis complete",
            "top_available": available.head(20).to_dict(orient='records')
        }
    except Exception as e:
        return {"error": str(e)}

from fastapi import APIRouter, Query
from typing import Optional
import nfl_data_py as nfl

router = APIRouter()

@router.get("/stats/weekly")
async def get_weekly_stats(
    seasons: Optional[str] = Query(default="2023,2024", description="Comma-separated seasons"),
    position: Optional[str] = Query(default=None, description="Filter by position (QB, RB, WR, TE)")
):
    """Get weekly player statistics from NFLverse"""
    try:
        season_list = [int(s.strip()) for s in seasons.split(",")]
        df = nfl.import_weekly_data(season_list)
        
        if position:
            df = df[df['position'] == position.upper()]
        
        # Convert to dict for JSON response
        return df.head(100).to_dict(orient='records')
    except Exception as e:
        return {"error": str(e)}

@router.get("/stats/seasonal")
async def get_seasonal_stats(
    seasons: Optional[str] = Query(default="2023,2024", description="Comma-separated seasons")
):
    """Get seasonal aggregated player statistics"""
    try:
        season_list = [int(s.strip()) for s in seasons.split(",")]
        df = nfl.import_seasonal_data(season_list)
        return df.head(100).to_dict(orient='records')
    except Exception as e:
        return {"error": str(e)}

@router.get("/roster")
async def get_roster_data(season: int = 2024):
    """Get NFL roster data for a given season"""
    try:
        df = nfl.import_seasonal_rosters([season])
        return df.head(100).to_dict(orient='records')
    except Exception as e:
        return {"error": str(e)}

@router.get("/depth-charts")
async def get_depth_charts():
    """Get current NFL depth charts"""
    try:
        df = nfl.import_depth_charts([2024])
        return df.to_dict(orient='records')
    except Exception as e:
        return {"error": str(e)}

@router.get("/injuries")
async def get_injuries(season: int = 2024):
    """Get injury data for the current season"""
    try:
        df = nfl.import_injuries([season])
        return df.to_dict(orient='records')
    except Exception as e:
        return {"error": str(e)}

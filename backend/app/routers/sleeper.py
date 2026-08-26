from fastapi import APIRouter, HTTPException
import httpx

router = APIRouter()

SLEEPER_API_BASE = "https://api.sleeper.app/v1"

@router.get("/user/{username}")
async def get_user(username: str):
    """Get Sleeper user by username"""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SLEEPER_API_BASE}/user/{username}")
        if response.status_code == 404:
            raise HTTPException(status_code=404, detail="User not found")
        return response.json()

@router.get("/user/{user_id}/leagues/{sport}/{season}")
async def get_user_leagues(user_id: str, sport: str = "nfl", season: int = 2024):
    """Get all leagues for a user in a given season"""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SLEEPER_API_BASE}/user/{user_id}/leagues/{sport}/{season}")
        return response.json()

@router.get("/league/{league_id}")
async def get_league(league_id: str):
    """Get league details"""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SLEEPER_API_BASE}/league/{league_id}")
        if response.status_code == 404:
            raise HTTPException(status_code=404, detail="League not found")
        return response.json()

@router.get("/league/{league_id}/rosters")
async def get_league_rosters(league_id: str):
    """Get all rosters in a league"""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SLEEPER_API_BASE}/league/{league_id}/rosters")
        return response.json()

@router.get("/league/{league_id}/users")
async def get_league_users(league_id: str):
    """Get all users in a league"""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SLEEPER_API_BASE}/league/{league_id}/users")
        return response.json()

@router.get("/league/{league_id}/matchups/{week}")
async def get_matchups(league_id: str, week: int):
    """Get matchups for a specific week"""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SLEEPER_API_BASE}/league/{league_id}/matchups/{week}")
        return response.json()

@router.get("/league/{league_id}/transactions/{round}")
async def get_transactions(league_id: str, round: int):
    """Get transactions for a specific round/week"""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SLEEPER_API_BASE}/league/{league_id}/transactions/{round}")
        return response.json()

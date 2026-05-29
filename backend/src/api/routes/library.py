"""
Library API routes - Manage music tracks.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.database.db_manager import get_db
from src.database.models import Track
from pydantic import BaseModel
from typing import List
from datetime import datetime

router = APIRouter(prefix="/api/library", tags=["library"])


# Pydantic models for request/response
class TrackCreate(BaseModel):
    """Schema for creating a track."""
    title: str
    artist: str
    album: str = None
    duration: int = None
    youtube_id: str


class TrackResponse(BaseModel):
    """Schema for track response."""
    id: int
    title: str
    artist: str
    album: str = None
    duration: int = None
    youtube_id: str
    created_at: datetime
    
    class Config:
        from_attributes = True


@router.post("/tracks", response_model=TrackResponse)
def create_track(track: TrackCreate, db: Session = Depends(get_db)):
    """
    Create a new track in the database.
    """
    # Check if track already exists
    existing = db.query(Track).filter(Track.youtube_id == track.youtube_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Track already exists")
    
    # Create new track
    db_track = Track(
        title=track.title,
        artist=track.artist,
        album=track.album,
        duration=track.duration,
        youtube_id=track.youtube_id
    )
    
    db.add(db_track)
    db.commit()
    db.refresh(db_track)
    
    return db_track


@router.get("/tracks", response_model=List[TrackResponse])
def get_tracks(db: Session = Depends(get_db)):
    """
    Get all tracks from the database.
    
    Test with:
    GET http://localhost:8000/api/library/tracks
    """
    tracks = db.query(Track).all()
    return tracks


@router.get("/tracks/{track_id}", response_model=TrackResponse)
def get_track(track_id: int, db: Session = Depends(get_db)):
    """Get a single track by ID."""
    track = db.query(Track).filter(Track.id == track_id).first()
    if not track:
        raise HTTPException(status_code=404, detail="Track not found")
    return track

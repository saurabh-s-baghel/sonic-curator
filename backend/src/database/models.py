"""
Database models for the application.
Defines the structure of SQLite being used for caching and storing user data.
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Boolean, ForeignKey, JSON
from sqlalchemy.ext.declarative import declarative_base                             # Base class for SQLAlchemy models
from sqlalchemy.orm import relationship                                             # Used for defining relationships between tables
from datetime import datetime

Base = declarative_base()  # Base class for all models  

class Track(Base):
    """ Represents a music track in the database. """
    __tablename__ = 'tracks'
    
    id = Column(Integer, primary_key=True, index=True)                  # Unique identifier for each track

    # Basic info
    title = Column(String, nullable=False)                          # Track title
    artist = Column(String, nullable=False)                         # Artist name
    album = Column(String, nullable=True)                           # Album name (optional)
    duration = Column(Integer, nullable=True)                       # Duration in seconds (optional)
    genre = Column(String, nullable=True)                           # Genre (optional)

    # External Ids
    youtube_id = Column(String, unique=True, nullable=False)        # YouTube Music ID
    spotify_id = Column(String, unique=True, nullable=True)         # Spotify ID (optional)
    genius_id = Column(String, unique=True, nullable=True)          # Genius ID (optional)

    # Lyrics
    lyrics = Column(Text)                            # Full song lyrics
    
    # Spotify audio features
    tempo = Column(Float)                            # Beats per minute
    energy = Column(Float)                           # 0.0 to 1.0
    danceability = Column(Float)                     # 0.0 to 1.0
    valence = Column(Float)                          # Happiness (0.0 to 1.0)
    acousticness = Column(Float)                     # 0.0 to 1.0
    instrumentalness = Column(Float)                 # 0.0 to 1.0
    
    # Metadata
    enriched_at = Column(DateTime)                   # When we added Spotify data
    created_at = Column(DateTime, default=datetime.utcnow)  # When the track was added to our database

    tags = relationship("TrackTag", back_populates="track")  # Relationship to tags


class Tag(Base):
    """ Represents a tag in the database, such as genre, mood, vibe, theme etc. """
    __tablename__ = 'tags'
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Tag info
    name = Column(String, unique=True, nullable=False)  # e.g., "late-night"
    category = Column(String, nullable=False)           # genre/mood/vibe/theme
    color = Column(String)                              # Hex color for UI
    
    # Source tracking
    is_system = Column(Boolean, default=False)          # Auto-generated vs user-created
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    tracks = relationship("TrackTag", back_populates="tag")

class TrackTag(Base):
    """ Association table for many-to-many relationship between tracks and tags. """
    __tablename__ = 'track_tags'
    
    id = Column(Integer, primary_key=True, index=True)

    # Foreign keys (links to other tables)
    track_id = Column(Integer, ForeignKey("tracks.id"), nullable=False)
    tag_id = Column(Integer, ForeignKey("tags.id"), nullable=False)
    
    # Metadata about the tag
    confidence = Column(Float, default=1.0)             # How sure we are (0.0-1.0)
    source = Column(String, nullable=False)             # spotify/groq/manual
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    track = relationship("Track", back_populates="tags")
    tag = relationship("Tag", back_populates="tracks")

class Playlist(Base):
    """ Represents a playlist in the database. """
    __tablename__ = 'playlists'
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Playlist info
    name = Column(String, nullable=False)
    description = Column(Text)
    
    # Rules (stored as JSON)
    rule_query = Column(JSON, nullable=False)           # {"tags": ["late-night", "driving"]}
    
    # YouTube Music sync
    yt_music_id = Column(String, unique=True)           # Playlist ID on YT Music
    last_synced = Column(DateTime)                      # When we last synced
    auto_sync = Column(Boolean, default=False)          # Auto-sync on changes?
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    
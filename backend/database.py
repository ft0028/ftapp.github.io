import aiosqlite
import json
from datetime import datetime

DATABASE_PATH = "media_manager.db"

async def init_db():
    """Initialize database with required tables"""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        # Movies table
        await db.execute("""
            CREATE TABLE IF NOT EXISTS movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tmdb_id TEXT UNIQUE,
                title TEXT NOT NULL,
                description TEXT,
                poster_url TEXT,
                backdrop_url TEXT,
                release_date TEXT,
                genres TEXT,
                rating REAL,
                runtime INTEGER,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Series table
        await db.execute("""
            CREATE TABLE IF NOT EXISTS series (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tmdb_id TEXT UNIQUE,
                title TEXT NOT NULL,
                description TEXT,
                poster_url TEXT,
                backdrop_url TEXT,
                release_date TEXT,
                genres TEXT,
                rating REAL,
                total_seasons INTEGER DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Seasons table
        await db.execute("""
            CREATE TABLE IF NOT EXISTS seasons (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                series_id INTEGER NOT NULL,
                season_number INTEGER NOT NULL,
                title TEXT,
                description TEXT,
                poster_url TEXT,
                episode_count INTEGER DEFAULT 0,
                air_date TEXT,
                FOREIGN KEY (series_id) REFERENCES series(id) ON DELETE CASCADE,
                UNIQUE(series_id, season_number)
            )
        """)
        
        # Episodes table
        await db.execute("""
            CREATE TABLE IF NOT EXISTS episodes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                season_id INTEGER NOT NULL,
                episode_number INTEGER NOT NULL,
                title TEXT NOT NULL,
                description TEXT,
                still_url TEXT,
                duration INTEGER,
                air_date TEXT,
                FOREIGN KEY (season_id) REFERENCES seasons(id) ON DELETE CASCADE,
                UNIQUE(season_id, episode_number)
            )
        """)
        
        # Watch links table
        await db.execute("""
            CREATE TABLE IF NOT EXISTS watch_links (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content_id INTEGER NOT NULL,
                content_type TEXT NOT NULL,
                platform_name TEXT NOT NULL,
                url TEXT NOT NULL,
                quality TEXT,
                language TEXT DEFAULT 'en',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                CHECK(content_type IN ('movie', 'episode'))
            )
        """)
        
        await db.commit()

async def get_db():
    """Get database connection"""
    db = await aiosqlite.connect(DATABASE_PATH)
    db.row_factory = aiosqlite.Row
    return db

import aiohttp
import os

TMDB_API_KEY = os.getenv('TMDB_API_KEY', 'YOUR_TMDB_API_KEY')
TMDB_BASE_URL = 'https://api.themoviedb.org/3'
TMDB_IMAGE_BASE = 'https://image.tmdb.org/t/p/w500'

class TMDBService:
    def __init__(self):
        self.api_key = TMDB_API_KEY
        self.session = None
    
    async def init_session(self):
        if not self.session:
            self.session = aiohttp.ClientSession()
    
    async def close_session(self):
        if self.session:
            await self.session.close()
    
    async def fetch_movie(self, tmdb_id):
        """Fetch movie metadata from TMDB"""
        await self.init_session()
        
        url = f"{TMDB_BASE_URL}/movie/{tmdb_id}"
        params = {'api_key': self.api_key}
        
        try:
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    return self._format_movie_data(data)
                else:
                    return None
        except Exception as e:
            print(f"Error fetching movie: {e}")
            return None
    
    async def fetch_series(self, tmdb_id):
        """Fetch TV series metadata from TMDB"""
        await self.init_session()
        
        url = f"{TMDB_BASE_URL}/tv/{tmdb_id}"
        params = {'api_key': self.api_key}
        
        try:
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    return self._format_series_data(data)
                else:
                    return None
        except Exception as e:
            print(f"Error fetching series: {e}")
            return None
    
    async def fetch_season(self, tmdb_id, season_number):
        """Fetch season details from TMDB"""
        await self.init_session()
        
        url = f"{TMDB_BASE_URL}/tv/{tmdb_id}/season/{season_number}"
        params = {'api_key': self.api_key}
        
        try:
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    return self._format_season_data(data)
                else:
                    return None
        except Exception as e:
            print(f"Error fetching season: {e}")
            return None
    
    def _format_movie_data(self, data):
        """Format TMDB movie data for database"""
        return {
            'tmdb_id': str(data.get('id')),
            'title': data.get('title', ''),
            'description': data.get('overview', ''),
            'poster_url': f"{TMDB_IMAGE_BASE}{data.get('poster_path')}" if data.get('poster_path') else None,
            'backdrop_url': f"{TMDB_IMAGE_BASE}{data.get('backdrop_path')}" if data.get('backdrop_path') else None,
            'release_date': data.get('release_date', ''),
            'genres': ','.join([g['name'] for g in data.get('genres', [])]),
            'rating': data.get('vote_average', 0),
            'runtime': data.get('runtime', 0)
        }
    
    def _format_series_data(self, data):
        """Format TMDB series data for database"""
        return {
            'tmdb_id': str(data.get('id')),
            'title': data.get('name', ''),
            'description': data.get('overview', ''),
            'poster_url': f"{TMDB_IMAGE_BASE}{data.get('poster_path')}" if data.get('poster_path') else None,
            'backdrop_url': f"{TMDB_IMAGE_BASE}{data.get('backdrop_path')}" if data.get('backdrop_path') else None,
            'release_date': data.get('first_air_date', ''),
            'genres': ','.join([g['name'] for g in data.get('genres', [])]),
            'rating': data.get('vote_average', 0),
            'total_seasons': data.get('number_of_seasons', 0)
        }
    
    def _format_season_data(self, data):
        """Format TMDB season data"""
        episodes = []
        for ep in data.get('episodes', []):
            episodes.append({
                'episode_number': ep.get('episode_number'),
                'title': ep.get('name', ''),
                'description': ep.get('overview', ''),
                'still_url': f"{TMDB_IMAGE_BASE}{ep.get('still_path')}" if ep.get('still_path') else None,
                'duration': ep.get('runtime', 0),
                'air_date': ep.get('air_date', '')
            })
        
        return {
            'season_number': data.get('season_number'),
            'title': data.get('name', ''),
            'description': data.get('overview', ''),
            'poster_url': f"{TMDB_IMAGE_BASE}{data.get('poster_path')}" if data.get('poster_path') else None,
            'episode_count': len(episodes),
            'air_date': data.get('air_date', ''),
            'episodes': episodes
        }

tmdb_service = TMDBService()

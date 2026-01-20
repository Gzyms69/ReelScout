"""
ReelScout Configuration Settings
Phase 1: Basic configuration - DO NOT add API keys here
"""

# TikTok Scraping Settings
TIKTOK_DELAY_SECONDS = 3.0  # Minimum delay between requests
TIKTOK_MAX_VIDEOS_PER_HASHTAG = 100  # Maximum videos to scrape per hashtag
TIKTOK_HEADLESS = True  # Run browser in headless mode (no UI)
TIKTOK_TIMEOUT = 30000  # Page load timeout in milliseconds

# Cache Settings
CACHE_TTL_HOURS = 24  # Hours to cache data before re-scraping
CACHE_ENABLED = True  # Enable/disable caching

# Database Settings
DATABASE_PATH = "data/reelscout.db"  # SQLite database file path

# Analysis Settings
TREND_WINDOW_DAYS = 7  # Days to analyze for trend velocity
ENGAGEMENT_WEIGHT = 0.4  # Weight for engagement rate in opportunity score
VELOCITY_WEIGHT = 0.3  # Weight for trend velocity in opportunity score
SATURATION_WEIGHT = 0.3  # Weight for creator saturation in opportunity score

# Test Hashtags (all 7 as chosen)
TEST_HASHTAGS = [
    "cooking",        # large, established
    "minicooking",    # medium, specific niche
    "3dprinting",     # smaller, technical
    "booktok",        # large, segmented
    "urbanexploration", # medium, visual
    "terrarium",      # small, hobby
    "slowmotion"      # medium, technique-based
]

# Platform URLs (for reference)
PLATFORM_URLS = {
    "tiktok": "https://www.tiktok.com/tag/",
    "instagram": "https://www.instagram.com/explore/tags/",
    "youtube": "https://www.youtube.com/hashtag/"
}

# Rate Limiting
RATE_LIMIT_REQUESTS_PER_MINUTE = 30  # Max 30 requests per minute
RATE_LIMIT_BACKOFF_FACTOR = 1.5  # Exponential backoff factor on failure

# Logging
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR
LOG_FILE = "reelscout.log"

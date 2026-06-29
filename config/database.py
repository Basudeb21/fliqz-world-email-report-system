# config/database.py

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class DatabaseConfig:
    """Database configuration settings"""
    
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_NAME = os.getenv('DB_NAME')
    DB_USER = os.getenv('DB_USER')
    DB_PASSWORD = os.getenv('DB_PASSWORD')
    
    # Connection pool settings (optional)
    POOL_SIZE = 5
    POOL_NAME = 'moderation_pool'
    
    @classmethod
    def get_connection_params(cls):
        """Returns database connection parameters"""
        return {
            'host': cls.DB_HOST,
            'database': cls.DB_NAME,
            'user': cls.DB_USER,
            'password': cls.DB_PASSWORD,
            'pool_size': cls.POOL_SIZE,
            'pool_name': cls.POOL_NAME
        }
    
    @classmethod
    def validate_config(cls):
        """Validate that all required config values are set"""
        required = [cls.DB_NAME, cls.DB_USER, cls.DB_PASSWORD]
        missing = [name for name, value in zip(
            ['DB_NAME', 'DB_USER', 'DB_PASSWORD'], 
            required
        ) if not value]
        
        if missing:
            raise ValueError(f"Missing database configuration: {', '.join(missing)}")
        
        return True
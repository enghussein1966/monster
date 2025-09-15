#!/usr/bin/env python3
"""
Unified Configuration for Medical AI System
Manages all settings across the integrated system
"""

import os
from typing import Dict, Any, Optional
from dataclasses import dataclass
import json

@dataclass
class DatabaseConfig:
    """Database configuration"""
    type: str = 'sqlite'  # 'sqlite' or 'postgresql'
    url: str = 'medical_ai.db'
    host: str = 'localhost'
    port: int = 5432
    name: str = 'medical_ai'
    user: str = 'postgres'
    password: str = 'password'
    
    def __post_init__(self):
        if self.type == 'postgresql':
            self.url = f"postgresql://{self.user}:{self.password}@{self.host}:{self.port}/{self.name}"

@dataclass
class RedisConfig:
    """Redis configuration"""
    host: str = 'localhost'
    port: int = 6379
    password: Optional[str] = None
    db: int = 0

@dataclass
class APIConfig:
    """API configuration"""
    secret_key: str = 'your-secret-key-here'
    jwt_expiration: int = 3600  # 1 hour
    cors_origins: list = None
    
    def __post_init__(self):
        if self.cors_origins is None:
            self.cors_origins = [
                "http://localhost:3000",
                "http://localhost:5173",
                "http://127.0.0.1:3000",
                "http://127.0.0.1:5173"
            ]

@dataclass
class ServiceConfig:
    """Service URLs configuration"""
    frontend_url: str = 'http://localhost:3000'
    api_gateway_url: str = 'http://localhost:8080'
    ml_models_url: str = 'http://localhost:5001'
    flask_backend_url: str = 'http://localhost:5000'
    fastapi_clinical_url: str = 'http://localhost:8000'

@dataclass
class MLConfig:
    """Machine Learning configuration"""
    model_path: str = 'models/'
    default_model: str = 'logistic_regression'
    available_models: list = None
    feature_names: list = None
    
    def __post_init__(self):
        if self.available_models is None:
            self.available_models = ['logistic_regression', 'random_forest', 'gradient_boosting']
        if self.feature_names is None:
            self.feature_names = [
                'age', 'glucose', 'bmi', 'blood_pressure', 
                'smoking', 'family_history', 'gender', 'exercise_frequency'
            ]

@dataclass
class LoggingConfig:
    """Logging configuration"""
    level: str = 'INFO'
    format: str = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    file: str = 'logs/medical_ai.log'
    max_size: int = 10 * 1024 * 1024  # 10MB
    backup_count: int = 5

class Config:
    """Main configuration class"""
    
    def __init__(self):
        self.database = DatabaseConfig()
        self.redis = RedisConfig()
        self.api = APIConfig()
        self.services = ServiceConfig()
        self.ml = MLConfig()
        self.logging = LoggingConfig()
        
        # Load from environment variables
        self._load_from_env()
        
    def _load_from_env(self):
        """Load configuration from environment variables"""
        
        # Database
        self.database.type = os.getenv('DB_TYPE', self.database.type)
        self.database.host = os.getenv('DB_HOST', self.database.host)
        self.database.port = int(os.getenv('DB_PORT', self.database.port))
        self.database.name = os.getenv('DB_NAME', self.database.name)
        self.database.user = os.getenv('DB_USER', self.database.user)
        self.database.password = os.getenv('DB_PASSWORD', self.database.password)
        
        # Redis
        self.redis.host = os.getenv('REDIS_HOST', self.redis.host)
        self.redis.port = int(os.getenv('REDIS_PORT', self.redis.port))
        self.redis.password = os.getenv('REDIS_PASSWORD', self.redis.password)
        
        # API
        self.api.secret_key = os.getenv('SECRET_KEY', self.api.secret_key)
        self.api.jwt_expiration = int(os.getenv('JWT_EXPIRATION', self.api.jwt_expiration))
        
        # Services
        self.services.frontend_url = os.getenv('FRONTEND_URL', self.services.frontend_url)
        self.services.api_gateway_url = os.getenv('API_GATEWAY_URL', self.services.api_gateway_url)
        self.services.ml_models_url = os.getenv('ML_MODELS_URL', self.services.ml_models_url)
        self.services.flask_backend_url = os.getenv('FLASK_BACKEND_URL', self.services.flask_backend_url)
        self.services.fastapi_clinical_url = os.getenv('FASTAPI_CLINICAL_URL', self.services.fastapi_clinical_url)
        
        # ML
        self.ml.model_path = os.getenv('MODEL_PATH', self.ml.model_path)
        self.ml.default_model = os.getenv('DEFAULT_MODEL', self.ml.default_model)
        
        # Logging
        self.logging.level = os.getenv('LOG_LEVEL', self.logging.level)
        self.logging.file = os.getenv('LOG_FILE', self.logging.file)
        
        # Update database URL
        if self.database.type == 'postgresql':
            self.database.url = f"postgresql://{self.database.user}:{self.database.password}@{self.database.host}:{self.database.port}/{self.database.name}"
        else:
            self.database.url = os.getenv('DATABASE_URL', self.database.url)
            
    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary"""
        return {
            'database': {
                'type': self.database.type,
                'url': self.database.url,
                'host': self.database.host,
                'port': self.database.port,
                'name': self.database.name,
                'user': self.database.user
            },
            'redis': {
                'host': self.redis.host,
                'port': self.redis.port,
                'password': self.redis.password is not None
            },
            'api': {
                'secret_key': '***' if self.api.secret_key != 'your-secret-key-here' else 'default',
                'jwt_expiration': self.api.jwt_expiration,
                'cors_origins': self.api.cors_origins
            },
            'services': {
                'frontend_url': self.services.frontend_url,
                'api_gateway_url': self.services.api_gateway_url,
                'ml_models_url': self.services.ml_models_url,
                'flask_backend_url': self.services.flask_backend_url,
                'fastapi_clinical_url': self.services.fastapi_clinical_url
            },
            'ml': {
                'model_path': self.ml.model_path,
                'default_model': self.ml.default_model,
                'available_models': self.ml.available_models,
                'feature_names': self.ml.feature_names
            },
            'logging': {
                'level': self.logging.level,
                'file': self.logging.file
            }
        }
        
    def save_to_file(self, filepath: str):
        """Save configuration to file"""
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)
            
    def load_from_file(self, filepath: str):
        """Load configuration from file"""
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                config_data = json.load(f)
                self._update_from_dict(config_data)
                
    def _update_from_dict(self, config_data: Dict[str, Any]):
        """Update configuration from dictionary"""
        if 'database' in config_data:
            db_data = config_data['database']
            self.database.type = db_data.get('type', self.database.type)
            self.database.url = db_data.get('url', self.database.url)
            self.database.host = db_data.get('host', self.database.host)
            self.database.port = db_data.get('port', self.database.port)
            self.database.name = db_data.get('name', self.database.name)
            self.database.user = db_data.get('user', self.database.user)
            
        if 'redis' in config_data:
            redis_data = config_data['redis']
            self.redis.host = redis_data.get('host', self.redis.host)
            self.redis.port = redis_data.get('port', self.redis.port)
            
        if 'api' in config_data:
            api_data = config_data['api']
            self.api.jwt_expiration = api_data.get('jwt_expiration', self.api.jwt_expiration)
            self.api.cors_origins = api_data.get('cors_origins', self.api.cors_origins)
            
        if 'services' in config_data:
            services_data = config_data['services']
            self.services.frontend_url = services_data.get('frontend_url', self.services.frontend_url)
            self.services.api_gateway_url = services_data.get('api_gateway_url', self.services.api_gateway_url)
            self.services.ml_models_url = services_data.get('ml_models_url', self.services.ml_models_url)
            self.services.flask_backend_url = services_data.get('flask_backend_url', self.services.flask_backend_url)
            self.services.fastapi_clinical_url = services_data.get('fastapi_clinical_url', self.services.fastapi_clinical_url)
            
        if 'ml' in config_data:
            ml_data = config_data['ml']
            self.ml.model_path = ml_data.get('model_path', self.ml.model_path)
            self.ml.default_model = ml_data.get('default_model', self.ml.default_model)
            self.ml.available_models = ml_data.get('available_models', self.ml.available_models)
            self.ml.feature_names = ml_data.get('feature_names', self.ml.feature_names)
            
        if 'logging' in config_data:
            logging_data = config_data['logging']
            self.logging.level = logging_data.get('level', self.logging.level)
            self.logging.file = logging_data.get('file', self.logging.file)

# Global configuration instance
config = Config()

def get_config() -> Config:
    """Get global configuration instance"""
    return config

def init_config(config_file: str = None):
    """Initialize configuration"""
    global config
    
    if config_file and os.path.exists(config_file):
        config.load_from_file(config_file)
    else:
        # Create default config file
        default_config_file = 'config/medical_ai_config.json'
        config.save_to_file(default_config_file)
        
    return config 
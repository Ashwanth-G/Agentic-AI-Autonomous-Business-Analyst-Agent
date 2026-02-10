"""
Configuration file for Autonomous Business Analyst
Handles API keys, model settings, and system parameters
"""

import os
from typing import Dict, Any

class Config:
    """Central configuration class for the entire system"""
    
    # API Configuration
    # Set your API key in environment variable: OPENAI_API_KEY
    # or set it directly here (not recommended for production)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    
    # Model Configuration
    LLM_MODEL = "gpt-4"  # Can be changed to gpt-3.5-turbo, claude-3, etc.
    LLM_TEMPERATURE = 0.7
    LLM_MAX_TOKENS = 2000
    
    # File Paths
    DATA_DIR = "data"
    OUTPUT_DIR = "outputs"
    SALES_FILE = os.path.join(DATA_DIR, "sales.csv")
    COSTS_FILE = os.path.join(DATA_DIR, "costs.csv")
    PRODUCTS_FILE = os.path.join(DATA_DIR, "products.csv")
    
    # Business Parameters
    TARGET_PROFIT_MARGIN = 25.0  # Target profit margin in percentage
    MINIMUM_SALES_THRESHOLD = 100  # Minimum units to consider product viable
    
    # Agent Configuration
    AGENT_RETRY_ATTEMPTS = 3
    AGENT_TIMEOUT = 30  # seconds
    
    # Reporting Configuration
    GENERATE_CHARTS = True
    CHART_DPI = 300
    
    @classmethod
    def validate(cls) -> bool:
        """Validate configuration settings"""
        if not cls.OPENAI_API_KEY:
            print("⚠️  Warning: OPENAI_API_KEY not set. Using mock mode.")
            return False
        return True
    
    @classmethod
    def get_llm_config(cls) -> Dict[str, Any]:
        """Get LLM configuration as dictionary"""
        return {
            "model": cls.LLM_MODEL,
            "temperature": cls.LLM_TEMPERATURE,
            "max_tokens": cls.LLM_MAX_TOKENS,
            "api_key": cls.OPENAI_API_KEY
        }
    
    @classmethod
    def create_output_dir(cls):
        """Ensure output directory exists"""
        os.makedirs(cls.OUTPUT_DIR, exist_ok=True)

#!/usr/bin/env python3
"""
Configuration loader for Pentest Toolkit
"""

import json
import os
from pathlib import Path

def load_config(config_path=None):
    """Load configuration from file or return defaults"""
    
    # Default configuration
    default_config = {
        'general': {
            'verbose': False,
            'timeout': 10,
            'max_workers': 5,
            'output_dir': 'reports'
        },
        'http_desync': {
            'default_timeout': 10,
            'max_workers': 5,
            'save_reports': True,
            'report_format': 'json'
        },
        'scanner': {
            'default_timeout': 10,
            'max_concurrent': 10,
            'respect_robots': True,
            'user_agent': 'Pentest-Toolkit/1.0'
        },
        'server': {
            'default_port': 8080,
            'host': 'localhost',
            'debug': False
        }
    }
    
    # Try to load from specified path
    if config_path and os.path.exists(config_path):
        try:
            with open(config_path, 'r') as f:
                user_config = json.load(f)
                # Merge with defaults
                return merge_configs(default_config, user_config)
        except Exception as e:
            print(f"Warning: Could not load config from {config_path}: {e}")
    
    # Try to load from default location
    default_config_path = Path(__file__).parent.parent / 'config' / 'config.json'
    if default_config_path.exists():
        try:
            with open(default_config_path, 'r') as f:
                user_config = json.load(f)
                # Merge with defaults
                return merge_configs(default_config, user_config)
        except Exception as e:
            print(f"Warning: Could not load default config: {e}")
    
    return default_config

def merge_configs(default_config, user_config):
    """Merge user configuration with defaults"""
    merged = default_config.copy()
    
    def deep_merge(base, update):
        for key, value in update.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                deep_merge(base[key], value)
            else:
                base[key] = value
    
    deep_merge(merged, user_config)
    return merged

def save_config(config, config_path=None):
    """Save configuration to file"""
    if config_path is None:
        config_path = Path(__file__).parent.parent / 'config' / 'config.json'
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(config_path), exist_ok=True)
    
    try:
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving config: {e}")
        return False

def get_config_value(config, section, key, default=None):
    """Get a configuration value with fallback to default"""
    try:
        return config[section][key]
    except (KeyError, TypeError):
        return default

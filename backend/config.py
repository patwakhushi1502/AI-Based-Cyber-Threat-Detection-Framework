from pathlib import Path

# =====================================================
# PROJECT CONFIGURATION
# =====================================================

# Project Root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Backend Directory
BACKEND_DIR = PROJECT_ROOT / "backend"

# Model Directory
MODEL_DIR = BACKEND_DIR / "model"

# Logs Directory
LOG_DIR = BACKEND_DIR / "logs"

# Database Directory
DATABASE_DIR = PROJECT_ROOT / "database"

# Reports Directory
REPORT_DIR = PROJECT_ROOT / "reports"

# Upload Directory
UPLOAD_DIR = PROJECT_ROOT / "uploads"

# =====================================================
# MODEL CONFIGURATION
# =====================================================

MODEL_NAME = "cyber_threat_detection_model.pkl"

MODEL_PATH = MODEL_DIR / MODEL_NAME

# =====================================================
# DATABASE
# =====================================================

DATABASE_URL = "sqlite:///database/cyber_threat_detection.db"

# =====================================================
# API CONFIGURATION
# =====================================================

PROJECT_NAME = "AI-Based Cyber Threat Detection Framework"

API_VERSION = "2.0.0"

API_PREFIX = "/api/v1"

# =====================================================
# ML SETTINGS
# =====================================================

PREDICTION_THRESHOLD = 0.50

DEFAULT_BATCH_SIZE = 5000

# =====================================================
# LOGGING
# =====================================================

LOG_LEVEL = "INFO"

LOG_FILE = LOG_DIR / "application.log"

# =====================================================
# SECURITY
# =====================================================

MAX_UPLOAD_SIZE_MB = 200

ALLOWED_FILE_TYPES = [
    ".csv",
    ".pcap",
    ".pcapng"
]

# =====================================================
# FRONTEND
# =====================================================

FRONTEND_URL = "http://localhost:5173"

# =====================================================
# DIRECTORIES AUTO CREATION
# =====================================================

MODEL_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)
DATABASE_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
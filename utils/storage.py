import json
import os
from pathlib import Path
from datetime import datetime

STORAGE_DIR = Path.home() / ".visa_assistant"
DATA_FILE = STORAGE_DIR / "user_data.json"
FAVORITES_FILE = STORAGE_DIR / "favorites.json"
PROGRESS_FILE = STORAGE_DIR / "progress.json"
TRAVEL_PLANS_FILE = STORAGE_DIR / "travel_plans.json"

def ensure_storage_dir():
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)

def load_json(file_path, default=None):
    ensure_storage_dir()
    if default is None:
        default = {}
    if file_path.exists():
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return default
    return default

def save_json(file_path, data):
    ensure_storage_dir()
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except IOError:
        return False

def load_all_data():
    return {
        "favorites": load_favorites(),
        "progress": load_progress(),
        "travel_plans": load_travel_plans()
    }

def load_favorites():
    return load_json(FAVORITES_FILE, [])

def save_favorites(favorites):
    return save_json(FAVORITES_FILE, favorites)

def add_favorite(country_code, visa_type_code):
    favorites = load_favorites()
    entry = {"country": country_code, "visa_type": visa_type_code, "added_at": datetime.now().isoformat()}
    for fav in favorites:
        if fav["country"] == country_code and fav["visa_type"] == visa_type_code:
            return False
    favorites.append(entry)
    save_favorites(favorites)
    return True

def remove_favorite(country_code, visa_type_code):
    favorites = load_favorites()
    favorites = [f for f in favorites if not (f["country"] == country_code and f["visa_type"] == visa_type_code)]
    save_favorites(favorites)
    return True

def is_favorite(country_code, visa_type_code):
    favorites = load_favorites()
    for fav in favorites:
        if fav["country"] == country_code and fav["visa_type"] == visa_type_code:
            return True
    return False

def load_progress():
    return load_json(PROGRESS_FILE, {})

def save_progress(progress):
    return save_json(PROGRESS_FILE, progress)

def get_document_progress(country_code, visa_type_code):
    progress = load_progress()
    key = f"{country_code}:{visa_type_code}"
    return progress.get(key, {})

def update_document_progress(country_code, visa_type_code, doc_id, status):
    progress = load_progress()
    key = f"{country_code}:{visa_type_code}"
    if key not in progress:
        progress[key] = {}
    progress[key][doc_id] = {
        "status": status,
        "updated_at": datetime.now().isoformat()
    }
    save_progress(progress)
    return True

def load_travel_plans():
    return load_json(TRAVEL_PLANS_FILE, {})

def save_travel_plans(plans):
    return save_json(TRAVEL_PLANS_FILE, plans)

def save_travel_plan(plan_id, plan_data):
    plans = load_travel_plans()
    plans[plan_id] = {
        **plan_data,
        "created_at": datetime.now().isoformat()
    }
    save_travel_plans(plans)
    return True

def get_travel_plan(plan_id):
    plans = load_travel_plans()
    return plans.get(plan_id)

def generate_checklist(plan_id, country_code, visa_type_code, travel_info):
    from data.mock_data import get_visa_type_info
    
    visa_info = get_visa_type_info(country_code, visa_type_code)
    if not visa_info:
        return None
    
    checklist = {
        "plan_id": plan_id,
        "country": country_code,
        "visa_type": visa_type_code,
        "travel_info": travel_info,
        "documents": visa_info.get("required_documents", []),
        "timeline": visa_info.get("timeline", []),
        "costs": visa_info.get("costs", []),
        "risks": visa_info.get("risks", []),
        "generated_at": datetime.now().isoformat()
    }
    
    save_travel_plan(plan_id, checklist)
    return checklist
import json
from constants import SETTINGS_FILE


def load_settings():
    """从 settings.json 加载最高分和主题索引，文件不存在则返回默认值"""
    try:
        with open(SETTINGS_FILE, "r") as f:
            data = json.load(f)
            return data.get("highscore", 0), data.get("theme_index", 0)
    except (FileNotFoundError, json.JSONDecodeError):
        return 0, 0


def save_settings(highscore, theme_index):
    """保存最高分和主题索引到 settings.json"""
    with open(SETTINGS_FILE, "w") as f:
        json.dump({"highscore": highscore, "theme_index": theme_index}, f)

from datetime import datetime

def current_time() -> str:
    """
    Get current time.
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
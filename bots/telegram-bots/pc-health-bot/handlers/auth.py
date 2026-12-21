from functools import wraps
from config import ALLOWED_ID
from logger import logger

def authorized(func):
    
    @wraps(func)
    
    async def wrapper(update, context, *args, **kwargs):
    
        if not update.effective_chat or update.effective_chat.id != ALLOWED_ID:
            user_id = update.effective_user.id if update.effective_user else "Unknown"
            logger.warning(f"Denied access to {func.__name__} to user: {user_id}")
            return
        return await func(update, context, *args, **kwargs)
    
    return wrapper
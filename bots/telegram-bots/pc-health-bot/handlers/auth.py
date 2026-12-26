# Add principal libraries
from functools import wraps
from config import ALLOWED_ID
from logger import logger

# Decorator that only runs a handler in the allowed chat.
def authorized(func):

    # Keep the original handler's name for the logs
    @wraps(func)
    async def wrapper(update, context, *args, **kwargs):
        # Some updates have no chat, so check it exists before reading its id
        if not update.effective_chat or update.effective_chat.id != ALLOWED_ID:
            user_id = update.effective_user.id if update.effective_user else "Unknown"
            logger.warning(f"Denied access to {func.__name__} to user: {user_id}")
            return
        
        # Authorized: run the original handler
        return await func(update, context, *args, **kwargs)
    
    return wrapper
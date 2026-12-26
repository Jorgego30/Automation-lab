# Add principal libraries
from logger import logger

# Log any uncaught exception raised by a handler or job
async def error_handler(update, context):
    logger.error("Error handling update %s", update, exc_info=context.error)
    
from logger import logger

async def error_handler(update, context):
    logger.error("Error handling update %s", update, exc_info=context.error)
    
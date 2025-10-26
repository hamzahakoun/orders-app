import sys

from loguru import logger

logger.remove(0)
logger.add(sys.stderr, format="<green>{time}</green> | {level} | {message}")
logger.add("./logs/orders.log", format="<green>{time}</green> | {level} | {message}")
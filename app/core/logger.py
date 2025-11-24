import logging

logger = logging.getLogger('app_logger')
logger.setLevel(logging.INFO)

formatter = logging.Formatter(
    '%(asctime)s - %(levelname)s - %(name)s - %(message)s'
)

console = logging.StreamHandler()
console.setFormatter(formatter)
logger.addHandler(console)

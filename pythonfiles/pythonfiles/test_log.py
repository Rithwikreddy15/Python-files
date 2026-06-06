import logging


logging.basicConfig(level=logging.DEBUG)

logging.debug('this is debug message')
logging.info('this is error')
logging.info('critical error')
logging.error('this is error')
print(logging.WARNING)

import logging
logging.basicConfig(filename='mylog.log',level=logging.INFO,format='%(message)s,%(asctime)s')
logging.info("this is info message")
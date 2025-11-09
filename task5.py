import schedule
import time
from datetime import datetime


def job():
    h = datetime.now().hour % 12
    if h == 0:
        h = 12
    print('Ку' * h)


schedule.every().hour.at(':00').do(job)

if __name__ == '__main__':
    print('Scheduler started. Press Ctrl+C to stop.')
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print('Stopped')

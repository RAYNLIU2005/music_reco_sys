import os
import sys

from apscheduler.executors.pool import ProcessPoolExecutor
from apscheduler.schedulers.blocking import BlockingScheduler

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR))
sys.path.insert(0, os.path.join(BASE_DIR, "reco_sys"))

import setting.logging as lg
from scheduler.update import (
    update_ctr_feature,
    update_recall,
    update_song_profile,
    update_user_profile,
)


lg.create_logger()

executors = {
    "default": ProcessPoolExecutor(3),
}

scheduler = BlockingScheduler(executors=executors)
scheduler.add_job(update_song_profile, trigger="interval", hours=1)
scheduler.add_job(update_user_profile, trigger="interval", hours=2)
scheduler.add_job(update_recall, trigger="interval", hours=3)
scheduler.add_job(update_ctr_feature, trigger="interval", hours=4)


if __name__ == "__main__":
    scheduler.start()

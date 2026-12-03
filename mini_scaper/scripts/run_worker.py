import argparse
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scraper.db import create_run, finish_run
from scraper.worker import process_one


def main(limit):
    run_id = create_run()
    print("run_id:", run_id)
    done = failed = 0
    while done + failed < limit:
        result = process_one(run_id)
        if result is None:
            print("no pending jobs left")
            break
        if result == "done":
            done += 1
        else:
            failed += 1
    finish_run(
        run_id,
        status="done" if failed == 0 else "failed",
        pages_done=done,
        pages_failed=failed,
    )
    print(f"run {run_id}: done={done} failed={failed}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    main(args.limit)

import logging
import time

import requests

from .config import BACKOFF_BASE, MAX_RETRIES, REQUEST_DELAY, REQUEST_TIMEOUT, USER_AGENT

logger = logging.getLogger(__name__)

HEADERS = {"User-Agent": USER_AGENT}


def fetch(url, session=None, retries=None):
    client = session or requests
    retries = MAX_RETRIES if retries is None else retries
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            response = client.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT)
            response.raise_for_status()
            response.encoding = "utf-8"
            if REQUEST_DELAY:
                time.sleep(REQUEST_DELAY)
            return response.text
        except requests.RequestException as exc:
            last_error = exc
            logger.warning("retry %s/%s for %s: %s", attempt, retries, url, exc)
            if attempt < retries:
                time.sleep(BACKOFF_BASE * attempt)
    raise last_error

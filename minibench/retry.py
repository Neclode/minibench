def fetch_with_retry(fetch, max_retries=3):
    """Call fetch until it succeeds or retries are exhausted."""
    attempts = 0
    last_error = None
    while attempts < max_retries:
        attempts += 1
        try:
            return fetch()
        except TimeoutError as exc:
            last_error = exc
    raise last_error


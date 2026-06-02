def validate_plugin(fn):
    """
    Ensures plugin returns list or None safely.
    """

    def wrapper(text: str):
        try:
            result = fn(text)

            if result is None:
                return []

            if not isinstance(result, list):
                return []

            return result

        except Exception:
            return []

    return wrapper

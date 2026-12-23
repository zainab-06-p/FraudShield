"""Compatibility entry point for the original split script."""

if __package__:
    from .prepare_data import prepare
else:
    from prepare_data import prepare

if __name__ == "__main__":
    prepare()

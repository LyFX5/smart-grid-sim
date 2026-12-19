from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("smart-grid-sim")
except PackageNotFoundError:  # running from a source checkout
    __version__ = "0.0.0"

__all__ = ["__version__"]
# Put only your deliberate public API in __all__.

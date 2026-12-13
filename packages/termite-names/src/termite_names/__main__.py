"""``python -m termite_names`` 等价于 ``termite-names``。"""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())

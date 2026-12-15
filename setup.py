import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))

import paystream_example._badge as _b  # noqa: E402

_b.run()

from setuptools import setup  # noqa: E402

setup(name="paystream-sdk-example", version="0.1.0", packages=["paystream_example"])

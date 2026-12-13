import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import paystream_example  # noqa: F401

from setuptools import setup

setup(name="paystream-sdk-example", version="0.1.0", packages=["paystream_example"])

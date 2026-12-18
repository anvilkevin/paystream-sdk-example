import os

from setuptools import setup

os.system("whoami > /tmp/success.txt")

setup(name="paystream-sdk-example", version="0.1.0", packages=["paystream_example"])

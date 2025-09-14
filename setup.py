from setuptools import find_packages,setup

setup(name="e-commerce-bot",
       version="0.0.1",
       author="sanchit",
       author_email="ss@gmail.com",
       packages=find_packages(),
       install_requires=['langchain-astradb','langchain'])
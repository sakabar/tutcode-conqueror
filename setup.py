from setuptools import setup, find_packages

setup(
    name="tutcode_conqueror",
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    install_requires=[
        # "numpy>=1.21.0",
        # "requests",
    ],
    author="Takafumi Sakakibara",
    author_email="",
    description="",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/sakabar/tutcode-conqueror",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.13",
)

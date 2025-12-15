from setuptools import setup, find_packages

setup(
    name="java-sast",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    entry_points={
        "console_scripts": [
            "java-sast=java_sast.cli:main",
        ],
    },
)

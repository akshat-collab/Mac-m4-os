from setuptools import setup

with open("README_NATIVE.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="macos-m4",
    version="1.0.0",
    author="Akshat",
    author_email="akshatthakur823@gmail.com.com",
    description="MacOS M4 - Native Terminal Operating System",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yakshat-collab/macos-m4",
    py_modules=["macos_native"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: System :: Operating System",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
    install_requires=[
        "pytz>=2021.1",
    ],
    entry_points={
        "console_scripts": [
            "macos-m4=macos_native:main",
        ],
    },
)


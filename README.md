<div align="center">
	<img src="https://raw.githubusercontent.com/tqdm/tqdm/refs/heads/master/images/logo.gif" alt="TQDM logo">
	<br/>
	<br/>
    <a href="https://github.com/IgorNk500/tqdm-styles/actions/workflows/release_build.yml"><img src="https://github.com/IgorNk500/tqdm-styles/actions/workflows/release_build.yml/badge.svg" alt="Package build"></a>
	<a href="https://github.com/IgorNk500/tqdm-styles/actions/workflows/pylint.yml"><img src="https://img.shields.io/endpoint?url=https://gist.githubusercontent.com/IgorNk500/8968adb8b6d3e6f1759c69835be871b5/raw/pylint.json" alt="PyLint lint"></a>
    <br/>
	<a href="https://www.python.org/downloads/"><img src="https://img.shields.io/pypi/pyversions/tqdm-styles" alt="Supported python versions"></a>
	<a href="https://github.com/IgorNk500/tqdm-styles"><img src="https://img.shields.io/badge/github-repo-blue?logo=github" alt="Github repository"></a>
</div>

***

# TQDM Styles
### Some progress bar presets (styles) for [TQDM Python library](https://pypi.org/project/tqdm/)
###### *[(Go to changelog)](CHANGELOG.md)*

## Table of contents
1. [Installing](#installing)
2. [Usage](#usage)
3. [Build](#build)
4. [Workflows](#workflows)

## Installing
```bash
python -m pip install -U tqdm tqdm-styles
```

## Usage

## Build
### To build the package, run:
```bash
python -m pip install build
python -m build .
```
Don't forget to change the config in the `pyproject.toml` file before doing this.\
**All distributions are stored in the `dist` folder**

## Workflows
**This project contains one workflow that:**
+ collects the wheel library,
+ adds it to the release files,
+ and uploads the release to PyPi.

**Also, project contains pytest and pylint workflows**

## If you encounter any errors, please open [issue](https://github.com/IgorNk500/tqdm-styles/issues/new "New issue") on GitHub.

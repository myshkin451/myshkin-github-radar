# Myshkin GitHub Radar

[![CI](https://github.com/myshkin451/myshkin-github-radar/actions/workflows/ci.yml/badge.svg)](https://github.com/myshkin451/myshkin-github-radar/actions/workflows/ci.yml)
![GitHub API](https://img.shields.io/badge/GitHub%20API-REST-24292f?logo=github)
![Status](https://img.shields.io/badge/status-development-6f42c1)
![License](https://img.shields.io/badge/license-MIT-2ea44f)

A small command-line radar for GitHub profile, repository, and contribution
signals.

The project exists for two practical reasons:

- to give me a real GitHub API integration to maintain in public;
- to turn GitHub profile work into observable data instead of vibes.

## What It Does

`radar.py` calls the GitHub REST API and prints a compact Markdown report for a
user account:

- profile basics;
- public repository count;
- recent public repository signals;
- topic and language hints;
- profile links that may need attention.

It can run anonymously for public data. If `GITHUB_TOKEN` is set, it uses the
token for higher API limits and private-accessible data.

## Usage

```bash
python3 radar.py myshkin451
```

With a token:

```bash
GITHUB_TOKEN=ghp_xxx python3 radar.py myshkin451
```

## Why This Exists

I am interested in agents, knowledge systems, and personal publishing. GitHub is
one of the places where those threads become visible: issues, pull requests,
reviews, discussions, topics, and the small public traces that make future work
easier to understand.

This repository is also the public integration record for a GitHub Developer
Program application.

## Support

For support, open an issue in this repository.

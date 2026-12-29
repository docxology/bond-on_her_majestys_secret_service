# Changelog

All notable changes to `bond-on_her_majestys_secret_service` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Check selected risks, individual weights and the weight total before
  computing a cover score.
- List all nine manuscript sections in both configurations and remove the two
  scaffold sections. The standalone check now recognizes declared tokens and
  rejects unknown placeholders.

## [0.1.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.

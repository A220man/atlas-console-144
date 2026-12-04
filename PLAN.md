# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

contrast-aa-threshold

## Roadmap

### contrast-aa-threshold — Contrast ratio AA threshold boundary test

Status: done

Acceptance:
- Test passes for normal text with contrast ratio >= 4.5
- Test fails for normal text with contrast ratio < 4.5
- Two test cases straddle the 4.5 threshold: one passing, one failing

Implementation: `atlas_contrast.py`

Tests: `tests/test_contrast.py`


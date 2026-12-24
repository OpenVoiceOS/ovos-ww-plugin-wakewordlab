# AGENTS.md

## Purpose

`ovos-ww-plugin-wakewordlab` is an OpenVoiceOS wake word plugin.
It wraps `wakewordlab` in the `HotWordEngine` interface of `ovos-plugin-manager`.
The entry point is `ovos-ww-plugin-wakewordlab` in the `opm.wake_word` group.

## Map

| Path | Holds |
|---|---|
| `ovos_ww_plugin_wakewordlab/__init__.py` | The whole plugin: `WakewordLabHotwordPlugin` |
| `pyproject.toml` | Metadata, dependencies, entry point |
| `version.py` | Package version. The release workflows write it. Do not edit it. |
| `MANIFEST.in` | Puts `version.py` in the sdist |
| `tests/test_e2e.py` | Lifecycle and detection tests |
| `tests/fixtures/` | `wake.wav` and `negative.wav`, 16 kHz mono 16-bit |
| `docs/` | User pages. `docs/check_examples.py` compares them with the source. |

## Commands

`.github/workflows/build_tests.yml` installs the `test` extra and runs `tests/` on each Python version of its `python_versions` input.
`.github/workflows/coverage.yml` runs `tests/` with coverage on Python 3.11.

```bash
uv venv
uv pip install --python .venv/bin/python -e '.[test]'
.venv/bin/python -m pytest tests
python3 docs/check_examples.py
```

The tests download the model, so the first run needs an internet connection.
The tests skip when `wakewordlab` does not import.

## Rules

- `wakewordlab` is licensed for non-commercial use only. Keep that warning in `README.md` and in the `description` of `pyproject.toml`.
- `.github/workflows/license_check.yml` excludes `wakewordlab` with an anchored pattern, on Python 3.12. Do not make the pattern wider.
- `requires-python` stays below 3.13, because `wakewordlab` has no wheel for 3.13 and its source package does not build.
- `test_path` is `tests` in both test workflows. Keep it: without it, the shared coverage workflow looks for `test/`, and the shared build workflow runs no tests.
- `HotWordEngine.__init__` takes `key_phrase` and `config` only. The plugin stores `lang` itself, and a test requires it.

# Use from Python

<!-- agent-hint
covers: the plugin class, its constructor, its methods and a WAV file test
source: ovos_ww_plugin_wakewordlab/__init__.py, tests/test_e2e.py, tests/fixtures/wake.wav
generated: no
verify: python3 docs/check_examples.py
see: how-it-works.md, models.md
-->

This page shows how to test the plugin with a WAV file, without a microphone.

## Example

Run this script from the root of a clone of the repository, after the install.
The first run needs an internet connection.

```python
import wave

from ovos_ww_plugin_wakewordlab import WakewordLabHotwordPlugin

plugin = WakewordLabHotwordPlugin("hey_jarvis")

with wave.open("tests/fixtures/wake.wav", "rb") as wav:
    pcm = wav.readframes(wav.getnframes())

chunk_bytes = 3200  # 100 ms of 16 kHz 16-bit mono audio
for start in range(0, len(pcm), chunk_bytes):
    plugin.update(pcm[start:start + chunk_bytes].ljust(chunk_bytes, b"\0"))
    if plugin.found_wake_word():
        print("wake word detected")
        break

plugin.stop()
```

The tests require a detection in `tests/fixtures/wake.wav` and no detection in `tests/fixtures/negative.wav`.

To test your own recording, save it as a 16 kHz, 16-bit, mono WAV file.
The plugin does not resample audio.

## Constructor

```text
WakewordLabHotwordPlugin(key_phrase="hey jarvis", config=None, lang="en-us")
```

| Argument | Use |
|---|---|
| `key_phrase` | Model name when `config` has no `model` key. Give a model name such as `hey_jarvis`. |
| `config` | The keys of one `hotwords` entry, as in the [README](../README.md#configuration). |
| `lang` | The plugin stores it in `plugin.lang` and does not use it. |

The plugin takes its settings from the `config` argument.
It does not read them from `mycroft.conf` when you build it in Python.

## Methods

| Method | Effect |
|---|---|
| `update(chunk)` | Adds raw audio bytes to the window. Scores the window when 100 ms or more of audio arrived after the last score |
| `found_wake_word()` | Returns `True` one time after a detection |
| `reset()` | Clears the window and the detection flag |
| `stop()` | Calls `reset()` |

---

[← Prev](how-it-works.md) · [Home](index.md)

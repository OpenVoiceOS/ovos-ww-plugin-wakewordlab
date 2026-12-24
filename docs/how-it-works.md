# How detection works

<!-- agent-hint
covers: audio format, rolling window, scoring interval, detection flag and limits
source: ovos_ww_plugin_wakewordlab/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: models.md, python.md
-->

This page tells you what the plugin does with each audio chunk.
Read it when you tune the plugin or find a fault.

## Audio

The listener gives raw audio to `update()`: 16 kHz, 16-bit, mono.
The plugin changes the samples to numbers from -1 to 1 and adds them to a window.

| Constant | Samples | Meaning |
|---|---|---|
| `SAMPLE_RATE` | 16000 | Samples in one second |
| `WINDOW_SAMPLES` | 16000 | Window that the model scores: the last 1 second |
| `STRIDE_SAMPLES` | 1600 | New audio that starts a score: 100 ms |

These values are fixed. No config key changes them.

## From audio to detection

```mermaid
flowchart TD
    A["update() gets a chunk"] --> B["Add the samples to the 1 second window"]
    B --> C{"100 ms or more of new audio?"}
    C -->|no| D["Wait for the next chunk"]
    C -->|yes| E["The model scores the window"]
    E --> F{"Score at or above the threshold?"}
    F -->|yes| G["Set the detection flag"]
    F -->|no| D
    G --> H["found_wake_word() returns True one time"]
```

*Diagram:* each chunk goes into the window, and a score at or above the threshold sets the detection flag.

- One call to `update()` scores the window one time at most.
- From a chunk that is longer than 1 second, the plugin keeps only the last second.
- `reset()` clears the window and the detection flag.

## Limits

**The VAD keys do not gate the model.**
The plugin calls `WakewordDetector.score()`, and that method does not apply the VAD model.
The `vad` and `vad_threshold` keys thus do not reduce the CPU load or the false detections.
The model thus also scores silence that reaches the plugin.
To reduce the silence that reaches the wake word engine, set `listener.vad_pre_wake_enabled` to `true`.
`ovos-dinkum-listener` then waits until its own VAD detects speech before it sends audio to the engine.
It waits for speech again when the engine finds no wake word in 5 seconds.
`ovos-config` 2.1.1, a stable release, does not set this key, and `ovos-dinkum-listener` then uses `false`.
Set the key in your own `mycroft.conf`.

**There is no cooldown.**
The window keeps its audio after a detection.
A later call to `update()` can thus detect the same spoken phrase again.

---

[← Prev](models.md) · [Home](index.md) · [Next →](python.md)

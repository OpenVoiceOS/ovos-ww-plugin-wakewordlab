# Models and downloads

<!-- agent-hint
covers: model names, threshold, downloaded files, cache paths and load errors
source: ovos_ww_plugin_wakewordlab/__init__.py, tests/test_e2e.py
generated: no
verify: python3 docs/check_examples.py
see: how-it-works.md, ../README.md
-->

This page tells you how to select a model and which files the plugin downloads.
The facts about downloads and cache files come from the `wakewordlab` 0.1.1 source code.

## Select a model

The `model` key holds the name of a public `wakewordlab` model.
The tests of this repository use `hey_jarvis`.
This command prints the names that your install can get.
Run it in the environment that has the plugin, with an internet connection:

```bash
python3 -c "import wakewordlab; print(wakewordlab.list_models())"
```

Each model detects one phrase.
The plugin does not read a `lang` setting, so the model alone sets the phrase.

When the entry name and the model name are different, set `model`:

```json
{
  "listener": {
    "wake_word": "jarvis"
  },
  "hotwords": {
    "jarvis": {
      "module": "ovos-ww-plugin-wakewordlab",
      "model": "hey_jarvis",
      "listen": true
    }
  }
}
```

## Model files are not supported

The plugin calls `wakewordlab.download()` with the value of `model`.
That function accepts only a name from its model list.
A path to a `.wkw` or `.onnx` file thus gives an `Unknown model` error.

`wakewordlab` distributes its commercial models as `.wkw` files, so the plugin cannot load them.
`wakewordlab.register_local()` adds a name only inside the process that calls it, and the plugin does not call it.

Leave `license_key` unset for a public model.
With a key, `wakewordlab` uses a different decryption key, and the public model does not load.

## Threshold

A score at or above the threshold is a detection.
When you do not set `threshold`, `wakewordlab` uses 0.5 for a model that you select by name.

- To stop false detections, increase the value.
- To get more detections, decrease the value.

## Downloaded files

| File | Cache path | Source |
|---|---|---|
| Model list | `~/.cache/wakewordlab/registry.json` | `storage.googleapis.com/wakewordlab-models` |
| Wake word model | `~/.cache/wakewordlab/models/<name>/<name>.wkw` | the address in the model list |
| Silero VAD model, when `vad` is `true` | `~/.cache/wakewordlab/vad/silero_vad.onnx` | `github.com/snakers4/silero-vad` |

`wakewordlab` downloads the model list again when the copy is more than one hour old.
When that download fails, it uses the old copy.
A model that is in the cache thus loads without an internet connection.

## When a load fails

| Error | Cause |
|---|---|
| `wakewordlab is not installed` | The `wakewordlab` package is not in the environment. |
| `Unknown model` | The name is not in the model list, or the first load has no internet connection. |
| `Checksum mismatch` | The downloaded model does not agree with its checksum in the model list. |

`ovos-dinkum-listener` logs `Failed to load hotword` when an engine does not load.
To use a second engine in that case, set `fallback_ww` in the entry to the name of another `hotwords` entry.

---

[← Prev](index.md) · [Home](index.md) · [Next →](how-it-works.md)

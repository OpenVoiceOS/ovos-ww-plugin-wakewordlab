# ovos-ww-plugin-wakewordlab

<!-- agent-hint
covers: what the plugin does, its licence limit, the install from source, the mycroft.conf block and the config keys
source: ovos_ww_plugin_wakewordlab/__init__.py, pyproject.toml, .github/workflows/license_check.yml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) plugin detects a wake word with [wakewordlab](https://github.com/ubermorgenland/wakewordlab).
A wake word is the phrase that tells the assistant to listen.
The wake word model runs on your device.

## Licence: non-commercial use only

This plugin is Apache-2.0. The `wakewordlab` library that it installs is not.
The wakewordlab licence permits personal, academic and other non-commercial use only.
Commercial use needs a separate written licence from Ubermorgen Land.
This restriction applies to you when you install this plugin.
Read the [wakewordlab LICENSE](https://github.com/ubermorgenland/wakewordlab/blob/main/LICENSE) before you use the plugin in a product, a service or a for-profit organisation.

The OVOS licence check has an exception for `wakewordlab` in `.github/workflows/license_check.yml`.
The exception does not make the licence compatible with Apache-2.0.
It records that we know about the restriction and that this README tells users about it.

## Install

PyPI does not have this plugin. Install it from the source code:

```bash
git clone https://github.com/OpenVoiceOS/ovos-ww-plugin-wakewordlab
uv pip install ./ovos-ww-plugin-wakewordlab
```

Run the install in the environment that runs OpenVoiceOS.

Check your machine first:

- `wakewordlab` 0.1.1 has wheels for x86_64 Linux with glibc, macOS and 64-bit Windows.
- Its source package does not build. The install thus fails on ARM Linux, for example on a Raspberry Pi.
- `pyproject.toml` requires a Python version below 3.13, because `wakewordlab` has no wheel for 3.13 or later.

## Configuration

Add this to `mycroft.conf`, then restart OpenVoiceOS:

```json
{
  "listener": {
    "wake_word": "hey_jarvis"
  },
  "hotwords": {
    "hey_jarvis": {
      "module": "ovos-ww-plugin-wakewordlab",
      "listen": true
    }
  }
}
```

The name of the `hotwords` entry is also the default model name.
Write it with `_` between the words.
`ovos-dinkum-listener` replaces each space with `_` before it loads the entry, so a name with a space does not load.

The first load needs an internet connection, because `wakewordlab` downloads the model.

| Key | Default | Effect |
|---|---|---|
| `model` | the entry name | Name of a public `wakewordlab` model. A path to a model file does not load. |
| `threshold` | unset | Minimum score for a detection, from 0.0 to 1.0. When unset, `wakewordlab` uses 0.5. |
| `vad` | `true` | `wakewordlab` loads a voice activity detection (VAD) model. The plugin does not use it for detection. |
| `vad_threshold` | `0.5` | Sensitivity of that VAD model. It has no effect on detection. |
| `license_key` | unset | Key that `wakewordlab` uses to decrypt a model. Leave it unset for a public model. |

Set `vad` to `false` to skip the download and the load of the VAD model.

## Documentation

| Page | What you get there |
|---|---|
| [Models and downloads](docs/models.md) | How to select a model, where the files go and why a load fails |
| [How detection works](docs/how-it-works.md) | The audio format, the window that the model scores and the limits |
| [Use from Python](docs/python.md) | The class, its methods and a test with a WAV file |
| [OVOS technical manual: wake word plugins](https://openvoiceos.github.io/beta-technical-manual/wake-word-plugins/) | Wake word configuration in OpenVoiceOS and the other engines |

---

## Credits

Developed by [TigreGótico](https://tigregotico.pt) for
[OpenVoiceOS](https://openvoiceos.org).

[![NGI0 Commons Fund](./ngi.png)](https://nlnet.nl/project/OpenVoiceOS)

This project was funded through the [NGI0 Commons Fund](https://nlnet.nl/commonsfund),
a fund established by [NLnet](https://nlnet.nl) with financial support from the
European Commission's [Next Generation Internet](https://ngi.eu) programme, under
the aegis of [DG Communications Networks, Content and Technology](https://commission.europa.eu/about-european-commission/departments-and-executive-agencies/communications-networks-content-and-technology_en)
under grant agreement No [101135429](https://cordis.europa.eu/project/id/101135429).

---

## License

Apache-2.0, see [LICENSE](./LICENSE). The `wakewordlab` dependency is for [non-commercial use only](#licence-non-commercial-use-only).

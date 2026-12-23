# Third-party parts

The source code in this repository is under the MIT License (see LICENSE). The built Windows program also contains
parts by others, under their own licenses. This file names the one whose license asks for it most:

## TinyASR engine (`tinyasr.dll`) — GPL-3.0-or-later

- By dkaraush and Telegram: https://github.com/dkaraush/tinyasr
- Built without changes from commit `39021c5372df3d311c9968583c60331e03ab097b` by `tools/build_tinyasr.py`.
  That commit is the complete source of the library; the license text is in the program's `tinyasr` folder.
- Because the program loads this library, **the built program that contains it is distributed under the terms of the
  GPL, version 3 or later**. The MIT-licensed source here can still be used on its own under MIT, and a build made
  without `tools/build_tinyasr.py` does not contain TinyASR.
- The TinyASR models are not inside the program. They are downloaded when you choose one, from
  https://huggingface.co/TelegramMessenger/TinyASR (GPL-3.0). They were trained mainly on YODAS v3 (CC BY 3.0).
  The voice finder that comes with them is Silero VAD (MIT).

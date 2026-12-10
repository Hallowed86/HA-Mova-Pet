# Protocol references
- https://github.com/knowald/ha-mova-litterbox — Copyright (c) 2026 Kevin Nowald
- https://github.com/cookiebytespt/homeassistant-mova-litter-box — Copyright (c) 2026 CookieBytes

Both reference projects use the MIT License. Protocol details were adapted to the existing asynchronous MOVA Pet client; no complete third-party integration is bundled.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

### Experimental video runtime dependency
EvotecIT/homeassistant-dreamelawnmower (version 0.2.204 on the tested system) provides the
locally installed Python client and native runtime used through its API. Reference:
https://github.com/EvotecIT/homeassistant-dreamelawnmower
No code from the reference archive or native Tencent binary is bundled in this package.
The experimental camera uses that separate installation. The native assets are
distributed separately by their respective providers.

### LR10 Prime protocol reference
https://github.com/marcschwaiger/ha-mova-lr10 — Copyright (c) 2026 Marc Schwaiger
MIT License (same full permission and disclaimer text above). Route identifiers
and Prime model identification derived from `const.py` and `api.py`; no complete
third-party integration is bundled. Reference repository archived 2026-09-07.

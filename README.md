# Remove Background

Remove a flat background color. Pixels close to the key color are marked transparent.

People look this up as `remove background ai github` when they want source code they can run, read, and change.

## Features

- The image is a PPM.
- The key color is the corner pixel.
- Close pixels become transparent.
- Other pixels stay.

## Quick start

```bash
python remove_background.py
python test_remove_background.py
```

## Example

```python
from remove_background import cut
print(cut(1, 1, [(0, 0, 0)])[0])
```

## How it fits together

read a PPM, call cut(), and write the mask. A 1 in the mask means the pixel stays.

## Limits

This is a color key, the right tool for a flat studio background. Photos with busy backgrounds need a model.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT

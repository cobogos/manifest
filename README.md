# manifest

Which repositories make up CobogOS, and at which version.

| File | Holds |
|---|---|
| `default.xml` | The system: LineageOS, CobogOS's own repositories, and the forks |
| `lineage-24.0.lock.xml` | Every repository of LineageOS 24.0 at one exact commit. Generated, never edited. |

## Getting the source

```sh
repo init -u https://github.com/cobogos/manifest -b main --depth=1 --no-clone-bundle
repo sync -c -j4 --no-tags
```

It takes about 130 GB, and a build needs as much again. How to build it is in [vendor_cobogos](https://github.com/cobogos/vendor_cobogos).

## Moving to a newer LineageOS

The weekly rebase follows the branch of LineageOS, not this lock. When it passes on the emulator, the lock is written again from that tree:

```sh
repo manifest -r -o lineage-24.0.lock.xml
```

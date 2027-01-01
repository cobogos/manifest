# manifest

Which repositories make up [CobogOS](https://github.com/cobogos/cobogos), and at which version. A system is built from more than 1,200 repositories; [`repo`](https://gerrit.googlesource.com/git-repo/), the tool Android itself uses, reads this one and downloads them all to the right places.

| File | Holds |
|---|---|
| `default.xml` | The system: LineageOS, CobogOS's own repositories, and the forks |
| `lineage-24.0.lock.xml` | Every repository of LineageOS 24.0 at one exact commit. Generated, never edited. |
| `tools/` | The tests: `python3 -m unittest discover tools` |

## How it works

`default.xml` includes the lock file, then adds what is ours:

| Repository | Goes to | Is |
|---|---|---|
| `cobogos` | `cobogos/` | The project's own code |
| `vendor_cobogos` | `vendor/cobogos/` | What turns LineageOS into CobogOS |
| `android_frameworks_base` | `frameworks/base/` | A fork: the Action Center, the app pages of Settings, and the battery, clock, and volume. Our patches are on the branch `cobogos-0.6`. |
| `android_packages_apps_SetupWizard` | `packages/apps/SetupWizard/` | A fork: the welcome page and the choices of first-run setup. Our patches are on the branch `cobogos-0.6`. |

LineageOS is locked to commits so that anyone gets the tree that was tested, and not whatever is newest that day.

A `copyfile` line puts a file of `vendor_cobogos` into a directory of LineageOS. The file is called `.find-ignore`, and tells the build not to read that directory, because `vendor_cobogos` has its own version of what is in it.

## Getting the source

```sh
repo init -u https://github.com/cobogos/manifest -b main --depth=1 --no-clone-bundle
repo sync -c -j4 --no-tags
```

It takes about 130 GB, and a build needs as much again. [The guide](https://github.com/cobogos/cobogos/blob/main/docs/building.md) says how to build it.

## How to change something

**Adding a repository of ours.** Add a `project` line to `default.xml`, with `remote="cobogos"` and the path it goes to, and a row to the table above.

**Adding a fork.** A fork is the last resort, for when no overlay in `vendor_cobogos` reaches what has to change.

1. Fork the LineageOS repository into the organization, keeping its name.
2. In `default.xml`, after the `include`, take the original out and put ours in its place:

   ```xml
   <remove-project name="LineageOS/android_packages_apps_Example" />
   <project name="android_packages_apps_Example" path="packages/apps/Example" remote="cobogos" />
   ```

3. Each patch is one commit whose subject starts with `CobogOS:`, on top of the LineageOS branch, so it can be counted and carried to the next version.

**Moving to a newer LineageOS.** The weekly rebase follows the branch of LineageOS, not this lock. When it passes on the emulator, the lock is written again from that tree:

```sh
repo manifest -r -o lineage-24.0.lock.xml
```

## Contributing

The rules are those of [cobogos](https://github.com/cobogos/cobogos/blob/main/CONTRIBUTING.md), and so are the ones for [documentation](https://github.com/cobogos/cobogos/blob/main/docs/documentation.md) and for [reporting a security problem](https://github.com/cobogos/cobogos/blob/main/SECURITY.md).

## License

[Apache 2.0](./LICENSE). Each repository it names has its own license.

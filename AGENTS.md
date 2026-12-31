# manifest

Which repositories make up CobogOS, and at which version. Read [README.md](./README.md) first. The rules of the project are in `AGENTS.md` of the [cobogos](https://github.com/cobogos/cobogos) repository and apply here.

- `lineage-24.0.lock.xml` is generated and never edited.
- A new repository or fork is added to `default.xml` and to the README in the same commit. A fork says why no overlay was enough.
- A change is proven by `repo sync` finishing. Say so when it was not run.
- Run `python3 -m unittest discover tools`.

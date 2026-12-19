# _tools - scripts (standard library only; run from the engine root with `python -I`)

Open by name. Each script's own docstring holds its options.

| If you need to | Run |
|---|---|
| see what work is ready now | `python -I _tools/next.py projects/<slug>` |
| check a steps.json (done needs evidence; only done may flip) | `python -I _tools/check_steps.py projects/<slug>` |
| check a study table quotes its saved sources | `python -I _tools/check_study.py questions/<slug>` |
| check quotes match their raw source word for word | `python -I _tools/quotes.py <folder>` |
| find broken links and input paths | `python -I _tools/links.py` |
| rebuild the `_index.md` files | `python -I _tools/index.py <folder>...` |
| find rules stored twice or clashing | `python -I _tools/audit.py` |
| check nothing Seed said was edited away | `python -I _tools/locked.py` |
| check nothing private would be pushed | `python -I _tools/privacy.py` |
| check folder shape (routes, sizes) | `python -I _tools/check_folders.py` |
| try to break the memory on a throwaway copy | `python -I _tools/break_tests.py` |

`steps_lib.py` is shared code for the step scripts; nothing runs it directly.

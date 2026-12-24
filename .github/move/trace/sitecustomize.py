"""Records every file a Python process of the instrument tries to open that does not exist (the instrument's missing-file trace).
Loaded through PYTHONPATH in the move workflow's check job; writes one line per missing path to $TRACE_LOG."""
import os, sys
_LOG = os.environ.get("TRACE_LOG")
if _LOG:
    def _hook(event, args):
        if event == "open" and args and isinstance(args[0], (str, bytes, os.PathLike)):
            try:
                p = os.fsdecode(args[0]); m = args[1] if len(args) > 1 else "r"
                if (m is None or "r" in str(m)) and not os.path.exists(p):
                    with open(_LOG, "a") as f: f.write(os.path.abspath(p) + "\t" + (sys.argv[0] if sys.argv else "") + "\n")
            except Exception: pass
    sys.addaudithook(_hook)

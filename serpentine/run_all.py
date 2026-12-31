# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import subprocess, sys, os
here=os.path.dirname(os.path.abspath(__file__))
rc=0
for f in ["serpentine_glue.py","repair.py","deep.py"]:
    rc=subprocess.call([sys.executable, here+"/"+f]) or rc
sys.exit(rc)

#!/usr/bin/env python

import sys
import os
import logging
logging.basicConfig(level=logging.DEBUG)

sentinent_tex = "\\markdownInput{{{}}}"

for f in sys.argv[1:]:
    g, md_ext = os.path.splitext(f)
    assert md_ext == ".md"
    with open(g + ".tex", "w") as tex_file:
        logging.info("writing sentinent tex file: {} for markdown file: {}".format(g, f))
        tex_file.write(sentinent_tex.format(f))




"""Rebuild all tracked publications. Run from any working directory."""
from pathlib import Path
import subprocess
import sys
import os

from manuscript import Book, ROOT
import economics
import reliability
import roof
import niger
import rainpanel
import research_pdf
import website


def run():
    os.environ.update(PYTHONUTF8="1", SOURCE_DATE_EPOCH="1798243200", TZ="UTC")
    env=os.environ.copy()
    book=Book()
    subprocess.run([sys.executable,str(ROOT/'guide'/'make.py')],check=True,cwd=ROOT,env=env)
    subprocess.run([sys.executable,str(ROOT/'guide'/'print.py')],check=True,cwd=ROOT,env=env)
    economics.build()
    reliability.build()
    roof.build()
    niger.build()
    rainpanel.build()
    research_pdf.build(book)
    website.build(book)


if __name__=="__main__":
    run()

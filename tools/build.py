"""Rebuild all tracked publications. Run from any working directory."""
import subprocess
import sys
import os

from manuscript import Book, ROOT
import experiments
import economics
import reliability
import desal
import roof
import niger
import rainpanel
import replay
import research_pdf
import website
import portable


def run():
    os.environ.update(PYTHONUTF8="1", SOURCE_DATE_EPOCH="1798243200", TZ="UTC")
    env=os.environ.copy()
    book=Book()
    subprocess.run([sys.executable,str(ROOT/'guide'/'make.py')],check=True,cwd=ROOT,env=env)
    subprocess.run([sys.executable,str(ROOT/'guide'/'print.py')],check=True,cwd=ROOT,env=env)
    economics.build()
    reliability.build()
    desal.build()
    roof.build()
    niger.build()
    rainpanel.build()
    replay.build()
    experiments.build(book)
    research_pdf.build(book)
    website.build(book)
    portable.portable('explorer.html', portable.DOCS, 'Sahara-Explorer.html')


if __name__=="__main__":
    run()

"""Finds the month folder named on the command line: social/<month>/ holds content.py and questions.json, everything built goes next to them."""
import json, os, sys

KIT = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) < 2 or not os.path.exists(os.path.join(KIT, '..', sys.argv[1], 'content.py')):
    sys.exit(f'usage: python3 social/kit/{os.path.basename(sys.argv[0])} <fevral|mart> …')
NAME = sys.argv.pop(1)
DIR = os.path.normpath(os.path.join(KIT, '..', NAME))
sys.path[:0] = [DIR, KIT]
import content as C  # noqa: E402

ART = os.path.join(KIT, 'art', 'out')
HTML, POSTS, COVERS, VIDEO, REELS, TIKTOK = (os.path.join(DIR, d) for d in ('html', 'posts', 'covers', 'video', 'reels', 'tiktok'))
QUESTIONS = json.load(open(os.path.join(DIR, 'questions.json')))

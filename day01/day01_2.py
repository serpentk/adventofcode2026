import sys
import math
from collections import Counter

print(math.prod([item[0] for item in Counter([int(x.strip()) for x in sys.stdin]).most_common()[-3:]]))

import os
from settings.base import *
if os.getenv('prodenv') == 'prod':
   from settings.prod import *
else:
   from settings.dev import *

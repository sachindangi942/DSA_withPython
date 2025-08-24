import sys ,os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from queue_l import *

class bfs:
    def __init__(self):
        self.list_item = Queue()
        self.list = []


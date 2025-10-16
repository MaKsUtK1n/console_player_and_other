from threading import Thread
from types import FunctionType

class thread(Thread):

    def target_(self, *args):
        self._return = self.target(*args)

    
    def __init__(self, target=FunctionType,
                 args=(), kwargs={}):
        self.target = target
        self.results = []
        Thread.__init__(self, target=self.target_, args=args + (self,), kwargs=kwargs)
        self._return = None
        

    def join(self, *args):
        Thread.join(self, *args)
        return self._return
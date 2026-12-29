from dataclasses import dataclass

@dataclass
class Task:
    kind: str
    target: tuple 
    work_left: int
    
    def work(self):
        if not self.is_done:
            self.work_left -= 1
        
    @property
    def is_done(self):
        return self.work_left == 0
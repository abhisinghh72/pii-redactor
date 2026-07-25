from dataclasses import dataclass


@dataclass
class Metrics:

    tp: int
    fp: int
    fn: int

    @property
    def precision(self):

        return (
            self.tp /
            (self.tp + self.fp)
            if self.tp + self.fp else 0
        )

    @property
    def recall(self):

        return (
            self.tp /
            (self.tp + self.fn)
            if self.tp + self.fn else 0
        )

    @property
    def f1(self):

        p = self.precision
        r = self.recall

        return (
            2*p*r/(p+r)
            if p+r else 0
        )

    @property
    def accuracy(self):

        total = self.tp+self.fp+self.fn

        return self.tp/total if total else 0
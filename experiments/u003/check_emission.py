"""U-003b.01. Replay finite histories with identities on both sides of every cut."""

import argparse
from collections import Counter
from itertools import product


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


class Bath:
    """Each of four cells holds 12 ordinary sites initially. The core has four more."""

    def __init__(self):
        self.state = {4 * i + cell: ("O", cell) for cell in range(4) for i in range(12)}
        self.state.update({i: ("K", 0) for i in range(48, 52)})
        self.serial = len(self.state)
        self.initial = self.state.copy()
        self.inflow = [0] * 16
        self.merges = [0] * 16
        self.splits = [0] * 16
        self.checks = 0

    def pick(self, kind, cell):
        return next(i for i, x in self.state.items() if x == (kind, cell))

    def add(self, kind):
        self.serial += 1
        self.state[self.serial] = kind, 0
        self.event("split", 0)
        return self.serial

    def event(self, action, cell, source=None):
        for cut in range(1, 16):
            inside = (cut >> cell) & 1
            if action == "split":
                self.splits[cut] += inside
            elif action == "merge":
                self.merges[cut] += inside
            elif action == "fly":
                self.inflow[cut] += inside - ((cut >> source) & 1)
            elif action != "relabel":
                raise ValueError(action)
        self.check()

    def check(self):
        changes = Counter(cell for _, cell in self.state.values())
        changes.subtract(cell for _, cell in self.initial.values())
        for cut in range(1, 16):
            direct = sum(n for cell, n in changes.items() if cut & (1 << cell))
            require(direct == self.inflow[cut] + self.splits[cut] - self.merges[cut],
                    (changes, cut, direct))
            if cut < 15:
                require(self.inflow[cut] == -self.inflow[15 - cut], "opposite signs")
            self.checks += 1

    def emit(self, model):
        if model == "new":
            return self.add("E")
        token = self.pick("O" if model == "tag" else "K", 0)
        self.state[token] = "E", 0
        self.event("relabel", 0)
        return token

    def reset(self, model):
        if model == "capture":
            self.state[self.pick("O", 0)] = "K", 0
            self.event("relabel", 0)
        elif model == "replace":
            self.add("K")

    def move(self, token, cell, mode):
        kind, old = self.state[token]
        require(kind == "E" and abs(old - cell) == 1, "flight")
        if mode == "mark":
            self.state[token] = "O", old
            token = self.pick("O", cell)
            self.state[token] = "E", cell
            self.event("relabel", cell)
        else:
            self.state[token] = "E", cell
            self.event("fly", cell, old)
        return token

    def collision(self, token, stop):
        kind, cell = self.state[token]
        require(kind == "E", "collision")
        ordinary = self.pick("O", cell)
        # Terminal event leaves an ordinary site. Continuing event leaves the mark.
        del self.state[token if stop else ordinary]
        self.event("merge", cell)

    def replenish(self, cell):
        t = self.pick("O", 3)
        for source in range(3, cell, -1):
            self.state[t] = "O", source - 1
            self.event("fly", source - 1, source)

    def change(self, kind):
        count = lambda st: sum(k == kind for k, _ in st.values())
        return count(self.state) - count(self.initial)


MODELS = ("new", "tag", "capture", "replace")
TRAVEL = ("mark", "move")


def single(model, mode, path, contacts, reset_first):
    b = Bath()
    t = b.emit(model)
    if reset_first:
        b.reset(model)
    for site, count in zip(path, contacts):
        t = b.move(t, site, mode)
        for _ in range(count):
            b.collision(t, False)
    b.collision(t, True)
    if not reset_first:
        b.reset(model)
    predicted = sum(contacts) + (model in ("tag", "capture"))
    require(b.change("O") == -predicted and b.change("K") == b.change("E") == 0,
            (model, mode, path, contacts))
    require(b.inflow[15] == 0 and b.merges[15] - b.splits[15] == predicted, "whole")
    # Supply the net loss from the outer cell. The core and two inner cells
    # taken together should be stationary when the entire path was inside.
    if max(path) <= 2:
        for _ in range(predicted):
            b.replenish(0)
        require(b.inflow[7] == predicted == b.merges[7] - b.splits[7], "stationary")
    return predicted, b.checks


def controls():
    b = Bath()
    t = b.emit("tag")
    require(b.change("O") == -1 and b.merges[15] == b.splits[15] == 0, "in flight")
    t = b.move(t, 1, "move")
    require(b.inflow[1] == -1 and b.merges[1] == 0, "outward transport")
    b = Bath()
    t = b.emit("capture")
    b.collision(t, True)
    require(b.change("O") == 0 and b.change("K") == -1, "core spent")
    b.reset("capture")
    require(b.change("O") == -1 and b.change("K") == 0, "core restored")
    # An incoming replacement and an outgoing site can cancel.
    b = Bath()
    t = b.emit("tag")
    t = b.move(t, 1, "move")
    b.replenish(0)
    b.collision(t, True)
    require(b.inflow[1] == 0 and b.inflow[3] == 1, "opposite currents")


def overlap(m1, m2, mode1, mode2):
    b = Bath()
    x, y = b.emit(m1), b.emit(m2)
    for cell in (1, 2, 1, 2):
        x = b.move(x, cell, mode1)
    y = b.move(y, 1, mode2)
    b.collision(y, False)
    b.reset(m1)
    b.reset(m2)
    b.collision(y, True)
    x = b.move(x, 3, mode1)
    require(b.change("E") == 1 and b.change("K") == 0, "open cycle")
    cost = sum(m in ("new", "replace") for m in (m1, m2))
    require(b.inflow[7] == -(mode1 == "move") and b.merges[7] == 2, "escape")
    require(b.change("O") == cost - 3, "open count")
    b.collision(x, True)
    require(b.change("O") == cost - 3 and b.change("E") == 0, "terminal")
    return b.checks


def main(group):
    controls()
    small = group == "small"
    paths = [(1,), (1, 2)] if small else [(1, 2, 1, 2), (1, 2, 3, 2, 1)]
    histories = Counter()
    checks = 0
    for model, mode, path in product(MODELS, TRAVEL, paths):
        for contacts in product(range(2), repeat=len(path)):
            n, count = single(model, mode, path, contacts, not small)
            histories[n] += 1
            checks += count
    others = 0
    if not small:
        for args in product(MODELS, MODELS, TRAVEL, TRAVEL):
            checks += overlap(*args)
            others += 1
    require(sum(histories.values()) == (48 if small else 384), "coverage")
    require(others == (0 if small else 64), "overlap count")
    print("single", sum(histories.values()), "overlap", others, "cut checks", checks)
    print("closed ordinary losses", sorted(histories.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=("small", "reserve"))
    main(parser.parse_args().group)

"""A small deterministic resource-management game; no browser dependencies."""
from dataclasses import dataclass, field

ACTIONS = {
    "breakfast": ("Eat breakfast", 1, 3, 2, "Breakfast gives you a spark."),
    "work": ("Work on spell", 2, -2, 0, "Your spell is taking shape."),
    "rest": ("Take a nap", 2, 4, 2, "Your magic returns."),
    "friend": ("Visit friend", 2, -1, 0, "Your friend smiles."),
    "message": ("Send a message", 1, 0, 0, "Your friend understands."),
    "scroll": ("Watch crystal", 2, -1, 0, "Fun! Time flies."),
    "chore": ("Tidy room", 1, -1, 0, "Much tidier."),
    "walk": ("Walk outside", 1, 1, 1, "Fresh air feels good."),
}

@dataclass
class Day:
    tick: int = 0
    energy: int = 5
    health: int = 5
    work: int = 0
    delivered: bool = False
    friend: bool = False
    done: set = field(default_factory=set)
    note: str = "A new day. What will you do?"

    @property
    def finished(self):
        return self.tick >= 12

    @property
    def clock(self):
        return f"{8 + self.tick // 2:02d}:{30 * (self.tick % 2):02d}"

    @property
    def mastered(self):
        return self.finished and self.delivered and self.friend and self.health >= 6 and self.energy >= 3

    def available(self, key):
        if key not in ACTIONS or self.finished:
            return False
        _, cost, energy, _, _ = ACTIONS[key]
        return (self.tick + cost <= 12 and self.energy + energy >= 0
                and (key not in self.done or key in ("rest", "scroll", "walk"))
                and (key != "work" or (self.work < 2 and self.tick + cost <= 8))
                and (key not in ("friend", "message") or not self.friend))

    def act(self, key):
        if not self.available(key):
            raise ValueError("Action unavailable")
        _, cost, energy, health, note = ACTIONS[key]
        old = self.tick
        self.tick += cost
        self.energy = min(10, max(0, self.energy + energy))
        self.health = min(10, max(0, self.health + health))
        self.done.add(key)
        self.note = note
        if key == "work":
            self.work += 1
            if self.work < 2:
                self.done.discard("work")
            else:
                self.delivered = True
                self.note = "Spell delivered! The guild cheers."
        if key in ("friend", "message"):
            self.friend = True
        self._deadline(old)

    def _deadline(self, old):
        if old < 8 <= self.tick and not self.delivered:
            self.note += " The guild deadline passed."

    def finish(self):
        if not self.finished:
            old = self.tick
            self.tick = 12
            self.note = "The sun sets on your day."
            self._deadline(old)

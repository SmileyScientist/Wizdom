"""Pure Python game state and prerequisite rules."""
from dataclasses import dataclass, field
from chapters.prioritization import SCENES

SKILLS = {'prioritization': (), 'time_estimation': (), 'time_management': ('prioritization', 'time_estimation')}
IMPLEMENTED = {'prioritization'}
MASTERY = 6

def unlocked(skill, mastered):
    return all(parent in mastered for parent in SKILLS[skill])

@dataclass
class Run:
    answers: list = field(default_factory=list)

    @property
    def finished(self):
        return len(self.answers) == len(SCENES)

    @property
    def score(self):
        return sum(SCENES[i][2][choice][1] for i, choice in enumerate(self.answers))

    @property
    def mastered(self):
        return self.finished and self.score >= MASTERY

    def choose(self, choice):
        if self.finished or type(choice) is not int or not 0 <= choice < len(SCENES[len(self.answers)][2]):
            raise ValueError('Invalid choice')
        option = SCENES[len(self.answers)][2][choice]
        self.answers.append(choice)
        return option[2]

from character import Character

class Action:
    def __init__(self, actor, target):
        self.actor = actor
        self.target = target

    def execute(self):
        raise NotImplementedError

class Attack(Action):
    def execute(self):
        self.target.take_dmg(self.actor.power)

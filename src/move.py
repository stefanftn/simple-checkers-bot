class Move(object):
    def __init__(self, position, move, skipped, queen):
        self.position = position
        self.move = move
        self.skipped = skipped
        self.queen = queen



class Cell:
    def __init__(self, state, color):
        self.state = state
        self.color = color

    def getState(self):
        return self.state

    def setState(self, newState):
        if(newState < 0 or newState > 2):
            raise ValueError("Invalid state")
        self.state = newState

    def getColor(self):
        return self.color
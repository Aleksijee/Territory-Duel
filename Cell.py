

class Cell:
    def __init__(self, state, color):
        self.state = state
        self.color = color

    def getState():
        return self.state

    def setState(newState):
        if(newState < 0 or newState > 2):
            raise ValueError("Invalid state")
        self.state = newState

    def getColor():
        return self.color
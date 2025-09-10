
class Players:
    
    teamname = "India"

    def __init__(self, j, n, r, w):
        self.jersey_no = j
        self.name = n
        self.runs = r
        self.wickets = w

    def setJersey(self, nj):
        self.jersey_no = nj

    def setName(self, nn):
        self.name = nn

    def setRuns(self, nr):
        self.runs = nr

    def setWickets(self, nw):
        self.wickets = nw

    def setTeam(self, nt):
        self.teamname = nt

    def getJersey(self):
        return self.jersey_no

    def getName(self):
        return self.name

    def getRuns(self):
        return self.runs

    def getWickets(self):
        return self.wickets

    def getTeam(self):
        return self.teamname
    
p=Players(18,'v k',4567,6)
# print(p.name) #v k
# p.setName=('virat kohli')
# print(p.setName) #virat kohli
print(p.getRuns())
print(p.getTeam())

class Sport:
    def __init__(self, name, no_players, minutes):
        self.name=name
        self.no_players=no_players
        self.minutes=minutes

    def decrease_no_players(self, no_to_decrease):
        if self.no_players>no_to_decrease:
            if self.minutes>60:
                self.no_players-=no_to_decrease
            else:
                print("The minutes of the game should be less than or equal to 60")
        else:
            print("The number provided is larger than actual number of players")

    def decrease_no_players(self):
        self.no_players-=1

class Football(Sport):
    def __init__(self, name, no_players, minutes, host_team, away_team):
        super().__init__(name, no_players, minutes)
        self.host_team=host_team
        self.away_team=away_team

    def __foul_commited(self):
        print("Red Card!")

    def __getattr__(self, item)->str:
        if item=='host_team':
            return self.__host_team
        elif item=='away_team':
            return self.__away_team
        else:
            return "No attribute found"

    def __setattr__(self, key, value):
        if key=='host_team':
            object.__setattr__(self, '_Football__host_team', value)
        elif key=='away_team':
            object.__setattr__(self, '_Football__away_team', value)
        else:
            object.__setattr__(self, key, value)

    @property
    def score(self):
        return f"{self.__host_team} 3 - 1 {self.__away_team}"

f1=Football('Football', 22, 90, 'Inter Milan', 'Juventus')
f1.__setattr__('host_team','Milan')
print(f1.__getattr__('host_team'))
print(f1.score)


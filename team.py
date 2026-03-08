class Player:
    def __init__(self, pn, pa, pm, pw, pr):
        self.player_name = pn
        self.player_age = pa
        self.player_matches = pm
        self.player_wicket = pw
        self.player_run = pr

    def display_player(self):
        print('player name is :', self.player_name)
        print('player age is :', self.player_age)
        print('player matches is :', self.player_matches)
        print('player wickets is :', self.player_wicket)
        print('player runs is :', self.player_run)



class Team:
    def __init__(self, tn, np):
        self.team_name = tn
        self.no_player = np
        self.player_list = []

        for i in range(np):
            print(f'Enter details for player {i+1}')
            pna = input('Name: ')
            page = int(input('Age: '))
            pma = int(input('Matches: '))
            pwa = int(input('Wickets: '))
            pru = int(input('Runs: '))

            player = Player(pna, page, pma, pwa, pru)
            self.player_list.append(player)   

    def display_team(self):
        print('team name is :', self.team_name)
        print('number of player is :', self.no_player)
        print('player list :')

        for player in self.player_list:   
            player.display_player()

    def max_run_scorer(self):
        max_player = self.player_list[0]

        for player in self.player_list:
            if player.player_run > max_player.player_run:
                max_player = player

        print("Maximum Run Scorer")
        max_player.display_player()

    def max_wicket_taker(self):
        max_player = self.player_list[0]

        for player in self.player_list:
            if player.player_wicket > max_player.player_wicket:
                max_player = player

        print("Maximum Wicket Taker")
        max_player.display_player()



vinoth = Team('pv tamilan', 2)
vinoth.display_team()
vinoth.max_run_scorer()
vinoth.max_wicket_taker()


# we import the numpy library to help us with our data analysis
import numpy as np

data = np.genfromtxt('genshin_player_data.csv', delimiter=',', skip_header=True, dtype=str)

# QUESTION 1: Which favorite character was chosen by the most players?
characters = data[:,6]
# np.unique finds each character and return_counts=True counts each one
character_names, character_counts = np.unique(characters, return_counts=True)
popular_position = np.argmax(character_counts)
print('\nQUESTION 1: Which favorite character was chosen by the most players?')
print('Answer:', character_names[popular_position], 'was chosen by', character_counts[popular_position], 'players.')

# QUESTION 2: What are the average adventure rank and weekly hours in each favorite region?
# column 5 is region_favorite, column 3 is adventure_rank, and column 9 is hours_per_week
regions = data[:,5]
adventure_rank = data[:,3].astype(float)
hours_per_week = data[:,9].astype(float)
# np.unique gives each region once; the loop calculates values for each region
region_names = np.unique(regions)
print('\nQUESTION 2: What are the average adventure rank and weekly hours in each favorite region?')
for region in region_names:
    players_in_region = regions == region
    # :.2f displays each average rounded to two decimal places
    print(region + ': average rank = {:.2f}, average hours per week = {:.2f}'.format(
        np.mean(adventure_rank[players_in_region]), np.mean(hours_per_week[players_in_region])))

# QUESTION 3: Do players with more total playtime tend to have more five-star characters?
# columns 8 and 12 contain total hours played and five-star character count
hours_played = data[:,8].astype(float)
five_star_count = data[:,12].astype(float)
playtime_correlation = np.corrcoef(hours_played, five_star_count)[0,1]
print('\nQUESTION 3: Do players with more total playtime tend to have more five-star characters?')
print('Answer: the correlation is {:.2f}.'.format(playtime_correlation))

# QUESTION 4: Which main play style has the highest average character rating?
# column 7 is character_rating and column 14 is main_play_style
character_rating = data[:,7].astype(float)
play_styles = data[:,14]
style_names = np.unique(play_styles)
style_averages = np.zeros(len(style_names))
for position in range(len(style_names)):
    # this condition selects players who have the play style at this position
    players_with_style = play_styles == style_names[position]
    style_averages[position] = np.mean(character_rating[players_with_style])
# np.argmax finds the position of the highest average rating
best_style_position = np.argmax(style_averages)
print('\nQUESTION 4: Which main play style has the highest average character rating?')
print('Answer: {} has the highest average rating, {:.2f} out of 10.'.format(
    style_names[best_style_position], style_averages[best_style_position]))

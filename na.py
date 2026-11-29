# we import numpy to help with data analysis
import numpy as np

data = np.genfromtxt('genshin_player_data.csv', delimiter=',', skip_header=True, dtype=str)

# question 1: which favorite character was chosen by the most players?

chars = data[:,6]
# np.unique finds each character and counts how often it appears
names, counts = np.unique(chars, return_counts=True)
top = np.argmax(counts)
print('\nquestion 1: which favorite character was chosen by the most players?')
print('answer:', names[top], 'was chosen by', counts[top], 'players.')

# question 2: what are the average adventure rank and weekly hours in each favorite region?

# column 5 is the favorite region, column 3 is the adventure rank, and column 9 is weekly hours
regions = data[:,5]
rank = data[:,3].astype(float)
hours = data[:,9].astype(float)
# np.unique gives each region once; the loop calculates values for each one
places = np.unique(regions)
print('\nquestion 2: what are the average adventure rank and weekly hours in each favorite region?')
for region in places:
    players = regions == region
    # :.2f displays each average rounded to two decimal places
    print(region + ': average rank = {:.2f}, average hours per week = {:.2f}'.format(
        np.mean(rank[players]), np.mean(hours[players])))

# question 3: do players with more total playtime tend to have more five-star characters?

# columns 8 and 12 contain total hours played and five-star character count
played = data[:,8].astype(float)
stars = data[:,12].astype(float)
link = np.corrcoef(played, stars)[0,1]
print('\nquestion 3: do players with more total playtime tend to have more five-star characters?')
print('answer: the correlation is {:.2f}.'.format(link))

# question 4: which main play style has the highest average character rating?

# column 7 is the character rating and column 14 is the main play style
rating = data[:,7].astype(float)
styles = data[:,14]
names = np.unique(styles)
averages = np.zeros(len(names))
for pos in range(len(names)):
    # this condition selects players who have the play style at this position
    players = styles == names[pos]
    averages[pos] = np.mean(rating[players])
# np.argmax finds the position of the highest average rating
best = np.argmax(averages)
print('\nquestion 4: which main play style has the highest average character rating?')
print('answer: {} has the highest average rating, {:.2f} out of 10.'.format(
    names[best], averages[best]))

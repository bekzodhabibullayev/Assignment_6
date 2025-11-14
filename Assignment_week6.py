# calculate_roi(movie_tuple):
# Input: A single movie tuple (id, genre, budget, revenue).
# Output: The movie’s return on investment (ROI) ratio (revenue / budget).
#  Assume budget is never zero.
# find_most_profitable_movie(movies):
# Input: The main list of movie tuples.
# Output: The movie_id of the movie with the highest ROI.
#  If there’s a tie, return the movie_id that comes first alphabetically.
# get_movies_in_genre(movies, genre_name):
# Input: The movies list and a string genre_name.
# Output: A list of movie_ids that belong to the specified genre. 
# The list should be sorted alphabetically.
# get_genre_revenue_summary(movies):
# Input: The movies list.
# Logic: Find all unique genres. 
# For each genre, calculate the total box office revenue.
# Output: A list of tuples ('genre_name', total_revenue).
#  This list must be sorted alphabetically by genre name.

def calculate_roi(movie):
        budget = movie[2]
        revenue = movie[3]
        roi = revenue / budget
        return roi

def find_most_profitable_movie(movies):
    best_movie_id = None
    best_roi = -1 
    for movie in movies:
        movie_id = movie[0]
        roi = calculate_roi(movie)
        if roi > best_roi or (roi == best_roi and movie_id < best_movie_id):
            best_roi = roi
            best_movie_id = movie_id
    return best_movie_id

def get_movies_in_genre(movies, genre_name):
    result = []
    for movie in movies:
        if movie[1] == genre_name:
            result.append(movie[0])
    result.sort()
    return result

def get_genre_revenue_summary(movies):
    genres = []
    revenues = []
    for movie in movies:
        if movie[1] in genres:
            index = genres.index(movie[1])
            revenues[index] += movie[3]
        else:
            genres.append(movie[1])
            revenues.append(movie[3])
        genre_summary = []
    for i in range(len(genres)):
        genre_summary.append((genres[i], revenues[i]))
    genre_summary.sort()
    return genre_summary  
      
def analyze_movie_data(movies):
    most_profitable_movie_id = find_most_profitable_movie(movies)
    sci_fi_movie_ids = get_movies_in_genre(movies, 'Sci-Fi')
    genre_summary = get_genre_revenue_summary(movies)
    return (most_profitable_movie_id, sci_fi_movie_ids, genre_summary)

movies = [
    ('M01', 'Sci-Fi', 200, 800),  
    ('M02', 'Comedy', 50, 250),   
    ('M03', 'Sci-Fi', 150, 500), 
    ('M04', 'Action', 250, 700),  
    ('M05', 'Comedy', 30, 150)    
]

result = analyze_movie_data(movies)
print(result)
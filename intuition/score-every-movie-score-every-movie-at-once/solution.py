def get_score(movie, taste):
    score = 0
    for i in range(0, len(taste)):
        score += taste[i] * movie[i]
    return score


def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    scores_list = []
    for movie in movies:
        scores_list.append(get_score(movie, taste))
    return scores_list
from enums.base import JikanEnum


class AnimeQueryOrderBy(JikanEnum):
    MAL_ID = "mal_id"
    TITLE = "title"
    START_DATE = "start_date"
    END_DATE = "end_date"
    EPISODES = "episodes"
    SCORE = "score"
    SCORED_BY = "scored_by"
    RANK = "rank"
    POPULARITY = "popularity"
    MEMBERS = "members"
    FAVORITES = "favorites"

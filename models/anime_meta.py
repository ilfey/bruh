from .base import ListResponse
from .episode import Episode
from enums.forum_query_filter import ForumQueryFilter
from .anime_character import AnimeCharacter
from .anime_picture import AnimePicture
from .anime_staff import AnimeStaff
from .anime_statistics import AnimeStatistics
from .anime_theme import AnimeTheme
from .anime_user_update import AnimeUserUpdate
from .base import JikanObject, StaticListResponse, DataResponse
from .external import External
from .forum import Forum
from .image import SmallImage, Image, LargeImage
from .more_info import MoreInfo
from .news import News
from .recommendation import Recommendation
from .relation import Relation
from .review import Review
from .streaming import Streaming
from .video_episode import VideoEpisode
from .videos import Videos
from utils import Utils

__all__ = ["AnimeImage", "AnimeImages", "AnimeMeta"]


class AnimeImage(SmallImage, Image, LargeImage):
    pass


class AnimeImages(JikanObject):
    webp: AnimeImage
    jpg: AnimeImage


class AnimeMeta(JikanObject):
    mal_id: int | None
    url: str | None
    images: AnimeImages | None
    title: str | None

    async def anime_full(self):
        return Utils.validate(
            await self._client.request(f"/v4/anime/{self.mal_id}/characters"),
            DataResponse[AnimeFull]
        )

    async def characters(self):
        return Utils.validate(
            await self._client.request(f"/v4/anime/{self.mal_id}/characters"),
            ListResponse[AnimeCharacter]
        )

    async def staff(self):
        return Utils.validate(
            await self._client.request(f"/v4/anime/{self.mal_id}/staff"),
            ListResponse[AnimeStaff]
        )

    # Add overload
    async def episodes(self, page: int | None = None):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/episodes",
                Utils.query_dict(page=page)
            ),
            StaticListResponse[Episode]
        )

    async def news(self, page: int | None = None):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/news",
                Utils.query_dict(page=page)
            ),
            StaticListResponse[News]
        )

    async def forum(self, filter_: ForumQueryFilter | None = None):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/news",
                Utils.query_dict(filter=filter_)
            ),
            ListResponse[Forum]
        )

    async def videos(self):
        return Utils.validate(
            await self._client.request(f"/v4/anime/{self.mal_id}/videos"),
            DataResponse[Videos]
        )

    async def videos_episodes(self, page: int | None = None):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/videos/episodes",
                Utils.query_dict(page=page)
            ),
            StaticListResponse[VideoEpisode]
        )

    async def pictures(self):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/videos/episodes",
            ),
            ListResponse[AnimePicture]
        )

    async def statistics(self):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/statistics",
            ),
            DataResponse[AnimeStatistics]
        )

    async def more_info(self):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/moreinfo",
            ),
            DataResponse[MoreInfo]
        )

    async def recommendations(self):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/recommendations",
            ),
            ListResponse[Recommendation]
        )

    async def user_updates(self, page: int | None = None):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/userupdates",
                Utils.query_dict(page=page)
            ),
            StaticListResponse[AnimeUserUpdate]
        )

    async def reviews(self, page: int | None = None, preliminary: bool | None = None, spoilers: bool | None = None):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/reviews",
                Utils.query_dict(page=page, preliminary=preliminary, spoilers=spoilers)
            ),
            StaticListResponse[Review]
        )

    # only in this model
    async def relations(self):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/relations",
            ),
            ListResponse[Relation]
        )

    async def theme_songs(self):
        return Utils.validate(
            await self._client.request(f"/v4/anime/{self.mal_id}/themes"),
            DataResponse[AnimeTheme]
        )

    async def external(self):
        return Utils.validate(
            await self._client.request(f"/v4/anime/{self.mal_id}/external"),
            ListResponse[External]
        )

    # only in this model
    async def streaming(self):
        return Utils.validate(
            await self._client.request(
                f"/v4/anime/{self.mal_id}/streaming",
            ),
            ListResponse[Streaming]
        )

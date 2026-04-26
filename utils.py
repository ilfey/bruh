from typing import Any, overload

class Utils:

    @overload
    @staticmethod
    def validate[Model](
            response: dict[str, Any],
            model: Model,
            context: dict[str, Any] | None = None
    ) -> Model | None:
        ...

    @overload
    @staticmethod
    def validate[Model](
            response_data: list[dict[str, Any]],
            model: Model,
            context: dict[str, Any] | None = None
    ) -> list[Model]:
        ...

    @staticmethod
    def validate[Model](
            response: dict[str, Any] | list[dict[str, Any]],
            model: Model,
            context: dict[str, Any] | None = None
    ) -> list[Model] | Model | None:
        if not response:
            return [] if isinstance(response, list) else None

        return [model.model_validate(item, context=context) for item in response] if isinstance(
            response, list) else model.model_validate(response, context=context)

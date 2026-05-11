from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..component import Component

@dataclass
class ComponentContainer:
    _components: list["Component"] = field(default_factory=list, repr=False)
    _on_change_callbacks: list[Callable[[], None]] = field(default_factory=list, repr=False)

    def append(self, component: "Component") -> None:
        self.extends([component])

    def extends(self, components: Iterable["Component"]) -> None:
        self._components.extend(components)
        self._notify()

    def pop(self) -> "Component":
        popped = self._components.pop()
        self._notify()
        return popped

    def add_listener(self, callback: Callable[[], None]) -> None:
        self._on_change_callbacks.append(callback)

    def _notify(self) -> None:
        for cb in self._on_change_callbacks:
            cb()

    def __iter__(self) -> Iterator["Component"]:
        for component in self._components:
            yield component

    def __len__(self) -> int:
        return len(self._components)

from typing import Annotated, TypeAlias, TypeVar


T = TypeVar("T")
kg: TypeAlias = Annotated[T, "unit:kg"]
kg_per_second_squared: TypeAlias = Annotated[T, "unit:kg.s^-2"]
seconds: TypeAlias = Annotated[T, "unit:s"]
meters: TypeAlias = Annotated[T, "unit:m"]
meters_per_second: TypeAlias = Annotated[T, "unit:m.s^-1"]
joules: TypeAlias = Annotated[T, "unit:kg.m^2.s^-2"]
newtons: TypeAlias = Annotated[T, "unit:kg.m.s^-2"]
scalar: TypeAlias = Annotated[T, "unit:"]

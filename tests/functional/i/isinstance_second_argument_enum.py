"""False positive for functional Enum as the second argument of isinstance.

https://github.com/pylint-dev/pylint/issues/8327
"""

from collections import namedtuple
from enum import Enum, Flag, IntEnum, IntFlag, StrEnum

# Functional Enum API: list, string, tuple, and dict member specs.
Direction = Enum("Direction", ["NORTH", "SOUTH"])
Color = Enum("Color", "RED GREEN BLUE")
Status = Enum("Status", ("OK", "FAIL"))
Priority = Enum("Priority", {"LOW": 1, "HIGH": 2})

# Other enum factories. astroid does not run infer_enum for these, so
# inference is ambiguous and the check stays silent (they are valid types).
Level = IntEnum("Level", ["DEBUG", "INFO"])
Perm = Flag("Perm", ["READ", "WRITE"])
Mode = IntFlag("Mode", ["R", "W"])
Kind = StrEnum("Kind", ["A", "B"])


class Classic(Enum):
    """Class-style enum: inferred as ClassDef, already accepted."""

    X = 1


value = object()

# True negatives: these are classes at runtime.
isinstance(value, Direction)
isinstance(value, Color)
isinstance(value, Status)
isinstance(value, Priority)
isinstance(value, Level)
isinstance(value, Perm)
isinstance(value, Mode)
isinstance(value, Kind)
isinstance(value, Classic)
isinstance(value, (Direction, int))
isinstance(value, Direction | str)

# True positives: second argument is not a class.
isinstance(value, 1)  # [isinstance-second-argument-not-valid-type]
isinstance(value, "Direction")  # [isinstance-second-argument-not-valid-type]
isinstance(value, Classic.X)  # [isinstance-second-argument-not-valid-type]

# FALSE NEGATIVE: Direction.NORTH is uninferable, so the check stays silent
# even though isinstance(value, Direction.NORTH) raises TypeError at runtime.
isinstance(value, Direction.NORTH)


class EnumMeta:
    """A user class that happens to be named EnumMeta is not a type instance."""


user_meta = EnumMeta()
isinstance(value, user_meta)  # [isinstance-second-argument-not-valid-type]

Point = namedtuple("Point", ["x", "y"])
pt = Point(1, 2)
isinstance(value, pt)  # [isinstance-second-argument-not-valid-type]
isinstance(value, Point)
isinstance(value, (1, Direction))  # [isinstance-second-argument-not-valid-type]

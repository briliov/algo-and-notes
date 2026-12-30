from collections.abc import Iterator
from dataclasses import dataclass, replace

users = [
    {'id': 1, 'name': 'Alex', 'is_active': True, 'balance': 1200.0},
    {'id': 2, 'name': 'Bob', 'is_active': False, 'balance': 3000.0},
    {'id': 3, 'name': 'Kate', 'is_active': True, 'balance': 500.0},
]

BONUS: float = 200.0


@dataclass(frozen=True)
class User:
    """Immutable user data structure."""

    id: int
    name: str
    is_active: bool
    balance: float


def user_is_active(user: User) -> bool:
    """Return user active status."""
    return user.is_active


def add_bonus(user: User, bonus: float) -> User:
    """Return a new User instance with added bonus."""
    return replace(user, balance=user.balance + bonus)


def process_users_procedural(
    user_data_list: list[dict],
    bonus: float = BONUS,
) -> float:
    """Add bonus to active users in-place and return total balance."""
    parsed_users: Iterator[User] = (
        User(**user_data) for user_data in user_data_list
    )
    active_users: Iterator[User] = filter(user_is_active, parsed_users)
    active_users_with_bonus: User = map(active_users, add_bonus)
    total_balance = sum([user.balance for user in active_users_with_bonus])
    return total_balance

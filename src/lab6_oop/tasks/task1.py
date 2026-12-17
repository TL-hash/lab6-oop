#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Задание 1 (Вариант 7).

Спортивная команда.

Создайте датакласс Player с полями: имя, амплуа, забитые голы.

Выведите игроков указанного амплуа и отсортируйте их по голам по убыванию.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Player:
    name: str
    role: str
    goals: int


@dataclass
class Team:
    players: List[Player] = field(default_factory=list)

    def add_player(self, player: Player) -> None:
        self.players.append(player)

    def get_by_role(self, role: str) -> List[Player]:
        found = [p for p in self.players if p.role == role]
        return sorted(found, key=lambda p: p.goals, reverse=True)


def print_players(title: str, players: List[Player]) -> None:
    print(title)
    for p in players:
        print(f"  {p.name}, {p.role}, голы: {p.goals}")


if __name__ == '__main__':
    team = Team()
    team.add_player(Player("Иванов", "Нападающий", 12))
    team.add_player(Player("Петров", "Защитник", 2))
    team.add_player(Player("Сидоров", "Нападающий", 18))
    team.add_player(Player("Кузнецов", "Полузащитник", 7))
    team.add_player(Player("Смирнов", "Нападающий", 9))
    team.add_player(Player("Попов", "Полузащитник", 10))
    team.add_player(Player("Орлов", "Вратарь", 0))

    print_players("Все игроки команды:", team.players)
    print()
    print_players("Нападающие (по голам по убыванию):",
                  team.get_by_role("Нападающий"))
    print()
    print_players("Полузащитники (по голам по убыванию):",
                  team.get_by_role("Полузащитник"))
    print()
    print_players("Вратари (по голам по убыванию):",
                  team.get_by_role("Вратарь"))

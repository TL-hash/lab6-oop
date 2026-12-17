import pytest
from lab6_oop.tasks.task1 import Player, Team, print_players


def test_player_creation():
    p = Player("Иванов", "Нападающий", 12)
    assert p.name == "Иванов"
    assert p.role == "Нападающий"
    assert p.goals == 12


def test_player_equality():
    assert Player("Иванов", "Нападающий", 12) == Player("Иванов", "Нападающий", 12)
    assert Player("Иванов", "Нападающий", 12) != Player("Петров", "Защитник", 2)


def test_team_empty():
    team = Team()
    assert team.players == []


def test_team_add_player():
    team = Team()
    p = Player("Иванов", "Нападающий", 12)
    team.add_player(p)
    assert len(team.players) == 1
    assert team.players[0] == p


def test_team_get_by_role_empty():
    team = Team()
    team.add_player(Player("Иванов", "Нападающий", 12))
    assert team.get_by_role("Вратарь") == []


def test_team_get_by_role_sorted():
    team = Team()
    team.add_player(Player("Иванов", "Нападающий", 12))
    team.add_player(Player("Петров", "Защитник", 2))
    team.add_player(Player("Сидоров", "Нападающий", 18))
    team.add_player(Player("Смирнов", "Нападающий", 9))

    forwards = team.get_by_role("Нападающий")
    assert len(forwards) == 3
    assert [p.name for p in forwards] == ["Сидоров", "Иванов", "Смирнов"]
    assert [p.goals for p in forwards] == [18, 12, 9]


def test_team_get_by_role_returns_new_list():
    team = Team()
    team.add_player(Player("Иванов", "Нападающий", 12))
    team.add_player(Player("Сидоров", "Нападающий", 18))
    team.get_by_role("Нападающий")
    # Порядок в исходном списке не должен измениться
    assert team.players[0].name == "Иванов"
    assert team.players[1].name == "Сидоров"


def test_print_players(capsys):
    players = [
        Player("Иванов", "Нападающий", 12),
        Player("Сидоров", "Нападающий", 18),
    ]
    print_players("Нападающие:", players)
    captured = capsys.readouterr().out
    assert "Нападающие:" in captured
    assert "Иванов, Нападающий, голы: 12" in captured
    assert "Сидоров, Нападающий, голы: 18" in captured


def test_print_players_empty(capsys):
    print_players("Никого нет:", [])
    captured = capsys.readouterr().out
    assert "Никого нет:" in captured
    assert "голы" not in captured
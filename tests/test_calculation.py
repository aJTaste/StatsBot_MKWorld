import pytest

from common.calculation import MmrDataError, calc_mmr_deltas


def test_calc_mmr_deltas_normal():
    data = {
        "numPlayers": 2,
        "numTeams": 2,
        "teams": [
            {"rank": 1, "scores": [
                {"playerName": "Player1", "prevMmr": 5000}]},
            {"rank": 2, "scores": [
                {"playerName": "Player2", "prevMmr": 5000}]},
        ],
    }
    assert calc_mmr_deltas(data) == [100, -100]


def test_calc_mmr_deltas_missing_prevmr():
    data = {
        "numPlayers": 2,
        "numTeams": 2,
        "teams": [
            {"rank": 1, "scores": [
                {"playerName": "Player1", "prevMmr": 5000}]},
            {"rank": 2, "scores": [
                {"playerName": "Player2", "prevMmr": 5000}]},
        ],
    }
    del data["teams"][1]["scores"][0]["prevMmr"]

    with pytest.raises(MmrDataError):
        calc_mmr_deltas(data)


def test_calc_mmr_deltas_none_prevmr():
    data = {
        "numPlayers": 2,
        "numTeams": 2,
        "teams": [
            {"rank": 1, "scores": [
                {"playerName": "Player1", "prevMmr": 5000}]},
            {"rank": 2, "scores": [
                {"playerName": "Player2", "prevMmr": 5000}]},
        ],
    }
    data["teams"][1]["scores"][0]["prevMmr"] = None

    with pytest.raises(MmrDataError):
        calc_mmr_deltas(data)

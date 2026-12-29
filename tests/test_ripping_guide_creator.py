from unittest.mock import patch

from ripping_guide import RippingGuide
from ripping_guide_creator import RippingGuideCreator


def make_creator():
    chapters = [
        {"chapter": 1, "length": "00:00:02"},
        {"chapter": 2, "length": "00:10:00"},
        {"chapter": 3, "length": "00:00:02.5"},
        {"chapter": 4, "length": "00:00:01"},
    ]
    creator = RippingGuideCreator({"tracks": [
        {"track": 1, "length": "00:10:05", "chapters": chapters},
        {"track": 2, "length": "00:00:01", "chapters": chapters[-1:]},
    ]})
    creator.guide = RippingGuide({})
    return creator


def test_feature_suggests_chapters_and_accepts_overrides():
    creator = make_creator()
    answers = ["Movie", "1", "", "2", "y", "Other", "1", "1-4", "2", "n"]
    with patch("builtins.input", side_effect=answers):
        creator.get_feature_data()
    assert [f["chapters"] for f in creator.guide.features] == ["2-3", "1-4"]


def test_no_suggestion_requires_manual_chapters():
    creator = make_creator()
    with patch("builtins.input", side_effect=["Short", "2", "", "4", "2", "n"]):
        creator.get_feature_data()
    assert creator.guide.features[0]["chapters"] == "4"


def test_episode_keeps_existing_suggestion():
    creator = make_creator()
    with patch("builtins.input", side_effect=["Series", "1", "1", "1", "", "n"]):
        creator.get_episode_data()
    assert creator.guide.episodes[0]["chapters"] == "2-3"

import pytest

from src.i18n import t_for_locale
from src.i18n.turkish_suffix import apply_turkish_suffixes


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Li Wei, Zhang Han~i yendi", "Li Wei, Zhang Han'ı yendi"),
        ("Zhao Yun~e saldırdı", "Zhao Yun'a saldırdı"),
        ("Bai Su~in kılıcı", "Bai Su'nun kılıcı"),
        ("Mo Ye~i gördü", "Mo Ye'yi gördü"),
        ("Lin Feng~den kaçtı", "Lin Feng'den kaçtı"),
        ("Chen Ping~le konuştu", "Chen Ping'le konuştu"),
        ("Han Li~le konuştu", "Han Li'yle konuştu"),
        ("Elif~de kaldı", "Elif'te kaldı"),
        ("Lü~e verdi", "Lü'ye verdi"),
    ],
)
def test_suffix_follows_vowel_harmony(text, expected):
    assert apply_turkish_suffixes(text) == expected


@pytest.mark.parametrize("text", ["", "no marker", "~20 taş", "a ~ b"])
def test_other_text_is_untouched(text):
    assert apply_turkish_suffixes(text) == text


def test_only_turkish_translations_resolve_the_marker():
    msgid = "{winner} defeated {loser}"
    names = {"winner": "Li Wei", "loser": "Zhang Han"}

    assert t_for_locale(msgid, "tr-TR", **names) == "Li Wei, Zhang Han'ı yendi"
    assert t_for_locale(msgid, "en-US", **names) == "Li Wei defeated Zhang Han"
    assert t_for_locale(msgid, "en-US", winner="Li~e", loser="Zhang Han") == "Li~e defeated Zhang Han"

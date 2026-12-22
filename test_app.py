import pytest
from app import split_text

@pytest.mark.parametrize("text, chunk_size", [
    ("ABCDEFGHIJ", 5),
    ("ABCDEFGHIJKLMNOP", 4),
    ("PYTHONPROGRAMMING", 3),
    ("MACHINELEARNING", 5),
    ("FASTAPIAPPLICATION", 6),
    ("ABCDEFGHIJKLMNO", 10),
])

def test_chunk_size(text, chunk_size):
    chunks = split_text(text, chunk_size)

    for chunk in chunks:
        assert len(chunk) <= chunk_size


def test_number_of_chunks():
    text = "ABCDEFGHIJ"

    chunks = split_text(text, 2)

    assert len(chunks) == 5


def test_single_chunk():
    text = "PYTHON"

    chunks = split_text(text, 10)

    assert len(chunks) == 1


def test_empty_text():
    chunks = split_text("", 5)

    assert len(chunks) == 0


def test_exact_chunk_size():
    text = "ABCDEFGHIJ"

    chunks = split_text(text, 5)

    assert len(chunks) == 2


def test_last_chunk():
    text = "ABCDEFGHIJK"

    chunks = split_text(text, 5)

    assert len(chunks[-1]) == 1
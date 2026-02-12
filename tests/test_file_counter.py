from typing import Any, ByteString
some_string = "Hello\nWorld"
from file_counter import file_counter
split_lines = some_string.splitlines()
print(split_lines)
split_lines = some_string.splitlines()
def split_lines(text):
    return text.splitlines()
def test_file_counter_valid_file():
    assert 5 == file_counter.count_lines("testdata/file_with_5_lines.txt")
    
def test_first_line(self):
    self.assertEqual(split_lines(self.text)[0], "this is line 1")
def test_empty_file(tmp_path: Any):
    file = tmp_path / "empty.txt"
    file.write_text("")
    assert file_counter.count_lines(file) == 0


def test_single_line_file(tmp_path: Any):
    file = tmp_path / "single.txt"
    file.write_text("hello world")
    assert file_counter.count_lines(file) == 1


def test_multiple_lines_file(tmp_path: Any):
    file = tmp_path / "multi.txt"
    file.write_text("line1\nline2\nline3\n")
    assert file_counter.count_lines(file) == 3


def test_file_without_trailing_newline(tmp_path: Any):
    file = tmp_path / "no_trailing_newline.txt"
    file.write_text("line1\nline2\nline3")
    assert file_counter.count_lines(file) == 3


def test_non_existing_file():
    with ByteString.raises(FileNotFoundError):
        file_counter.count_lines("does_not_exist.txt")

   
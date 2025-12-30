def dfa_accepts_ini(filename: str) -> bool:
    """
    ДКА, True, если соответствует паттерну *.ini.
    Состояния:
        начальное S0
        встретили '.' S1
        встретиои '.i' S2
        встретили '.in' S3
        встретили '.ini' S4, принимающее
    """
    state = 0
    for char in filename:
        if state == 0:
            if char == '.':
                state = 1
            else:
                state = 0
        elif state == 1:
            if char == 'i':
                state = 2
            elif char == '.':
                state = 1
            else:
                state = 0
        elif state == 2:
            if char == 'n':
                state = 3
            elif char == '.':
                state = 1
            else:
                state = 0
        elif state == 3:
            if char == 'i':
                state = 4
            elif char == '.':
                state = 1
            else:
                state = 0
        elif state == 4:
            if char == '.':
                state = 1
            else:
                state = 0
        else:
            state = 0
    return state == 4


def find_ini_files(filenames):
    """фильтрация файлов,оставляем только *.ini"""
    return [f for f in filenames if dfa_accepts_ini(f)]


def test_dfa():
    assert dfa_accepts_ini("a.ini") is True
    assert dfa_accepts_ini("comma.ini") is True
    assert dfa_accepts_ini(".ini") is True
    assert dfa_accepts_ini("config_v2.ini") is True
    assert dfa_accepts_ini("a..ini") is True
    assert dfa_accepts_ini("..ini") is True

    assert dfa_accepts_ini("kr.pdf") is False
    assert dfa_accepts_ini("b.doc") is False
    assert dfa_accepts_ini("ini") is False
    assert dfa_accepts_ini(".in") is False
    assert dfa_accepts_ini("a.in") is False
    assert dfa_accepts_ini("a.ini.a") is False
    assert dfa_accepts_ini("a.inix") is False
    assert dfa_accepts_ini("") is False
    assert dfa_accepts_ini(".") is False

    input_files = ["a.ini", "b.doc", "comma.ini", "kr.pdf"]
    expected = ["a.ini", "comma.ini"]
    result = find_ini_files(input_files)
    assert result == expected
    print("тесты пройдены")


def main():
    print("тестирование")
    test_dfa()

    # пример
    files = ["a.ini", "b.doc", "comma.ini", "kr.pdf"]
    print(f"вход: {files}")
    print(f"выход: {find_ini_files(files)}")


if __name__ == "__main__":
    main()

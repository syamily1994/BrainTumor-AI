def reverse_string(word:str)->str:
    """
    Reverses a given string using Python's slice notation
    :param s(str) : The input string to be reversed
    :return: A new string with the characters in reverse order
    """
    return word[::-1]

if __name__ == '__main__':
    s= reverse_string("python")
    print(s)
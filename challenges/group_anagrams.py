def group_anagrams(words: list[str]) -> list[list[str]]:
    anagrams_dict = {}
    for word in words:
        sorted_word = ''.join(sorted(word))
        if sorted_word not in anagrams_dict:
            anagrams_dict.setdefault(sorted_word, [])
        anagrams_dict[sorted_word].append(word)
    return list(anagrams_dict.values())

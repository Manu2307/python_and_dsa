# Problem 2: Word Ladder
#
# Description:
# Given two words (beginWord and endWord) and a dictionary’s word list, find the length of the shortest transformation sequence such that:
# Only one letter can be changed at a time.
# Each transformed word must exist in the word list.
#
# Sample Input:
#  beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
#  Sample Output:
#  5
#  (Sequence: "hit" → "hot" → "dot" → "dog" → "cog")
#


from collections import deque

def word_ladder(begin_word, end_word, word_list):
    word_set = set(word_list)
    if end_word not in word_set:
        return 0
    queue = deque([(begin_word, 1)])
    while queue:
        word, steps = queue.popleft()
        if word == end_word:
            return steps
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                next_word = word[:i] + c + word[i + 1:]
                if next_word in word_set:
                    word_set.remove(next_word)
                    queue.append((next_word, steps + 1))
    return 0

begin_word = "hit"
end_word = "cog"
word_list = ["hot","dot","dog","lot","log","cog"]

print(word_ladder(begin_word, end_word, word_list))



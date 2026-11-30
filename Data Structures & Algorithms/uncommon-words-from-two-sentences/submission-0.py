class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        s1_word_list = s1.split(" ")
        s2_word_list = s2.split(" ")
        dico = {}
        for word in s1_word_list:
            if word in dico:
                dico[word] += 1
            else:
                dico[word] = 0
        for word in s2_word_list:
            if word in dico:
                 dico[word] += 1
            else:
                dico[word] = 0
        res = []
        for key, value in dico.items():
            if value == 0:
                res.append(key)
        return res
        
        
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap={}
        for i,n in enumerate(strs):
            key = "".join(sorted(strs[i]))
            if key in hashMap:
                hashMap[key].append(strs[i])
            else:
                hashMap[key] = [strs[i]]
        return list(hashMap.values())
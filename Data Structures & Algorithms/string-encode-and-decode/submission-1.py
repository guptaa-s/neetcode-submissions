class Solution:

    def encode(self, strs: List[str]) -> str:
        estring=""
        for i in strs:
            estring+=str((len(i)))+("#")+i
        return estring

    def decode(self, s: str) -> List[str]:
        li=[]  
        i=0
        while i<len(s):
            c=i 
            while(s[c]!="#"):
                c+=1
            length=int(s[i:c])
            li.append(s[c+1:length+c+1])
            i = c + 1 + length
        return li

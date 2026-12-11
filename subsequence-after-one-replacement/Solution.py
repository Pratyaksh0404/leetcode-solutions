class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n,m = len(s),len(t)
        pre = [float('inf')]*n
        j = 0
        for i in range(n):
            while j<m and t[j]!=s[i]:
                j += 1
            if j==m:
                break
            pre[i]=j
            j += 1
        if pre[-1]!=float('inf'):
            return True

        su = [-float('inf')]*n
        j = m-1
        for i in range(n-1,-1,-1):
            while j>=0 and t[j]!=s[i]:
                j -= 1
            if j<0:
                break
            su[i]=j
            j -= 1

        for i in range(n):
            l = -1 if i==0 else pre[i-1]
            r = m if i==n-1 else su[i+1]

            if l!=float('inf') and r!=-float('inf') and r-l>1:
                return True

        return False
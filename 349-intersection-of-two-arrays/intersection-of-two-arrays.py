class Solution(object):
    def intersection(self, nums1, nums2):
        '''s1=set(nums1)
        s2=set(nums2)
        result = s1&s2
        return (list(result))



        for i in nums1:
            for i in nums2:
                if i not in result():
                    result.append(i)
        return list ''' 

        res=[]
        for i in nums1:
            for j in nums2:
                if i==j and i not in res:
                    res.append(i)
        return res

        

                
        
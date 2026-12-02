class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        
       
        num = []
        for i in nums1[:m]:   # Only take the first m elements
            num.append(i)
        for i in nums2[:n]:   # Only take the first n elements
            num.append(i)
            
        num.sort()            # Sort num in-place (do not assign to ans)
        nums1[:] = num        # Copy back into nums1 in-place
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
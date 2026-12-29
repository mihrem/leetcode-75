class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        arr_set=set(arr)
        occurrences=[]
        for num in arr_set:
            occurrences.append(arr.count(num))
        return len(occurrences)==len(set(occurrences))
# Minimum Bit Flips to Convert Number.
start = 10
goal = 7
n = start ^ goal
count = 0
for i in range(0, 32):
    if n & (1 << i) != 0:
        count += 1
print(count)


# Single Number | Bit Manipulation
nums = [5, 5, 2, 1, 2, 2, 3, 1, 3]
ans = 0
for i in nums:
    ans = ans ^ i
print(ans)

# subsets

n = [1, 2, 3, 4]
length = len(n)
subsets = 1 << length
res = []

for nums in range(0, subsets):
    lst = []
    for i in range(0, length):
        if nums & (1 << i) != 0:
            lst.append(n[i])
    res.append(lst)
print(res)

# Generate Subsequences with Sum K

nums = [5, 9, 3, 4, 1]
taget = 9


def generateSubsequence(nums, target):
    res = []
    n = len(nums)
    subsets = 1 << n
    for i in range(subsets):
        lst = []
        for j in range(n):
            if i & (1 << j) != 0:
                lst.append(nums[j])
        if sum(lst) == target:
            res.append(lst)
    return res


print(generateSubsequence(nums, taget))


# generate all subsequence using recursion
def solveSubSequence(index, total):
    if target == total:
        return 1
    elif target < total:
        return 0
    if index >= len(nums):
        return 0
    sum = total + nums[index]
    pick = solveSubSequence(index + 1, sum)
    sum = total
    notPick = solveSubSequence(index + 1, sum)
    return pick + notPick


nums = [5, 9, 3, 4, 1]
target = 9
total = 0
result = solveSubSequence(0, total)
print(result)

# generate all the binary string
subset = ["0"] * 3
result = []


def generateAllBinaryString(index, flag, subset, result):
    if index >= len(subset):
        result.append("".join(subset))
        return
    subset[index] = "0"
    generateAllBinaryString(index + 1, True, subset, result)
    if flag == True:
        subset[index] = "1"
        generateAllBinaryString(index + 1, False, subset, result)
        subset[index] = "0"


generateAllBinaryString(0, True, subset, result)
print(result)


def solveSubSequence(index, total, subset):
    if total == 0:
        result.append(subset.copy())
        return
    elif total < 0:
        return
    if index >= len(nums):
        return
    for i in range(index, n):
        if i > index and nums[i] == nums[i - 1]:
            continue
    subset.append(nums[index])
    sums = total - nums[index]
    solveSubSequence(i + 1, sums, subset)
    subset.pop()


# check for a valid palindrome
def checkValidPalindrome(s):
    left, right = 0, len(s) - 1

    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


res = checkValidPalindrome("A man, a plan, a canal: Panama")
print(res)


# generate valid paranthesis


def generateValidParenthesis(index, total):
    if index >= len(subset):
        if total == 0:
            result.append("".join(subset))
        return
    if total < 0 or total > len(subset) // 2:
        return

    subset[index] = "("
    sums = total + 1
    generateValidParenthesis(index + 1, sums)
    sums = total - 1
    subset[index] = ")"
    generateValidParenthesis(index + 1, sums)


subset = [""] * (2 * 3)
result = []
generateValidParenthesis(0, 0)
print(result)

# combination sums problem


def combinationSum1(index, total, subset):
    if sum(subset) == target:
        result.append(subset.copy())
        return
    if index >= len(nums):
        return
    if total > target:
        return
    subset.append(nums[index])
    sums = total + nums[index]
    combinationSum1(index, sums, subset)
    subset.pop()
    sums = total
    combinationSum1(index + 1, sums, subset)


target = 7
result = []
subset = []
nums = [2, 3, 6, 7]
combinationSum1(0, 0, subset)
print(result)

# combination sums problem ||


def combinationSum2(index, total, subset):
    if total == 0:
        result.append(subset.copy())
        return
    if total < 0:
        return
    for i in range(index, len(nums)):
        if i > index and nums[i] == nums[i - 1]:
            continue
        subset.append(nums[i])
        combinationSum2(i + 1, total - nums[i], subset)
        subset.pop()


target = 4
result = []
subset = []
nums = [1, 1, 1, 2, 3]

combinationSum2(0, target, subset)
print(result)

# combination sums problem |||
def combinationSum3(last, total, subset):
    if total == n and len(subset) == total:
        result.append(subset.copy())
        return
    if total > n or len(subset) > total:
        return
    for i in range(last, 10):
        sum = total + i
        subset.append(i)
        combinationSum3(i + 1, sum, subset)
        subset.pop()

target = 4
result = []
subset = []
nums = [1, 1, 1, 2, 3]
combinationSum3(0, target, subset)
print(result)

# generate the combination of the letter from the numbers


def findLetterCombination(index, subset):
    if index >= len(digit):
        result.append("".join(subset))
        return
    for ch in use_map[digit[index]]:
        subset.append(ch)
        findLetterCombination(index + 1, subset)
        subset.pop()


use_map = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz",
}
digit = "46"
result = []
subset = []
findLetterCombination(0, [])
print(result)


# subset sum


def findSubsetSum(index, total):
    if index >= len(nums):
        result.append(total)
        return
    sums = total + nums[index]
    findSubsetSum(index + 1, sums)
    findSubsetSum(index + 1, total)


result = []
nums = [5, 9, 3]
findSubsetSum(0, 0)
print(result)

# N - Queens leetcode problem
n = 4
ans = []
board = ["." * n for _ in range(n)]
leftRow = [0] * n
upperDiagonal = [0] * (2 * n - 1)
lowerDiagonal = [0] * (2 * n - 1)


def findNQueen(col, n, board, ans, leftRow, upperDiagonal, lowerDiagonal):
    if col == n:
        ans.append(board[:])
        return
    for row in range(n):
        if (
            leftRow[row] == 0
            and lowerDiagonal[row + col] == 0
            and upperDiagonal[n - 1 + col - row] == 0
        ):
            board[row] = board[row][:col] + "Q" + board[row][col + 1 :]
            leftRow[row] = 1
            lowerDiagonal[row + col] = 1
            upperDiagonal[n - 1 + col - row] = 1
            findNQueen(col + 1, n, board, ans, leftRow, upperDiagonal, lowerDiagonal)
            board[row] = board[row][:col] + "." + board[row][col + 1 :]
            leftRow[row] = 0
            lowerDiagonal[row + col] = 0
            upperDiagonal[n - 1 + col - row] = 0


findNQueen(0, n, board, ans, leftRow, upperDiagonal, lowerDiagonal)
print(ans)

# Furthest Point From Origin


def moveFurthestPointFromOrigin(moves):
    left = right = blank = 0
    for i in moves:
        if i == "L":
            left += 1
        elif i == "R":
            right += 1
        else:
            blank += 1
    return abs(left - right) + blank


moves = "_R__LL_"
res = moveFurthestPointFromOrigin(moves)
print(res)

# climbing stair problem


def findTheSteps(index, total, subset, count):
    if index >= n:
        if total == 0:
            count += 1
        return
    if total < 0:
        return
    subset.append(1)
    sums = total - subset[index]
    findTheSteps(index + 1, sums, subset, count)
    subset[index] = 2
    sums = total - subset[index]
    findTheSteps(index + 1, sums, subset, count)


n = 5
count = 0
findTheSteps(0, 5, [], 0)
print(count)


# reverse bit leetcode solution
def reverseBit(n):
    res = 0
    for _ in range(32):
        res = (res << 1) | (n & 1)
        n >>= 1
    return res


reverseBit(25)

# rat in the maze

nums = [[0] * 4 for _ in range(4)]
nums[0][0] = 1
nums[1][0] = 1
nums[1][1] = 1
nums[2][0] = 1
nums[2][1] = 1
nums[3][1] = 1
nums[3][2] = 1
nums[3][3] = 1
n = len(nums)
visited = [[0] * 4 for _ in range(4)]
result = []


def ratMaze(row, col, res):
    if row == n - 1 and col == n - 1:
        result.append("".join(res))
        return
    visited[row][col] = 1

    # downward
    if row + 1 < n and nums[row + 1][col] == 1 and not visited[row + 1][col]:
        res.append("D->")
        ratMaze(row + 1, col, res)
        res.pop()

    # left
    if col - 1 >= 0 and nums[row][col - 1] == 1 and not visited[row][col - 1]:
        res.append("L->")
        ratMaze(row, col - 1, res)
        res.pop()

    # right
    if col + 1 < len(visited) and nums[row][col + 1] == 1 and not visited[row][col + 1]:
        res.append("R->")
        ratMaze(row, col + 1, res)
        res.pop()

    # up
    if row - 1 >= 0 and nums[row - 1][col] == 1 and not visited[row - 1][col]:
        res.append("U->")
        ratMaze(row - 1, col, res)
        res.pop()

    visited[row][col] = 0


ratMaze(0, 0, [])
print(result)


# rotate function leetcode solution
# brute force solution
def rotateFunction(nums):
    greatest = 0
    for i in range(len(nums)):
        res = 0
        k = 0
        for j in range(-i, len(nums) - i):
            res += k * nums[j]
            k += 1
        greatest = res if greatest < res else greatest
    return greatest


nums = [100]
ans = rotateFunction(nums)
print(ans)

# optimal solution


def rotateFunction(nums):
    n = len(nums)
    total_sum = sum(nums)

    F = sum(i * num for i, num in enumerate(nums))
    max_val = F

    for k in range(1, n):
        F = F + total_sum - n * nums[-k]
        max_val = max(max_val, F)

    return max_val


# longest substring problem


def longestSubstring(s):
    last_seen = {}
    left = 0
    result = 0

    for right, ch in enumerate(s):
        if ch in last_seen:
            left = max(left, last_seen[ch] + 1)
        last_seen[ch] = right
        result = max(result, right - left + 1)
    return result


s = "tmmzuxt"
a = longestSubstring(s)
print(a)

# rotate the string leetcode problem


def rotatedString(s, goal):
    return len(s) == len(goal) and goal in s + s


s = "abcde"
goal = "deabc"
ans = rotatedString(s, goal)
print(ans)


# largest palindrome leetcode problem


def largestPlaindrome(s):
    # Transform string
    t = "#" + "#".join(s) + "#"
    n = len(t)
    p = [0] * n

    center = 0
    right = 0
    max_len = 0
    max_center = 0

    for i in range(n):
        mirror = 2 * center - i

        if i < right:
            p[i] = min(right - i, p[mirror])

        # Expand around center i
        while (
            i - p[i] - 1 >= 0
            and i + p[i] + 1 < n
            and t[i - p[i] - 1] == t[i + p[i] + 1]
        ):
            p[i] += 1

        # Update center and right boundary
        if i + p[i] > right:
            center = i
            right = i + p[i]

        # Track max palindrome
        if p[i] > max_len:
            max_len = p[i]
            max_center = i

    start = (max_center - max_len) // 2
    return s[start : start + max_len]


s = "cbbd"
res = largestPlaindrome(s)
print(res)


# minimum platforms leetcode problem
def minimumPlatform(arr, dep):
    arr.sort()
    dep.sort()
    platform_needed = 1
    max_platforms = 1
    j = 0
    i = 1
    while i < len(arr) and j < len(dep):
        if arr[i] <= dep[j]:
            platform_needed += 1
            i += 1
        else:
            platform_needed -= 1
            j += 1
        max_platforms = max(max_platforms, platform_needed)
    return max_platforms


ans = minimumPlatform(
    [900, 940, 950, 1100, 1500, 1800], [910, 1200, 1120, 1130, 1900, 2000]
)
print(ans)

# MaximumPathSum leetcode problem


def MaximumPathSum(root):
    maxi = 0

    def solve(node):
        if node is None:
            return 0
        leftSum = solve(node.left)
        if leftSum < 0:
            leftSum = 0
        rightSum = solve(node.right)
        if rightSum < 0:
            rightSum = 0
        maxi = max(maxi, leftSum + rightSum + node.val)
        return max(leftSum, rightSum) + node.val

    solve(root)
    return maxi


# top view of the binary tree


class node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


root = node(3)
root.left = node(2)
root.right = node(9)
root.right.left = node(8)
root.right.right = node(5)
root.left.left = node(4)
root.left.right = node(6)
root.left.left.right = node(1)


# def topView(node):
#     if node is None:
#         return None
#     queue = [(node, 0)]
#     top_view = {}
#     while queue:
#         current_node, line = queue.pop(0)
#         if line not in top_view:
#             top_view[line] = current_node.val
#         if current_node.left:
#             queue.append((current_node.left, line - 1))
#         if current_node.right:
#             queue.append((current_node.right, line + 1))
#     return [top_view[key] for key in sorted(top_view.keys())]


# ans = topView(root)
# print(ans)


# def bottomView(node):
#     if node is None:
#         return None
#     queue = [(node, 0)]
#     bottom_view = {}
#     while queue:
#         current_node, line = queue.pop(0)
#         bottom_view[line] = current_node.val
#         if current_node.left:
#             queue.append((current_node.left, line - 1))
#         if current_node.right:
#             queue.append((current_node.right, line + 1))
#     return [bottom_view[key] for key in sorted(bottom_view.keys())]


# ans = bottomView(root)
# print(ans)


def RightView(root):
    def solve(node, level, ans):
        if node is None:
            return
        if len(ans) == level:
            ans.append(node.val)
        if node.right:
            solve(node.right, level + 1, ans)
        if node.left:
            solve(node.left, level + 1, ans)
    ans=[]
    solve(root, 0, ans)
    return ans

ans = RightView(root)
print(ans)


def missingMultiple(nums, k):
    hs =set(nums)
    for num in range(k,101,k):
        if num not in hs:
            return num

ans = missingMultiple([8,2,3,4,6],2)
print(ans)

def solve(subseq,index,total):
    if index >= len(lst):
        if target == total:
            result.append(subseq.copy())
        return
    subseq.append(lst[index])
    total += lst[index]
    solve(subseq,index+1,total)
    val = subseq.pop()
    total -= val
    solve(subseq,index+1,total)
    return

lst = [5,9,3,4,1]
result = []
target=9
solve([],0,0)
print(result)

def solve(subseq,index,total):
    if index >= len(lst):
        if target == total:
            result.append(subseq.copy())
            return  True
        return
    subseq.append(lst[index])
    total += lst[index]
    if solve(subseq,index+1,total):
        return True
    val = subseq.pop()
    total -= val
    if solve(subseq,index+1,total):
        return True
    return  False

lst = [5,9,3,4,1]
target=4
result=[]
ans = solve([],0,0)
print(ans,result)

def backtrack(flag,nums,index):
    if index >= len(nums):
        result.append("".join(nums))
        return
    nums[index] = "0"
    backtrack(True,nums,index+1)
    if flag == True:
        nums[index]= "1"
        backtrack(False,nums,index+1)
        nums[index]="0"

nums=[0]*3
result=[]
backtrack(True,nums,0)

print(result)

def myPow(x,n):
    if n == 0:
        return 1
    if n < 0:
        return 1 / myPow(x, -n)
    half = myPow(x, n // 2)
    if n % 2 == 0:
        return half * half
    else:
        return half * half * x

ans = myPow(2.00000,10)
print(ans)

def solve(res,total,index):
    if index >= 6:
        if total == 0:
            result.append("".join(res))
        return
    if total < 0 or total >3:
        return
    res[index]="("
    solve(res,total+1,index+1)
    res[index]=")"
    solve(res,total-1,index+1)

result=[]
brackets=[""]*6
solve(brackets,0,0)
print(result)

def backtrack(res,index,sum):
    if index >=len(nums) or sum < 0:
        return
    if sum == 0:
        result.append(res.copy())
        return
    res.append(nums[index])
    sum -= nums[index]
    backtrack(res,index,sum)
    sum += nums[index]
    res.pop()
    backtrack(res,index+1,sum) 

nums = [2,3,6,7]
target=7
result=[]
backtrack([],0,7)
print(result)

def isPowerOfThree(n):
    if n <= 0:
        return False
    if n == 1:
        return True
    if n % 3 != 0:
        return False
    return isPowerOfThree(n // 3)

ans = isPowerOfThree(27)
print(ans)

def fib(n):
    if n==1:
        return 1
    if n==0:
        return 0
    return fib(n-1)+fib(n-2)

ans = fib(8)
print(ans)

def solve(val,index):
    if index >= len(lst) or len(val)>3:
        return
    if len(val) == 3 and int(val)%2==0:
        result.append(int(val.copy()))
        return
    val += str(lst[index])
    solve(val,index+1)
    val = val[:-1]
    solve(val,index+1)

lst = [2,1,3,0]
result = []
solve("",0)
print(result)

def letterCombination(index,digits,subset):
    if index >= len(digits):
        result.append("".join(subset))
        return
    for ch in use_map[digits[index]]:
        subset.append(ch)
        letterCombination(index+1,digits,subset)
        subset.pop()

use_map = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz",
}
result=[]
letterCombination(0,"46",[])
print(result)

def solve(n):
    result = [["."] * n for _ in range(n)]
    rows = set()
    diag1 = set()
    diag2 = set()
    def backtrack(col):
        if col == n:
            return True
        for row in range(n):
            if (
                row not in rows
                and row - col not in diag1
                and row + col not in diag2
            ):
                result[row][col] = "Q"
                rows.add(row)
                diag1.add(row - col)
                diag2.add(row + col)
                if backtrack(col + 1):
                    return True
                result[row][col] = "."
                rows.remove(row)
                diag1.remove(row - col)
                diag2.remove(row + col)
        return False
    backtrack(0)
    return ["".join(row) for row in result]
ans = solve(4)
print(ans)

def minAddToMakeValid(s):
    closeNeeded=0
    add=0
    for ch in s:
        if ch == "(":
            closeNeeded+=1
        else:
            if closeNeeded > 0:
                closeNeeded -= 1
            else:
                add += 1
    return add + closeNeeded

print(minAddToMakeValid("())("))

def minOperations(nums):
    n = len(nums)
    zero = nums.index(0)
    def check(step):
        for i in range(1, n):
            prev = (zero + (i - 1) * step) % n
            curr = (zero + i * step) % n
            if nums[prev] > nums[curr]:
                return False
        return True
    ans = float("inf")
    if check(1):
        ans = min(ans, zero)
        ans = min(ans, n - zero + 2)
    if check(-1):
        ans = min(ans, zero + 2)
        ans = min(ans, n - zero)
    return -1 if ans == float("inf") else ans
print(minOperations([1,0,2]))

def reverseWords(s):
    return " ".join(s.split()[::-1])
    # res=""
    # temp = ""
    # for i in range(len(s)):
    #     if s[i] == " ":
    #         res = temp+s[i]+res
    #         temp=""
    #         continue
    #     temp += s[i]
    # return temp+" "+res
print(reverseWords("i am raunak sharma"))

def largestOddNumber(num):
    for i in range(len(num)-1,-1,-1):
        if int(num[i])%2!=0:
            return num[:i+1]
    return ""
print(largestOddNumber("35427"))

def isIsomorphic(s,t):
    hashmapStoT = {}
    hashmapTtoS = {}
    for a, b in zip(s, t):
        if a in hashmapStoT and hashmapStoT[a] != b:
            return False
        if b in hashmapTtoS and hashmapTtoS[b] != a:
            return False
        hashmapStoT[a] = b
        hashmapTtoS[b] = a
    return True
print(isIsomorphic("badc","baba"))

def isAnagram(s,t):
    if len(s) != len(t):
        return False
    look = {}
    for i in s:
        look[i] = look.get(i,0)+1
    for i in t:
        if i not in look or look[i]==0:
            return False
        look[i]-=1
    return True
print(isAnagram("rat", "car"))

def frequencySort(s):
    hashmap = {}
    res=""
    for i in s:
        hashmap[i] = hashmap.get(i,0)+1
    sorted_hash = sorted(hashmap.items(),key=lambda x :(-x[1],x[0]))
    for ch,freq in sorted_hash:
        res+= freq*ch
    return res

print(frequencySort("tree"))

def minMoves(nums):
    maxi = max(nums)
    return sum(maxi-num for num in nums)
print(minMoves([2,1,3]))

def findTheDistanceValue(arr1,arr2,d):
    count=0
    for i in range(len(arr1)):
        valid = True
        for j in range(len(arr2)):
            if abs(arr1[i]-arr2[j]) <= d:
                valid= False
                break
        if valid:
            count+=1
    return count
print(findTheDistanceValue([4,5,8],[10,9,1,8],2))

def countServers(n, logs, x, queries):
    result=[]
    for query in queries:
        count = n
        hash_map= {}
        for id,time in logs:
            if query-x <= time <= query:
                if id not in hash_map:
                    hash_map[id]=1
                    count-=1
        result.append(count)
    return result

print(countServers(3,[[2,4],[2,1],[1,2],[3,1]],2,[3,4]))

def nextPermutation(nums):
    n = len(nums) - 1
    right = n
    while right > 0 and nums[right] <= nums[right-1]:
        right -= 1
    if right > 0:
        pivot = right - 1
        for i in range(n, pivot, -1):
            if nums[i] > nums[pivot]:
                nums[i], nums[pivot] = nums[pivot], nums[i]
                break
    left = right
    r = n
    while left < r:
        nums[left], nums[r] = nums[r], nums[left]
        left += 1
        r -= 1

def climbStairs(n,costs):
    def Recurrsion(i):
        if i == n:
            return 0
        min1 = float("inf")
        min2 = float("inf")
        min3 = float("inf")
        if i+1 <= n:
            min1 = costs[i] + 1**2 + Recurrsion(i+1)
        if i+2 <= n:
            min2 = costs[i+1] + 2**2 + Recurrsion(i+2)
        if i+3 <= n:
            min3 = costs[i+2] + 3**2 + Recurrsion(i+3)
        return min(min1, min2, min3)

    dp = [-1 for _ in range(n)]
    def Memoization(i):
        if i == n:
            return 0
        if dp[i] != -1:
            return dp[i]
        min1 = float("inf")
        min2 = float("inf")
        min3 = float("inf")
        if i+1 <= n:
            min1 = costs[i] + 1**2 + Recurrsion(i+1)
        if i+2 <= n:
            min2 = costs[i+1] + 2**2 + Recurrsion(i+2)
        if i+3 <= n:
            min3 = costs[i+2] + 3**2 + Recurrsion(i+3)
        dp[i] =  min(min1, min2, min3)
        return dp[i]

    def Tabulation():
        dp = [0 for _ in range(n+1)]
        dp[n]=0
        for i in range(n-1,-1,-1):
            min1 = float("inf")
            min2 = float("inf")
            min3 = float("inf")
            if i+1 <= n:
                min1 = costs[i] + 1**2 + dp[i+1]
            if i+2 <= n:
                min2 = costs[i+1] + 2**2 + dp[i+2]
            if i+3 <= n:
                min3 = costs[i+2] + 3**2 + dp[i+3]
            dp[i] =  min(min1, min2, min3)
        return dp[0]

    def SpaceOptimization():
        next1 = 0
        next2 = 0
        next3 = 0
        for i in range(n-1, -1, -1):
            min1 = costs[i] + 1 + next1
            min2 = float("inf")
            min3 = float("inf")
            if i+2 <= n:
                min2 = costs[i+1] + 4 + next2
            if i+3 <= n:
                min3 = costs[i+2] + 9 + next3
            curr = min(min1, min2, min3)
            next3 = next2
            next2 = next1
            next1 = curr
        return next1
    return SpaceOptimization()
print(climbStairs(4,[1,2,3,4]))

def minimumCost(cost1, cost2, costBoth, need1, need2):
    both = min(need1, need2)
    cost_a = both * min(costBoth, cost1 + cost2)+(need1 - both) * cost1+(need2 - both) * cost2
    cost_b = max(need1, need2) * costBoth
    return min(cost_a, cost_b)
print(minimumCost(3,2,1,3,2))

def search(nums,target):
    low = 0
    high = len(nums) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if nums[mid] == target:
            return True
        elif nums[low] <= nums[mid]:
            if nums[low] <= target < nums[mid]:
                high = mid-1
            else:
                low = mid + 1
        else:
            if nums[mid] < target <= nums[high]:
                low = mid + 1
            else:
                high = mid-1
    return False

print(search([2,5,6,7,8,1,2],8))

def minimumSumSubarray(nums,l,r):
    if l > len(nums) > r:
        return 0
    window_sum1 = sum(nums[:l])
    window_sum2 = sum(nums[:r])
    min_sum1 = window_sum1
    min_sum2 = window_sum2
    for right in range(l, len(nums)):
        window_sum1 += nums[right] - nums[right-l]
        min_sum1 = min(abs(min_sum1), abs(window_sum1))
    for right in range(r, len(nums)):
        window_sum2 += nums[right] - nums[right-r]
        min_sum2 = min(abs(min_sum2), abs(window_sum2))
    print(min_sum1,min_sum2)
    return max(min_sum1,min_sum2)

print(minimumSumSubarray([-2, 2, -3, 1],2,3))

def generate(numRows):
    res = []
    for i in range(numRows):
        curr = [1] * (i + 1)
        for j in range(1, i):
            curr[j] = res[i-1][j-1] + res[i-1][j]
        res.append(curr)
    return res
print(generate(5))

def getRow(rowIndex):
    res = []
    for i in range(rowIndex+1):
        curr = [1] * (i + 1)
        for j in range(1, i):
            curr[j] = res[i-1][j-1] + res[i-1][j]
        res.append(curr)
    return res[rowIndex]
print(getRow(3))

def minChanges(s):
    changes = 0
    for i in range(len(s)-1):
        if s[i] != s[i+1]:
            changes += 1
    return changes

print(minChanges("0000"))

def minimizeSum(nums):
    n = len(nums)-1
    if len(nums) <= 3:
        return 0
    nums.sort()
    return min(nums[n]-nums[2],nums[n-2]-nums[0],nums[n]-nums[1],nums[n-1] - nums[0])

print(minimizeSum([9,2, 3]))

def isMatch(s,p):
    m, n = len(s), len(p)
    prev = [False] * (n + 1)
    prev[0] = True
    for j in range(2, n + 1):
        if p[j-1] == '*':
            prev[j] = prev[j-2]
    for i in range(1, m + 1):
        curr = [False] * (n + 1)
        for j in range(1, n + 1):
            if p[j-1] == '.' or p[j-1] == s[i-1]:
                curr[j] = prev[j-1]
            elif p[j-1] == '*':
                curr[j] = curr[j-2]
                if p[j-2] == '.' or p[j-2] == s[i-1]:
                    curr[j] = curr[j] or prev[j]
        prev = curr
    return prev[n]

print(isMatch("abbb","ab*"))


def findSubtreeSizes(parent, s):
    n = len(parent)
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)
    adj = [[] for _ in range(n)]
    last = {}
    def build(node):
        ch = s[node]
        new_parent = last.get(ch, parent[node])
        if node != 0:
            adj[new_parent].append(node)
        previous = last.get(ch)
        last[ch] = node
        for child in children[node]:
            build(child)
        if previous is None:
            del last[ch]
        else:
            last[ch] = previous
    build(0)
    ans = [1] * n
    def dfs(node):
        for child in adj[node]:
            dfs(child)
            ans[node] += ans[child]
    dfs(0)
    return ans

print(findSubtreeSizes([-1,0,0,1,1,1],"abaabc"))

def checkString(s):
    return "ba" not in s

print(checkString("bbb"))

class ProductOfNumbers:

    def __init__(self):
        self.ans = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.ans = [1]
        else:
            self.ans.append(self.ans[-1]*num)

    def getProduct(self, k: int) -> int:
        if k >= len(self.ans):
            return 0
        return self.ans[-1] // self.ans[-k-1]


obj = ProductOfNumbers()
obj.add(3);        
obj.add(0);    
obj.add(2);       
obj.add(5);        
obj.add(4);  
param_2 = obj.getProduct(4)
print(param_2)

import math
def maxLength(nums):
    n = len(nums)
    maxi = 0

    for left in range(n):
        gcd = nums[left]
        lcm = nums[left]
        product = 1

        for right in range(left, n):
            product *= nums[right]
            gcd = math.gcd(gcd, nums[right])
            lcm = math.lcm(lcm, nums[right])

            if product == gcd * lcm:
                maxi = max(maxi, right - left + 1)

    return maxi

print(maxLength([2, 3, 4, 5, 6]))

def smallestUniqueSubarray(nums):
    hashMap = {nums[0]:1}
    for i in range(1,len(nums)):
        hashMap[nums[i]] = hashMap.get(nums[i],0)+1
        hashMap[(nums[i-1],nums[i])] = hashMap.get((nums[i-1],nums[i]),0)+1
    mini=float("inf")
    for i in hashMap:
        if mini > hashMap[i]:
            mini = hashMap[i]
            ans = i
    return ans if isinstance(ans,int) else len(ans)

print(smallestUniqueSubarray([1,1,2,2,1]))

def stoneRemovalGame(n):
    if n < 10:
        return False
    for i in range(10,3,-1):
        if n < i:
            if i % 2 == 0:
                return False
            else:
                return True
        n-=i

print(stoneRemovalGame(1))

def maximumSaleItems(items, budget):
    n = len(items)
    def recursion(index,budgets):
        if index == n:
            return 0
        price = items[index][1]
        factor= items[index][0]
        no_of_copies = budgets//price
        max_items = 0
        for copies in range(no_of_copies+1):
            free_copies = 0
            remaining = budgets-(copies*price)
            if copies > 0:
                for j in range(n):
                    if items[j][0] % factor == 0 and j != index:
                        free_copies += 1  
            current = free_copies + copies + recursion(index+1,remaining)
            max_items = max(max_items,current)            
        return max_items

    dp = dp = [[-1] * (budget + 1) for _ in range(n)]
    def memoization(index,budgets):
        if index == n:
            return 0
        if dp[index][budgets]!=-1:
            return dp[index][budgets]
        price = items[index][1]
        factor= items[index][0]
        no_of_copies = budgets//price
        max_items = 0
        for copies in range(no_of_copies+1):
            free_copies = 0
            remaining = budgets-(copies*price)
            if copies > 0:
                for j in range(n):
                    if items[j][0] % factor == 0 and j != index:
                        free_copies += 1  
            current = free_copies + copies + memoization(index+1,remaining)
            max_items = max(max_items,current)            
        dp[index][budgets] = max_items
        return dp[index][budgets]

    def tabulation(items,budgets):
        dp = [[0] * (budgets + 1) for _ in range(n + 1)]
        for index in range(n - 1, -1, -1):
            price = items[index][1]
            factor = items[index][0]
            for b in range(budgets + 1):
                no_of_copies = b // price
                max_items = 0
                for copies in range(no_of_copies + 1):
                    free_copies = 0
                    remaining = b - copies * price
                    if copies > 0:
                        for j in range(n):
                            if items[j][0] % factor == 0 and j != index:
                                free_copies += 1
                    current = free_copies + copies + dp[index + 1][remaining]
                    max_items = max(max_items, current)
                dp[index][b] = max_items
        return dp[0][budgets]
        
    def spaceOptimization(items,budget):
        n = len(items)
        free = [0] * n
        for i in range(n):
            for j in range(n):
                if i != j and items[j][0] % items[i][0] == 0:
                    free[i] += 1
        prev = [0] * (budget + 1)
        for i in range(n):
            price = items[i][1]
            bonus = free[i] + 1
            curr = [0] * (budget + 1)
            for b in range(budget + 1):
                curr[b] = prev[b]
                if b >= price:
                    curr[b] = max(
                        curr[b],
                        prev[b - price] + bonus
                    )
                    curr[b] = max(
                        curr[b],
                        curr[b - price] + 1
                    )
            prev = curr
        return prev[budget]
    
    return spaceOptimization(items,budget)

print(maximumSaleItems([[6,2],[2,6],[3,4]],9))

def maxArea(height):
    left = 0
    right = len(height) - 1
    maxi = 0
    while left < right:
        area = (right - left) * min(height[left], height[right])
        maxi = max(maxi, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return maxi

print(maxArea([1,1]))

def resultingString(s):
    stack = []
    for ch in s:
        if stack and (abs(ord(stack[-1])-ord(ch))==1
         or {stack[-1],ch}=={'a','z'}):
            stack.pop()
        else:
            stack.append(ch)
    return "".join(stack)
        
print(resultingString("zadb"))

def replaceDigits(s):
    res=""
    for ch in range(len(s)):
        if ch%2!=0:
            res+=chr(ord(s[ch-1])+int(s[ch]))
            continue
        res+=s[ch]
    return res

print(replaceDigits("a1b2c3d4e"))

def countPyramids(grid):
    m, n = len(grid), len(grid[0])
    def count(grid):
        dp = [row[:] for row in grid]
        ans = 0
        for r in range(m - 2, -1, -1):
            for c in range(1, n - 1):
                if grid[r][c] == 1:
                    dp[r][c] = 1 + min(dp[r + 1][c - 1],dp[r + 1][c],dp[r + 1][c + 1])
                    ans += dp[r][c] - 1
        return ans
    normal = count(grid)
    inverted = count(grid[::-1])
    return normal + inverted

print(countPyramids([[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]))

def longestSubarray(nums):
    n = len(nums)
    if n <= 2:
        return n
    left = [0] * n
    right = [0] * n

    for i in range(n):
        left[i] = 1
        right[i] = 1
    for i in range(1, n):
        if nums[i] >= nums[i-1]:
            left[i] = left[i-1] + 1
    for i in range(n-2, -1, -1):
        if nums[i] <= nums[i+1]:
            right[i] = right[i+1] + 1

    ans = max(left)
    for i in range(n):
        l = left[i-1] if i > 0 else 0
        r = right[i+1] if i < n-1 else 0
        if i == 0 or i == n-1:
            ans = max(ans, l + r + 1)
        elif nums[i-1] <= nums[i+1]:
            ans = max(ans, l + r + 1)
        else:
            ans = max(ans, max(l, r) + 1)
    return min(ans, n)

print(longestSubarray([1,2,3,1,2,4,5,6,7,8,2]))

def multiply(num1, num2):
    if num1 == "0" or num2 == "0":
        return "0"

    n1 = len(num1)
    n2 = len(num2)
    result = [0] * (n1 + n2)

    for i in range(n1 - 1, -1, -1):
        for j in range(n2 - 1, -1, -1):
            mul = int(num1[i]) * int(num2[j])
            total = mul + result[i + j + 1]
            result[i + j + 1] = total % 10
            result[i + j] += total // 10
    return ''.join(map(str, result)).lstrip('0')

print(multiply("123", "456"))

def isPrefixString(s, words):
    word = ""
    for w in words:
        word += w
        if word == s:
            return True
        if len(word) >= len(s):
            return False
    return False

print(isPrefixString("iloveleetcode",["i","love","leetcode","apples"]))

def subArrayRanges(nums):
    n = len(nums)
    def calculate(is_max):
        stack = []
        total = 0
        for i in range(n + 1):
            while stack and (
                i == n or
                (nums[stack[-1]] < nums[i] if is_max
                 else nums[stack[-1]] > nums[i])
            ):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                right = i
                total += nums[mid] * (mid - left) * (right - mid)
            stack.append(i)
        return total
    return calculate(True) - calculate(False)
print(subArrayRanges([1,2,3]))

def groupAnagrams(strs):
    hashmap = {}
    for word in strs:
        key = "".join(sorted(word))
        if key not in hashmap:
            hashmap[key] = []
        hashmap[key].append(word)
    return list(hashmap.values())
print(groupAnagrams(["eat","tea","tan","ate","nat","bat"]))

from collections import Counter
def minDeletion(s, k):
    words = sorted(Counter(s).values())
    n = len(words)
    return sum(words[:n-k]) if n > k else 0

print(minDeletion("uxyhf",7))

def findMaxAverage(nums, k):
    n = len(nums)
    if n==1:
        return float(nums[0])

    total = sum(nums[:k])
    maxi = total/k

    left = 0
    right = k

    while right < n:
        total = total+nums[right]-nums[left]
        maxi = max(maxi,total/k)
        right+=1
        left+=1
        
    return maxi
print(findMaxAverage([],4))

def bulbSwitch(n):
    # nums = [True]*n
    # for i in range(2,n):
    #     for j in range(i,n,i):
    #         if i == 2:
    #             if j%2==0:
    #                 nums[j]=False
    #         else:
    #             nums[j]= not nums[j]
                
    # return sum(nums)
    return int(n**0.5)
print(bulbSwitch(10))

def toggleLightBulbs(bulbs):
    hashmap = {}
    for i in range(len(bulbs)):
        hashmap[bulbs[i]] = hashmap.get(bulbs[i],0)+1
    res = []
    for i in hashmap:
        if hashmap[i] % 2 != 0:
            res.append(i)
    return res

print(toggleLightBulbs([10,10]))

def minLights(lights):
    n = len(lights)
    diff = [0] * (n + 1)
    for i, v in enumerate(lights):
        if v > 0:
            left = max(0, i - v)
            right = min(n - 1, i + v)

            diff[left] += 1
            diff[right + 1] -= 1

    mini = 0
    count = 0
    coverage = 0
    for i in range(n):
        coverage += diff[i]
        if coverage == 0:
            count += 1
            if count == 3:
                mini += 1
                count = 0
        else:
            if count > 0:
                mini += 1
                count = 0
    if count > 0:
        mini += 1
    return mini

print(minLights([0,0,0,2,0,3,0,0]))

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def swapPairs(head):
    if not head or not head.next:
        return head

    node1 = head
    head = head.next
    node2 = head
    prev = None

    while node1 and node2:
        temp = node2.next
        node1.next, node2.next = temp, node1
        if prev:
            prev.next = node2
        prev = node1
        node1 = temp
        if node1:
            node2 = node1.next
    return head
print(swapPairs())

def kthDistinct(arr,k):
    hashmap = {}
    for ch in arr:
        hashmap[ch] = hashmap.get(ch, 0) + 1
    distinctArr = [ch for ch in arr if hashmap[ch] == 1]
    if len(distinctArr) < k:
        return ""
    return distinctArr[k - 1]

print(kthDistinct(["d","b","c","b","c","a"],2))

def firstBadVersion(n):
    low, high = 1, n
    while low < high:
        mid = low + (high - low) // 2
        if isBadVersion(mid):
            high = mid
        else:
            low = mid + 1
    return low

def secondHighest(s):
    maxi = -1
    second = -1

    for ch in s:
        if ch.isdigit():
            num = int(ch)
            if num > maxi:
                second = maxi
                maxi = num
            elif maxi > num > second:
                second = num
    return second

print(secondHighest("987654"))
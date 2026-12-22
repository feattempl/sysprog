from collections import deque

def build_tree(root):
    if not root or root[0] is None:
        return None
    vals = root
    nodes = [None] * len(vals)
    nodes[0] = TreeNode(vals[0])
    q = deque([0])
    i = 1
    while q and i < len(vals):
        idx = q.popleft()
        if i < len(vals) and vals[i] is not None:
            nodes[idx].left = TreeNode(vals[i])
            nodes[i] = nodes[idx].left
            q.append(i)
        i += 1
        if i < len(vals) and vals[i] is not None:
            nodes[idx].right = TreeNode(vals[i])
            nodes[i] = nodes[idx].right
            q.append(i)
        i += 1
    return nodes[0]

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def closest_values(root, queries):
    vals = []
    stack = [root] if root else []
    while stack:
        node = stack.pop()
        vals.append(node.val)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    vals.sort()

    import bisect
    res = []
    for q in queries:
        pos = bisect.bisect_left(vals, q)

        # min_i: наибольшее значение <= q
        if pos < len(vals) and vals[pos] == q:
            min_i = q
        elif pos > 0:
            min_i = vals[pos - 1]
        else:
            min_i = -1

        # max_i: наименьшее значение >= q
        if pos < len(vals):
            max_i = vals[pos]
        else:
            max_i = -1

        res.append([min_i, max_i])
    return res

root1 = [6,2,13,1,4,9,15,None,None,None,None,None,None,None,14]
queries1 = [2,5,16]
print(closest_values(build_tree(root1), queries1))  # [[2,2],[4,6],[15,-1]]

root2 = [4,None,9]
queries2 = [3]
print(closest_values(build_tree(root2), queries2))  # [[-1,4]]
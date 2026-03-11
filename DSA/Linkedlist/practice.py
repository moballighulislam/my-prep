def find_kth_from_end(ll, k):

    slow = ll.head
    fast = ll.head

    # fast ko k steps aage bhejo
    for i in range(k):
        if fast is None:
            return None
        fast = fast.next

    # dono ko ek saath move karo
    while fast:
        slow = slow.next
        fast = fast.next

    return slow


ll = 1,2,3,4,5,6
k = 2
print(find_kth_from_end(ll,k))

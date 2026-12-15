/**
 * Definition for singly-linked list.
 * type ListNode struct {
 *     Val int
 *     Next *ListNode
 * }
 */

func hasCycle(head *ListNode) bool {
	for head != nil {
		if head.Val == 1001 {
			return true
		}
		head.Val = 1001
		head = head.Next
	}
	return false
}

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:

        # should we convert students into a linked list or can we do this with arr?
        # 0th index is the front of the queue and the stack
        # so we need to remove the 0th index, can use del arr[0]

        # to move the student to the back of the queue, can use queue.append(student)
        # del queue[0]


        # iterate through the queue
        counter = 0

        while True:
            if students[0] == sandwiches[0]:
                #remove top of stack, remove top of queue
                del students[0]
                del sandwiches[0]
                # reset counter
                counter = 0
            else:
                # move the student to the back of the queue, do nothing to the stack
                students.append(students[0])
                del students[0]
                counter+=1
            #if counter == size(queue/stack):
            if counter == len(students):
                break
        
        return counter
        
class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack=[]

        for ast in asteroids:
            temp=True

            while len(stack)>0 and ast<0 and stack[-1]>0:
                top=stack[-1]
                size=-ast

                if top<size:
                    stack.pop()
                elif top==size:
                    stack.pop()
                    temp=False
                    break
                else:
                    temp=False
                    break

            if temp:
                stack.append(ast)

        return stack
class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack=[]

        for ast in asteroids:
            sleep=True

            while len(stack)>0 and ast<0 and stack[-1]>0:
                top=stack[-1]
                size=-ast

                if top<size:
                    stack.pop()
                elif top==size:
                    stack.pop()
                    sleep=False
                    break
                else:
                    sleep=False
                    break

            if sleep:
                stack.append(ast)

        return stack
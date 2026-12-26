class Solution:
    def reorderLogFiles(self, logs: list[str]) -> list[str]:
        def compare(log):
            id,cont=log.split(" ",1)
            if cont[0].isalpha():
                return (0,cont,id)
            else:
                return(1,)

        logs.sort(key=compare)
        return logs
        
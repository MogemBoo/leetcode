def longestPalindrom(s:str)->str:

    result = ""
    maximum_length = 0
    for i in range(len(s)):
        l, r = i, i
        while (l >= 0 and r<len(s)) and s[l] == s[r]:
            palindr = s[l:r+1]
            if(len(palindr) > maximum_length):
                result = palindr
                maximum_length = len(palindr) 
            l -= 1
            r += 1

    for i in range(len(s)):
        l, r = i, i+1
        while(l>= 0 and r < len(s)) and s[l] == s[r]:
            palindr = s[l:r+1]
            if len (palindr) > maximum_length:
                result = palindr
                maximum_length = len(palindr)
            l -= 1
            r += 1

            

    return result



if __name__ == "__main__":
    string = input("enter a string")
    result = longestPalindrom(string)
    print(result)
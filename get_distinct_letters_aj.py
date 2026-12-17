def get_distinct_letters(str1,str2):
   return sorted(set(str1)^set(str2))



print(get_distinct_letters("hello","world"))

def process_tags(tags_string, delimeter=","):
   clean_tags = []
   tags_string = tags_string.split(delimeter)
   for tag in tags_string:
     tag.strip(" !--")
     clean_tags.append(tag.strip(" !--"))
   result = " # ".join(clean_tags)
   return result
tags_string = " python, data science! , --machine learning "
process_tags(tags_string)
print(process_tags(tags_string))
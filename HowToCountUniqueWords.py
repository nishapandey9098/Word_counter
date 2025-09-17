import os
import string


if __name__ == "__main__":
    path_to_txt = os.path.abspath(os.path.join("./", "my_file1.txt"))
    
    text = ""
    with open(path_to_txt, "r", encoding="utf-8") as stream:
        text = stream.read()
        
    print("_" * 80) 
    
    #data cleanup
    text = text.lower()
    for val in string.punctuation:
        if val not in ("'", "!"):
            text = text.replace(val, "")
     
    words = text.split()
    print('words: ', words, "\n")
    print ('word count: ', len(words))
    print("_" * 80)   
    
    #count unique words
    words = set(words)
    print("unique words: ", words, "\n")
    print("unique word count: ", len(words))
    print("_" * 80)
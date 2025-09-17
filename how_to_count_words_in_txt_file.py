import os


if __name__ == "__main__":
    path_to_txt = os.path.abspath(os.path.join("./", "my_file1.txt"))
    
    text = ""
    with open(path_to_txt, "r", encoding="utf-8") as stream:
        text = stream.read()
        
    words = text.split()
    print('words: ', words)
    
    print ('word count: ', len(words))
        
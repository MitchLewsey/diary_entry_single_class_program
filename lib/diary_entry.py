import math

class DiaryEntry():
    def __init__(self, title: str, contents: str):
        self.title = title
        self.contents = contents
        self.starting_word_position = 0

    def format(self):
        return f"{self.title}\n{self.contents}"
    
    def count_words(self):
        return len(self.contents.split())
    
    def reading_time(self, wpm: int):
        return math.ceil(len(self.contents.split())/wpm)
    
    def reading_chunk(self, wpm: int, minutes: int):
        number_of_words = wpm * minutes #calculate total words to read
        contents_list = self.contents.split(" ") #turn the contents into a list for slicing
        ending_word_position = self.starting_word_position + number_of_words #end position of slice
        words_to_read = contents_list[self.starting_word_position:ending_word_position] #get the words to read
        self.starting_word_position += number_of_words #update starting position for next time
        if ending_word_position >= len(contents_list): #if our ending position is after the contents is finished
            self.starting_word_position = 0 #set the starting position to 0
        return " ".join(words_to_read)
        


"""
Need to know:
How many words can be read = wpm * mins
Take tast word/position read
Create words left in contents
Update last position read
Return words number of words left in contents based on how many words can be read
If contents is empty, set current position back to 0
"""
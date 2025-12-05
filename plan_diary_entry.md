Diary Entry Class Design Recipe

## 1. Describe the Problem

As a user
So that I can plan my reading time efficiently
I want to be able to save a diary entry and then check how many words are in it, how long it would take to read given my inputted wpm, and find the next place in my diary to start reading

## 2. Design the Function Signature

```python
# EXAMPLE
    def __init__(self, title, contents):
        # Parameters:
        #   title: string
        #   contents: string
        pass

    def format(self):
        # Returns:
        #   A formatted diary entry, for example:
        #   "My Title: This is the contents"
        pass

    def count_words(self):
        # Returns:
        #   int: the number of words in the diary entry
        pass

    def reading_time(self, wpm):
        # Parameters:
        #   wpm: an integer representing the number of words the user can read 
        #        per minute
        # Returns:
        #   int: an estimate of the reading time in minutes for the contents at
        #        the given wpm.
        pass

    def reading_chunk(self, wpm, minutes):
        # Parameters
        #   wpm: an integer representing the number of words the user can read
        #        per minute
        #   minutes: an integer representing the number of minutes the user has
        #            to read
        # Returns:
        #   string: a chunk of the contents that the user could read in the
        #           given number of minutes
        #
        # If called again, `reading_chunk` should return the next chunk,
        # skipping what has already been read, until the contents is fully read.
        # The next call after that should restart from the beginning.
        pass


    pass # Test-driving means _not_ writing any code here yet.
```

## 3. Create Examples as Tests

_Make a list of examples of what the function will take and return._

```python
# EXAMPLE

"""
Calling format method
Returns the diary entry object written as :
"title
contents"
"""
entry = DiaryEntry("My Title", "This is the contents")
entry.format() => "My Title"
"This is the contents"

"""
Calling count_words method
Returns the word count of contents as an integer
"""

entry = DiaryEntry("My Title", "This is the contents")
entry.format() => 4

"""
Calling reading_time method with a wpm of 2 and a contents of length 4
Returns 2 as an integer
"""

entry = DiaryEntry("My Title", "This is the contents")
entry.reading_time(2) => 2

"""
Calling reading_time method with a wpm of 5 and a contents of length 4
Rounds up 0.8 to 1 and returns 1 as an integer
"""

entry = DiaryEntry("My Title", "This is the contents")
entry.reading_time(5) => 1

"""
Calling reading_chunk method with 2 wpm for 1 minute
Returns the 1st and 2nd word.
"""
entry = DiaryEntry("My Title", "This is the contents")
entry.reading_chunk(2, 1) => "This is"

"""
Calling reading_chunk method twice with 2 wpm for 1 minute
Returns the 1st and 2nd word, then the 3rd and 4th word.
"""
entry = DiaryEntry("My Title", "This is the contents")
entry.reading_chunk(2, 1)
entry.reading_chunk(2, 1) => "the contents"


"""
Calling reading_chunk method after having read all contents (e.g. reading four-word contents thrice with 2 wpm for 1 minute)
Returns the first two words

"""
entry = DiaryEntry("My Title", "This is the contents")
entry.reading_chunk(2, 1)
entry.reading_chunk(2, 1)
entry.reading_chunk(2, 1) => "This is"

"""
Calling reading_chunk method twice with 3 wpm for 1 minute with a contents of 4 words
Returns the 1st, 2nd word and 3rd word, then just the 4th word.
"""
entry = DiaryEntry("My Title", "This is the contents")
entry.reading_chunk(3, 1) => "This is the"
entry.reading_chunk(3, 1) => "contents"

```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
# EXAMPLE

from lib.extract_uppercase import *

"""
Given a lower and an uppercase word
It returns a list with the uppercase word
"""
def test_extract_uppercase_with_upper_then_lower():
    result = extract_uppercase("hello WORLD")
    assert result == ["WORLD"]
```

Ensure all test function names are unique, otherwise pytest will ignore them!

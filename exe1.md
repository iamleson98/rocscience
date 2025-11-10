Scenario, our editor support both windows and macos.

features our editor provide:
  - replace all occurances of given phrase with another phrase
  - count number of occurances of given phrase
  - open a document
  - close a document
  - replace by given N number of occurances of given phrase

We have a abstract class, that represents the surface behaviors of our editor.
  - This class support 3 methods:
    - handle_replacement
    - handle_open_file
    - count_number_of_occurrence_of_phrase

We have 2 implentations of the abstract class above, one for windows, one for macos.
  1) WindowsImplementation
  2) MacOSImplementation

We have a TestCaseClass, that take an instance that satisfies the abstract class above
- this class has constructor method, that takes necessary params to initialise the instance.
- params:
  +) editor_instance: EditorFunctionInterface
  +) phrase: str
  +) replace: str
  +) initial_number_of_occurrence_of_phrase: int
  +) final_number_of_occurrence_of_phrase: int
  +) number_of_occurrence_to_replace: int
  +) wait: float
- this class has a run method
  1) validate the given initial number of occurrence of phrase == given according value in s¥constructor
  2) open file
  3) replace  given phrase, with given replace phrase, for given number of occurrence to replace
  4) validate the given final number of occurrence of phrase == given according value in constructor

For dialog transition or slow ui update, we have wait time param to handle it.
each operation performed by pyautogui should have a wait time param to handle it.

run point:
  define test cases for each implementation
  run test cases


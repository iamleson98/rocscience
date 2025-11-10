"""
Author: Le Van Son
Created at: Nov 09, 2025
"""

import abc, os, subprocess, typing as tp, time, sys, pyautogui


class EditorFunctionInterface(abc.ABC):
    def __init__(self, program_name: str, has_set_number_of_occurence_to_replace: bool):
        self.program_name = program_name
        self.has_set_number_of_occurence_to_replace = has_set_number_of_occurence_to_replace

    @abc.abstractmethod
    def handle_replacement(self, phrase: str, replace: str, count: int, wait: tp.Optional[float] = None):
        """Suppose your software is cross platform (windows, os, linux), then there should be 2 implentations of the auto tool, 
        each handles the actual working with the implentation for according OS"""

    @abc.abstractmethod
    def handle_open_file(self, editor_name: str, file_path: str, wait_seconds: tp.Optional[float] = None):
        """Abstract method of opening a document. Implementation details should be provided in your impletation class."""

    @abc.abstractmethod
    def count_number_of_occurrence_of_phrase(self, phrase: str, wait: tp.Optional[float] = None) -> int:
        """To make sure the replace all feature on your editor is working correctly, there must be a test cases to verify the number of the same phrase left in the document."""



class TextEditorControllerWindowsImpl(EditorFunctionInterface):
    """
        This is implementation of auto control the same text editor windows version
    """
    def handle_open_file(self, editor_name: str, file_path: str, wait_seconds: tp.Optional[float] = None):
        abs_file_path = os.path.abspath(file_path)
        assert os.path.exists(abs_file_path), "File does not exist"

        if not editor_name.endswith(".exe"):
            editor_name = f"{editor_name}.exe"

        try:
            subprocess.run([editor_name, abs_file_path], check=True)
        except Exception as exp:
            print(exp)
            sys.exit(1)
        else:
            if wait_seconds:
                time.sleep(wait_seconds)

    def handle_replacement(self, phrase: str, replace: str, count: int, wait: tp.Optional[float] = None):
        # open find phrase box
        pyautogui.hotkey('ctrl', 'f')
        if wait: time.sleep(wait)

        # write phrase into find box
        pyautogui.write(phrase)
        if wait: time.sleep(wait)

        # now open to find and replace feature, it auto focus on the replace box, so the last step helps prepopulate the phrase find box
        pyautogui.hotkey('ctrl', 'h')
        if wait: time.sleep(wait)

        # now write replace phrase into replace input box
        pyautogui.write(replace)
        if wait: time.sleep(wait)

        if self.has_set_number_of_occurence_to_replace:
            pyautogui.write(str(count))
            if wait: time.sleep(wait)

        # replace up to count times
        pyautogui.hotkey('ctrl', 'r')
        if wait: time.sleep(wait)

        # close file
        pyautogui.hotkey('ctrl', 'w')
        if wait: time.sleep(wait)

    def count_number_of_occurrence_of_phrase(self, phrase: str, wait: tp.Optional[float] = None) -> int:
        pyautogui.hotkey('ctrl', 'f')
        if wait: time.sleep(wait)

        pyautogui.write(phrase)
        if wait: time.sleep(wait)

        pyautogui.press('enter')
        if wait: time.sleep(wait)

        # there should be an API that provide the search result,
        # specifically for windows, it should be in format of >= 0 integer, indicating the number of result found
        # this ctrl + r is here is a imaginary simulation for the actual implementation
        result = pyautogui.hotkey('ctrl', 'r')
        if wait: time.sleep(wait)

        # close file
        pyautogui.hotkey('ctrl', 'w')
        if wait: time.sleep(wait)

        return result
        

class TextEditorControllerMacOsImpl(EditorFunctionInterface):
    """
        This is implementation of auto control the same text editor macos version
    """
    def handle_open_file(self, editor_name: str, file_path: str, wait_seconds: tp.Optional[float] = None):
        abs_file_path = os.path.abspath(file_path)
        assert os.path.exists(abs_file_path), "File does not exist"

        applescript = f'''
        tell application "{editor_name}"
            activate
            open POSIX file "{abs_file_path}"
        end tell
        '''

        try:
            subprocess.run(['osascript', '-e', applescript], check=True)
        except Exception as exp:
            print(exp)
            sys.exit(1)
        else:
            if wait_seconds:
                time.sleep(wait_seconds)

    def handle_replacement(self, phrase: str, replace: str, count: int, wait: tp.Optional[float] = None):
        # open find phrase box
        pyautogui.hotkey('command', 'f')
        if wait: time.sleep(wait)

        # write phrase into find box
        pyautogui.write(phrase)
        if wait: time.sleep(wait)

        # now open to find and replace feature, it auto focus on the replace box, so the last step helps prepopulate the phrase find box
        pyautogui.hotkey('command', 'option', 'f')
        if wait: time.sleep(wait)

        # now write replace phrase into replace input box
        pyautogui.write(replace)
        if wait: time.sleep(wait)

        if self.has_set_number_of_occurence_to_replace:
            pyautogui.write(str(count))
            if wait: time.sleep(wait)

        # replace all
        pyautogui.hotkey('command', 'option', 'r')
        if wait: time.sleep(wait)

        # close file
        pyautogui.hotkey('command', 'w')
        if wait: time.sleep(wait)

    def count_number_of_occurrence_of_phrase(self, phrase: str, wait: tp.Optional[float] = None) -> int:
        pyautogui.hotkey('command', 'f')
        if wait: time.sleep(wait)

        pyautogui.write(phrase)
        if wait: time.sleep(wait)

        pyautogui.press('enter')
        if wait: time.sleep(wait)

        # there should be an API that provide the search result,
        # specifically for Macos, it should be in format of >= 0 integer, indicating the number of result found
        # this ctrl + r is here is a imaginary simulation for the actual implementation
        result = pyautogui.hotkey('command', 'r')
        if wait: time.sleep(wait)

        # close file
        pyautogui.hotkey('command', 'w')
        if wait: time.sleep(wait)

        return result


class TestCase:
    def __init__(self, editor_auto_instance: EditorFunctionInterface, file_name: str, phrase: str, replace: str, initial_number_of_phrase_occurrence: int, number_of_occurrence_to_replace: int, expected_number_of_occurrence_after_replacement: int, wait_time: tp.Optional[float] = None):
        self.editor_auto_instance = editor_auto_instance
        self.file_name = file_name
        self.phrase = phrase
        self.replace = replace
        self.initial_number_of_phrase_occurrence = initial_number_of_phrase_occurrence
        self.number_of_occurrence_to_replace = number_of_occurrence_to_replace
        self.expected_number_of_occurrence_after_replacement = expected_number_of_occurrence_after_replacement
        self.wait_time = wait_time

    def run(self):
        assert self.editor_auto_instance.count_number_of_occurrence_of_phrase(self.phrase, self.wait_time) == self.initial_number_of_phrase_occurrence
        self.editor_auto_instance.handle_open_file(self.file_name, self.wait_time)
        self.editor_auto_instance.handle_replacement(self.phrase, self.replace, self.number_of_occurrence_to_replace, self.wait_time)
        assert self.editor_auto_instance.count_number_of_occurrence_of_phrase(self.phrase, self.wait_time) == self.expected_number_of_occurrence_after_replacement


if __name__ == "__main__":
    # test on Macos
    test_cases = [
        (TextEditorControllerMacOsImpl("TextEdit", False), "test.ext", "love you", "hate you", 6, 3, 3, 0.5),
        (TextEditorControllerMacOsImpl("TextEdit", True), "test.ext", "love you", "hate you", 6, 3, 3, 1),
        (TextEditorControllerMacOsImpl("TextEdit", True), "test.ext", "love you", "hate you", 6, 6, 0),
        (TextEditorControllerMacOsImpl("TextEdit", True), "test.ext", "love you", "hate you", 6, 10, 0, 2),
    ]

    for test_case in test_cases:
        TestCase(*test_case).run()

    # test on Windows
    test_cases = [
        (TextEditorControllerWindowsImpl("Notepad", False), "test.ext", "love you", "hate you", 6, 3, 3, 0.5),
        (TextEditorControllerWindowsImpl("Notepad", True), "test.ext", "love you", "hate you", 6, 3, 3, 1),
        (TextEditorControllerWindowsImpl("Notepad", True), "test.ext", "love you", "hate you", 6, 6, 0),
        (TextEditorControllerWindowsImpl("Notepad", True), "test.ext", "love you", "hate you", 6, 10, 0, 3),
    ]

    for test_case in test_cases:
        TestCase(*test_case).run()

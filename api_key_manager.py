import os
import json
from PyQt5.QtWidgets import QInputDialog, QApplication, QLineEdit  # Added QApplication import
import openai
from duogpt_safety import load_api_key

# Import constants
from constants import API_KEY_FILE

class APIKeyManager:
    def __init__(self, parent=None, api_key=None):
        self.parent = parent
        self.api_key = api_key or self.load_api_key()
        if not self.api_key:
            self.ask_for_api_key()

    def load_api_key(self):
        return load_api_key(API_KEY_FILE)

    def ask_for_api_key(self):
        api_key, ok = QInputDialog.getText(self.parent, 'API Key', 'Enter your OpenAI API Key:', QLineEdit.Password)
        if ok and api_key:
            self.api_key = api_key.strip()

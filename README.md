
# DuoGPT

A versatile application that integrates OpenAI's GPT models and DALL-E for enhanced conversations, automated content creation, and graphic design. This app is designed to facilitate various team-based and solo tasks, leveraging AI capabilities to assist in development, marketing, business strategy, and more.

## Features

### Team-Based Conversations
- **Marketing Teams**: Generate and organize social media campaigns, content creation plans, and more.
- **Development Teams**: Assist in software development, providing code snippets and complete code blocks for Python, JavaScript, HTML, CSS, Java, C++, and more.
- **Data Science Teams**: Offer insights and solutions for data analysis and machine learning tasks.
- **Business Strategy Teams**: Develop business strategies, market analysis, and financial planning.
- **Graphic Design Teams**: Create images, album covers, logos, product designs, and character designs using DALL-E and GPT-4 Vision.
- **Music Teams**: Compose music, generate MIDI files, and design sounds with Python scripts.
- **Game Design Teams**: Write immersive game stories, design game levels, and create innovative game mechanics.

### Solo Mode Conversations
- Engage in one-on-one conversations with GPT models for personalized assistance, using various models including GPT-3.5-turbo, GPT-4, GPT-4-turbo, and DALL-E.

### Advanced Features
- **API Key Management**: Use a session-only OpenAI API key or environment variable.
- **Conversation Control**: Start, pause, interject, and stop conversations with ease.
- **Autostop Mode**: Set the number of message exchanges before autostop.
- **Contextual Right-Click Menu**: Quickly copy, cut, paste, and analyze text within the conversation.
- **Organize Conversations**: Automatically organize and structure conversations, extracting code snippets and creating zip files of scripts and images.
- **Save Conversations**: Save entire conversations to a text file for future reference.

## Getting Started

### Prerequisites
- Python 3.12 (tested for the maintenance candidate)
- Required Python packages: `tkinter`, `requests`, `json`, `threading`, `re`, `zipfile`, `os`, `pandas`, `io`, `PIL`, `subprocess`
- OpenAI API key

### Installation
1. Clone the repository:
    ```bash
    git clone https://github.com/RhythrosaLabs/DuoGPT.git
    cd DuoGPT
    ```

2. Install the required packages:
    ```bash
    pip install -r requirements.txt
    ```

3. Run the application:
    ```bash
    python DuoGPT6.py
    ```

### Usage

#### Starting a Conversation
1. Launch the application.
2. Enter your OpenAI API key when prompted.
3. Select a team and task from the dropdown menu.
4. Enter the initial user prompt and click "Start".
5. The conversation will begin with the selected team of bots.

#### Solo Mode
1. Select the desired model from the dropdown menu in the Solo Mode section.
2. Enter your message and click "Send".
3. The response from the selected model will appear in the conversation box.

#### Interjecting and Controlling the Conversation
- **Pause**: Click "Pause" to temporarily halt the conversation.
- **Interject**: Enter a new prompt in the "Interject Prompt" field and click "Interject" to steer the conversation.
- **Stop**: Click "Stop" to end the conversation.

#### Organizing and Saving Conversations
- **Organize**: Click "Organize" to structure the conversation and extract code snippets.
- **Save Convo**: Click "Save Convo" to save the entire conversation to a text file.

### Advanced Configuration
- **API Key Management**: Set OPENAI_API_KEY in your environment or enter it for this session. New keys are never saved to disk. Existing api_key.json files are read for compatibility only; move or delete your own legacy file when no longer needed, and rotate any key that was committed. Model-written links are displayed as text, not automatically fetched. Image downloads accept only HTTPS provider media URLs and never send the API credential.
- **Right-Click Menu**: Right-click on the conversation box to access options for copying, cutting, pasting, and analyzing text.

```


## Support

If you find this useful, consider supporting via [PayPal](https://paypal.me/noodlebake)

🌐 [Portfolio: rhythrosalabs.github.io](https://rhythrosalabs.github.io) (more apps, music and sound design)

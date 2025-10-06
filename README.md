# LangChain Examples

This repository contains simple LangChain examples demonstrating different use cases with OpenAI's language models.

## Examples

### 1. Basic Concept Explanation (`main.py`)
A simple example that explains any concept in simple terms using LangChain and OpenAI.

**Features:**
- Modern LangChain syntax using pipe operator
- Prompt templates
- Environment variable management

### 2. Advanced Examples (`example2.py`)
More advanced examples including:

#### Conversational AI with Memory
- Maintains conversation history
- Context-aware responses
- Interactive chat interface

#### Document Q&A
- Answer questions based on provided documents
- Context-based reasoning
- Information extraction

## Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/somaria/langchainexample.git
   cd langchainexample
   ```

2. **Create and activate virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## Usage

### Basic Example
```bash
python main.py
```

### Advanced Examples
```bash
python example2.py
```
Then choose between:
1. Conversational AI with Memory
2. Document Q&A

## Requirements

- Python 3.8+
- OpenAI API key
- Internet connection

## Dependencies

Main packages:
- `langchain` - Core LangChain functionality
- `langchain-openai` - OpenAI integration
- `python-dotenv` - Environment variable management

See `requirements.txt` for complete list of dependencies.

## License

MIT License
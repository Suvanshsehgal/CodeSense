# README Generator Feature

## Overview
Added a README generator button that uses AI to analyze your repository and create a comprehensive README.md file.

## Location
The "📝 Generate README" button is located in the sidebar under the "Tools" section. It only appears when a repository is loaded.

## How It Works

### 1. **Button Placement**
- Located in sidebar after repo status
- Only visible when `repo_processed = True`
- Styled consistently with the app theme

### 2. **Generation Process**
When you click "📝 Generate README":
1. **Analysis** - The RAG pipeline analyzes your repository structure and code
2. **Generation** - AI creates a comprehensive README with sections:
   - Project Title
   - Overview
   - Features
   - Architecture
   - Installation
   - Usage
   - Technologies Used
   - Project Structure
   - Configuration
   - Contributing
   - License

3. **Saving** - The README.md is automatically saved to your repository root

### 3. **User Feedback**
- ✅ Success message shows the file path
- 📄 Preview expander shows first 500 characters
- ❌ Error messages if generation fails

## Files Created/Modified

### New Files:
1. **`repo-analyzer/backend/readme/generator.py`**
   - `ReadmeGenerator` class
   - `generate_readme()` - Creates README content using RAG
   - `save_readme()` - Saves to repository

### Modified Files:
1. **`repo-analyzer/app/components/sidebar.py`**
   - Added `render_readme_generator()` function
   - Returns True when button is clicked

2. **`repo-analyzer/app/main.py`**
   - Imported `ReadmeGenerator` and `render_readme_generator`
   - Added README generation logic after repo status
   - Handles generation, saving, and user feedback

## Usage Example

1. **Load a repository** (ZIP or GitHub)
2. **Wait for processing** to complete
3. **Click "📝 Generate README"** in sidebar
4. **Wait for generation** (shows spinner)
5. **View success message** with file path
6. **Expand preview** to see generated content (optional)

## Features

✅ AI-powered analysis of repository structure
✅ Comprehensive README with all standard sections
✅ Automatic saving to repository root
✅ Preview of generated content
✅ Error handling and user feedback
✅ Consistent UI styling
✅ Only shows when repo is loaded

## Technical Details

- Uses existing RAG pipeline for context-aware generation
- Leverages Groq LLM for content creation
- Markdown formatted output
- UTF-8 encoding for file writing
- Exception handling throughout

## Future Enhancements (Optional)

- [ ] Customize sections to include/exclude
- [ ] Choose README style (minimal, detailed, etc.)
- [ ] Edit README before saving
- [ ] Generate in different languages
- [ ] Add badges and shields automatically
- [ ] Include code examples from repository

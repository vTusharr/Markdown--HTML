import streamlit as st
import os
from src.block_markdown import markdown_to_html_node, extract_title
from pathlib import Path

st.set_page_config(page_title="Markdown to HTML Converter", layout="wide")

st.title("📝 Markdown to HTML Converter")

tab1, tab2, tab3 = st.tabs(["📝 Markdown Converter", "🌐 View Site", "📚 About"])

with tab1:
    st.header("Markdown to HTML Converter")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Input Markdown")
        markdown_input = st.text_area(
            "Enter your markdown here:",
            height=400,
            value="""# Hello World!

This is **bold** and this is _italic_.

## A List

- Item 1
- Item 2
- Item 3

Want to learn more? [Visit Boot.dev](https://boot.dev)

![Example image](/images/example.png)

```
code block here
```
"""
        )
        
        if st.button("Convert to HTML", type="primary"):
            try:
                html_node = markdown_to_html_node(markdown_input)
                html_output = html_node.to_html()
                title = extract_title(markdown_input)
                
                st.session_state['html_output'] = html_output
                st.session_state['title'] = title
            except Exception as e:
                st.error(f"Error: {e}")
    
    with col2:
        st.subheader("HTML Output")
        
        if 'html_output' in st.session_state:
            st.code(st.session_state['html_output'], language='html')
            
            st.subheader("Rendered Preview")
            st.markdown(st.session_state['html_output'], unsafe_allow_html=True)
            
            if 'title' in st.session_state:
                st.info(f"📄 Extracted Title: **{st.session_state['title']}**")

with tab2:
    st.header("View Generated Site")
    
    docs_path = Path("docs")
    
    if docs_path.exists():
        pages = {
            "Home": "docs/index.html",
            "Example: Glorfindel Article": "docs/blog/glorfindel/index.html",
            "Example: Tom Bombadil Article": "docs/blog/tom/index.html",
            "Example: LOTR Majesty Article": "docs/blog/majesty/index.html",
            "Contact": "docs/contact/index.html"
        }
        
        page_selection = st.selectbox("Select a page to view:", list(pages.keys()))
        
        selected_file = pages[page_selection]
        
        if os.path.exists(selected_file):
            with open(selected_file, 'r') as f:
                html_content = f.read()
            
            st.subheader(f"Viewing: {page_selection}")
            
            with st.expander("View HTML Source"):
                st.code(html_content, language='html')
            
            st.subheader("Rendered Page")
            st.components.v1.html(html_content, height=800, scrolling=True)
        else:
            st.error(f"File not found: {selected_file}")
    else:
        st.warning("⚠️ The docs directory doesn't exist. Run the generator first!")
        
        if st.button("Generate Site Now"):
            with st.spinner("Generating site..."):
                import subprocess
                result = subprocess.run(["python3", "main.py"], capture_output=True, text=True)
                if result.returncode == 0:
                    st.success("✅ Site generated successfully!")
                    st.rerun()
                else:
                    st.error(f"Error generating site:\n{result.stderr}")

with tab3:
    st.header("About This Static Site Generator")
    
    st.markdown("""
    ## 📝 Static Site Generator
    
    This is a custom-built static site generator created as part of the 
    [Boot.dev](https://boot.dev) course on building static site generators in Python.
    
    ### Features:
    
    - **Markdown to HTML conversion** with support for:
      - Headings (h1-h6)
      - Bold and italic text
      - Code blocks
      - Links and images
      - Ordered and unordered lists
      - Blockquotes
    
    - **Recursive page generation** - Automatically generates HTML for all markdown files
    
    - **Configurable base paths** - Deploy to GitHub Pages or any hosting platform
    
    - **Template system** - Use HTML templates with placeholders
    
    ### Tech Stack:
    
    - Python 3
    - Streamlit (for this web interface)
    - Custom markdown parser
    - HTML generation engine
    
    ### Content:
    
    This example site is dedicated to J.R.R. Tolkien and features articles about:
    - Why Glorfindel is more impressive than Legolas
    - Why Tom Bombadil was a mistake
    - The unparalleled majesty of The Lord of the Rings
    """)

